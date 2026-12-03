"""Generic skills, fourteenth set (step 5): impulse batch.
  throw_object  impulse:release  grasp  pick a cube and release it mid-swing so it comes to rest beyond the arm's own reach
Same batch layout (builder + register with ranges + tests/test_mlaw_library14.py).
Dev finding (Nov 26): open-loop release; verified on dev seed 0 but 13/18 across dev instances 0-5 x {nominal, offset, mass}
on toy_arm (misses land 1-2 cm short of r_min): below the MATRIX-2 toy bar (0.80). Cause found: the leading jaw met the free
cube when the hand decelerated (jaws close along the throw). Now (a) the approach axis is pitched forward for wind-up and swing
(pitch_deg 90: the jaw mouth faces the throw) and (b) a feedback release (FeedbackRelease
Runner): during the swing the hand's own measured position and velocity (proprioception, finite-differenced) give a ballistic
landing prediction, and the gripper opens the first step that prediction clears r_min + aim_margin along u (fallback: swing end)."""
import numpy as np
from movement_law import goals as G
from .base import Skill, Episode, Lazy, register
from .manip import Manip
from .library import perturb, make_init, _probe_manip, _ik_plan, PlanRunner, _cube_scene, _grasp_z, _reach_ok


class ReleaseRunner(PlanRunner):
    """PlanRunner whose gripper opens at a set time (inside a continuous swing segment) with a short ramp, instead of at a
    segment boundary where a min-jerk segment is at rest."""
    def __init__(self, mp, plan, t_release, ramp_s=0.03):
        super().__init__(mp, plan); self.tr = t_release; self.ramp = ramp_s

    def __call__(self, m, d):
        q, qd, g, _ = self.plan.at(d.time - self.t0)
        self.mp.servo.command(m, d, self.mp.to_servo(q), self.mp.to_servo(qd))
        if self.mp.fingers:
            st = "open" if d.time >= self.tr else (g or "open")
            self.mp.grip(d, st, ramp_s=self.ramp if d.time >= self.tr else 0.3)


class FeedbackReleaseRunner(PlanRunner):
    """PlanRunner that opens the gripper when the measured hand state predicts a landing beyond r_aim along u. Only the robot's
    own effector point is read (no object state). Ballistic flight from the hand to height z_land; sliding after landing ignored
    (conservative). Before t_on the plan's own gripper command is used; after t_off it releases regardless."""
    def __init__(self, mp, plan, origin, u, r_aim, z_land, t_on, t_off, ramp_s=0.03, g=9.81):
        super().__init__(mp, plan); self.o = np.asarray(origin, float); self.u = np.asarray(u, float); self.r_aim = r_aim
        self.zl = z_land; self.t_on = t_on; self.t_off = t_off; self.ramp = ramp_s; self.g = g; self.prev = None; self.t_rel = None
        mp.servo.vel_ff = True                                                 # a fast swing needs the plan's velocity fed forward

    def predict(self, x, v):
        dz = x[2] - self.zl; t = (v[2] + np.sqrt(max(v[2] ** 2 + 2 * self.g * max(dz, 0.0), 0.0))) / self.g
        return float(np.dot(x[:2] + v[:2] * t - self.o, self.u))

    def __call__(self, m, d):
        q, qd, g, _ = self.plan.at(d.time - self.t0)
        self.mp.servo.command(m, d, self.mp.to_servo(q), self.mp.to_servo(qd))
        x = np.array(self.mp.point_pos(d), float); t = float(d.time)
        if self.t_rel is None and t >= self.t_on and self.prev is not None and t > self.prev[1]:
            v = (x - self.prev[0]) / (t - self.prev[1])
            if self.predict(x, v) >= self.r_aim or t >= self.t_off: self.t_rel = t
        self.prev = (x, t)
        if self.mp.fingers:
            rel = self.t_rel is not None
            self.mp.grip(d, "open" if rel else (g or "open"), ramp_s=self.ramp if rel else 0.3)


def _pitched(u, deg):
    """Approach direction pitched forward from straight down by deg toward the throw direction u (90 = fingers along u: the jaw
    mouth faces the throw, so the released object leaves through it instead of meeting the leading jaw)."""
    a = np.radians(deg); return (float(np.sin(a) * u[0]), float(np.sin(a) * u[1]), float(-np.cos(a)))


