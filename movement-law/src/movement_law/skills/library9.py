"""Generic skills, ninth set: arm skills on a legged body (form legged_arm). One wrapper turns an arm skill into its legged-arm
cell: the legs (and every other joint actuator) run the Stance controller (support-force feedforward, posture hold, capture-point
balance on two feet); the arm skill's own controller then overwrites the arm and gripper actuators. The arm plan is made from
the model at the start pose exactly as on a fixed base; the stance keeps the base where the plan assumes it."""
import dataclasses
from .base import Lazy, register, get

WRAPPED = ("reach", "trace_path", "track_target", "hold_payload", "pick_place", "lift_hold", "push_object", "press", "turn_lever", "stack", "wipe", "slide_rail", "open_door")


# form-specific parameter overrides (data, not code: a skill factory can add rows). wipe: a floating base slides under the friction
# reaction of a deep press, so press shallower (press_depth still raises it to reach 2 * f_min from the measured stiffness).
LEGGED_DEFAULTS = {"wipe": dict(depth=0.005)}

_SETTLED = {}


def settled(body, compliance=0.15, T=1.0):
    """A copy of the body whose start keyframe is its stance settled under the Stance controller for T s (cached per body): plans
    made at the start pose then match the pose the body actually holds."""
    import copy
    import numpy as np
    from movement_law.scene import Scene
    from movement_law.construct.stance import Stance
    from .library import _key_id, _mj
    key = (body.name, compliance, T)
    if key not in _SETTLED:
        mj = _mj(); m = Scene(body).compile(); d = mj.MjData(m); k = _key_id(m, body)
        if k >= 0: mj.mj_resetDataKeyframe(m, d, k)
        mj.mj_forward(m, d); st = Stance(body, m, d, compliance=compliance)
        for _ in range(int(T / m.opt.timestep)): st(m, d); mj.mj_step(m, d)
        q = np.array(d.qpos); _SETTLED[key] = q
    b = copy.copy(body); b._key_override = _SETTLED[key]; return b


def _wrap_build(inner_build, compliance):
    def build(body, p, dt, seed, pert):
        body = settled(body, p.get("stance_compliance", compliance))
        ep = inner_build(body, p, dt, seed, pert); arm = ep.controller
        def factory(m, d):
            from movement_law.construct.stance import Stance
            st = Stance(body, m, d, compliance=p.get("stance_compliance", compliance))
            def f(m_, d_): st(m_, d_); arm(m_, d_)
            return f
        return dataclasses.replace(ep, controller=Lazy(factory), info=dict(ep.info, legged_wrapper=True))
    return build


def legged(name, compliance=0.15):
    sk = get(name); req = (set(sk.requires) - {"supported_base"}) | {"legged", "support_geometry", "arm"}
    return dataclasses.replace(sk, name=f"{name}_legged", requires=frozenset(req), build=_wrap_build(sk.build, compliance),
                               description=sk.description + " (on a legged body: the legs hold the stance under the arm's reaction)",
                               defaults=dict(sk.defaults, stance_compliance=compliance, **LEGGED_DEFAULTS.get(name, {})))


for _n in WRAPPED:
    try: register(legged(_n))
    except KeyError: pass
