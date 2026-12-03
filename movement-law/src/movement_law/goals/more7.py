"""Effect goals, seventh set (step 5, widened forms). New path."""
import numpy as np
from .base import Goal, contacts_between
from .more6 import _r, _geoms_of


class CapRemoved(Goal):
    """separate:unscrew: the cap has turned past the thread's run-out (theta_end, more than the body's roll-joint range) and ends
    >= lift above its seated height (only possible once the thread has run out: while engaged the slide is pitch-locked to the
    hinge, a few mm per turn), held there touching only the robot for the last hold_s. A do-nothing never turns it; a single
    uninterrupted turn stops at the roll joint's limit short of theta_end, the thread never runs out, and the cap cannot rise."""
    effect = "separate:unscrew"

    def reset(self): self.ob = None; self.since = None; self.th_max = 0.0; self.last = 0.0; self.regrips = 0; self.held = False; self.t_rob = -1.0

    def monitor(self, m, d):
        c = self.ctx; mj = __import__("mujoco"); n = self.params["obj"]
        if self.ob is None:
            self.ob, self.og = _geoms_of(m, n)
            self.qs = int(m.jnt_qposadr[mj.mj_name2id(m, mj.mjtObj.mjOBJ_JOINT, f"{n}_slide")]); self.qh = int(m.jnt_qposadr[mj.mj_name2id(m, mj.mjtObj.mjOBJ_JOINT, f"{n}_hinge")])
        s = float(d.qpos[self.qs]); th = float(d.qpos[self.qh]); self.th_max = max(self.th_max, th); self.last = s
        _, n_rob = contacts_between(m, d, c.robot_geoms, self.og); _, n_all = contacts_between(m, d, set(range(m.ngeom)) - c.robot_geoms - self.og, self.og)
        if n_rob and not self.held: self.regrips += 1
        self.held = bool(n_rob)
        if n_rob: self.t_rob = float(d.time)
        # in the hand: touched by the robot within the last gap_s (a 1 ms contact flicker in a light pinch is not a drop; a dropped
        # cap 3 cm up with the thread run out leaves the lift band in ~80 ms) and touching nothing else
        if s >= self.params["lift"] and float(d.time) - self.t_rob <= self.params.get("gap_s", 0.05) and not n_all:
            if self.since is None: self.since = float(d.time)
        else: self.since = None

    def evaluate(self, m, d, trace):
        why = []; h = self.params.get("hold_s", 1.0); cur = (float(d.time) - self.since) if self.since is not None else 0.0
        if self.th_max < self.params["theta_end"]: why.append(f"cap turned {self.th_max:.3f} rad, short of the thread run-out {self.params['theta_end']:.3f}")
        if cur < h: why.append(f"cap held {cur:.2f} s >= {self.params['lift']} m off its seat, in the hand only (need {h}; rise {self.last:.4f})")
        return not why, dict(turned_rad=_r(self.th_max, 3), rise_m=_r(self.last), held_s=_r(cur, 3), grips=self.regrips), why