def build_throw(body, p, dt, seed, pert):
    rng = np.random.default_rng(seed); p = perturb(p, pert, rng); h = p["half"]; mass = p["mass"] * p["_mass_scale"]
    mp0, m0, d0 = _probe_manip(body, _cube_scene(body, []))
    L = mp0.reach_length(d0); b = mp0.base_xy(d0); qc = mp0.chain_q(d0); zg0 = _grasp_z(mp0, h); pick = None
    for dz in p.get("swing_raise", (0.0, 0.1, 0.2, 0.3, 0.4)):                 # the declared swing height first; raised only when the
        for an in (0.0, 0.3, -0.3):                                            # body cannot hold the pitched pose there (Franka: shoulder
            u = np.array([np.cos(an), np.sin(an)])                             # high, horizontal reach only from ~0.6 m)
            for rf in (0.45, 0.5, 0.4):
                spot = b + rf * L * u; A = b + p["wind_frac"] * L * u; B = b + p["out_frac"] * L * u; ap = _pitched(u, p["pitch_deg"])
                if all(_reach_ok(mp0, qc, pt) for pt in [(*spot, zg0), (*spot, zg0 + 0.1)]) and \
                   all(_reach_ok(mp0, qc, pt, approach=ap) for pt in [(*A, p["z_wind"] + dz), (*B, p["z_out"] + dz)]): pick = (spot, A, B, u, dz); break
            if pick: break
        if pick: break
    if pick is None: raise RuntimeError("no reachable pick + swing line")
    spot, A, B, u, dz = pick; obj = spot + p["_dxy"]; p = dict(p, z_wind=p["z_wind"] + dz, z_out=p["z_out"] + dz)
    rf_floor = max([rf for rf in np.arange(0.3, 1.01, 0.02) if _reach_ok(mp0, qc, (*(b + rf * L * u), zg0))] or [0.0])
    r_min = rf_floor * L + p["margin"]                                          # farther than any top-down floor placement
    scene = _cube_scene(body, [("cube", (obj[0], obj[1], h), h, mass)])
    mp1, m1, d1 = _probe_manip(body, scene); zg = _grasp_z(mp1, h)
    wps = [(1.2, (*spot, zg + 0.1), "open", "pre-grasp"), (0.8, (*spot, zg), "open", "descend"), (0.6, None, "close", "close"),
           (0.8, (*spot, zg + 0.1), "close", "lift"), (1.0, (*A, p["z_wind"]), "close", "wind up", dict(approach=ap)), (0.3, None, "close", "steady"),
           (p["swing_s"], (*B, p["z_out"]), "close", "swing", dict(approach=ap)), (1.0, None, "open", "follow through")]
    plan, worst = _ik_plan(mp1, d1, wps)
    t_swing = sum(w[0] for w in wps[:6]); r_aim = r_min + p["aim_margin"]
    goal = G.LandedBeyond(obj="cube", origin=tuple(b), u=tuple(u), r_min=r_min, half_angle_deg=p["half_angle_deg"])
    return Episode(lambda: scene().compile(dt), make_init(body, rng, p["_noise"]), Lazy(lambda m, d: FeedbackReleaseRunner(Manip(body, m, d), plan, b, u, r_aim, h, t_swing, t_swing + p["swing_s"])), goal,
                   plan.duration + p["settle_s"], objects=("cube",), info=dict(spot=spot.tolist(), r_aim=r_aim, r_min=r_min, ik_err=worst, swing_raise=dz))


register(Skill("throw_object", "impulse:release", "grasp", frozenset({"arm", "grasp", "supported_base"}), build_throw,
               "pick a cube, swing it and let go mid-swing so it comes to rest farther than any top-down floor placement the arm can make, in the throw direction",
               "tossing items into a bin or onto a far surface out of reach",
               defaults=dict(half=0.018, mass=0.04, wind_frac=0.3, out_frac=0.7, z_wind=0.3, z_out=0.3, swing_s=0.3, pitch_deg=90.0, aim_margin=0.03,
                             margin=0.05, half_angle_deg=30.0, settle_s=2.0, offset_m=0.004, noise_rad=0.01, mass_frac=0.3),
               perturbations=("nominal", "offset", "init_noise", "mass"),
               ranges=dict(mass=(0.02, 0.06), half=(0.015, 0.02))))
