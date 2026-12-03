"""Routing labels derived from a body specification and model.

`support_geometry` identifies configured support geometry or a passing geometric margin screen; it is not a dynamic stability
or hardware guarantee. `supported_base` identifies a support-mode class used by conventional builders. Neither label certifies
equilibrium or resistance to a disturbance. Skills declare routing labels and are evaluated separately in simulation.
"""


def capabilities(body, m=None):
    m = m or body.model(); rows = body.actuators(m); caps = set()
    caps.add(f"base:{body.base_type}"); caps.add(f"support:{body.support_mode}")
    types = {r.type for r in rows}
    for t in types: caps.add(f"actuator:{t}")
    if body.support_mode == "legged":
        caps.add("legged"); caps.add(f"legs:{len(body.contacts)}")
        if len(body.contacts) >= 3: caps.add("support_geometry")
        elif len(body.contacts) == 2:
            caps.add("biped")
            # two feet are a static stance when their contact patches span a support polygon that holds the COM with margin
            try:
                from movement_law.construct.stance import support_polygon_margin
                if support_polygon_margin(body, m) >= 0.01: caps.add("support_geometry"); caps.add("flat_feet")
            except Exception: pass
    if body.is_planar_base(): caps.add("planar_base"); caps.add("mobile_base"); caps.add("supported_base")
    if body.support_mode == "wheeled": caps.add("mobile_base")
    if len(body.roots(m)) > 1: caps.add("multi_root")
    if any(r.coupled for r in rows): caps.add("coupled_transmission")
    if any(r.rated_speed for r in rows): caps.add("rated_speed")
    if body.support_mode in ("fixed_base", "mounted"): caps.add("fixed_support")
    # supported_base: the model declares a fixed, mounted, wheeled, or planar support class. This is a routing category,
    # not a test of equilibrium, friction margin, or resistance to disturbance.
    if body.support_mode in ("fixed_base", "mounted", "wheeled"): caps.add("supported_base")
    if body.support_mode == "aerial" and "thrust" in types: caps.add("thrust"); caps.add("aerial")
    if body.support_mode == "wheeled" and len(body.wheels) >= 2: caps.add("wheels"); caps.add("wheeled")
    for n, e in body.end_effectors.items():
        k = e.get("kind")
        if k in ("foot", "thruster", "none", "weld"): continue
        try: chain = body.chain_actuators(n, m)
        except Exception: chain = []
        if len(chain) >= 3: caps.add("arm")            # >= 3 actuated joints position the effector point in 3-D
        if len(chain) >= 2: caps.add("effector")
        if k == "dex_hand":                            # a hand rooted at its palm: its finger chains are the effector
            try: fa = body.finger_actuators(n, m)
            except Exception: fa = []
            if len(fa) >= 2: caps.add("effector"); caps.add("dex_hand"); caps.add(f"fingers_actuated:{len(fa)}")
        if k in ("parallel_jaw", "dex_hand"):
            try: fingers = body.closing_actuators(n, m)
            except Exception: fingers = []
            if fingers: caps.add("grasp"); caps.add(f"grasp:{k}")
    if body.engine: caps.add(f"engine:{body.engine}")
    from movement_law.skills.legacy import LEGACY_BODIES
    if body.name in LEGACY_BODIES: caps.add(f"engine:{LEGACY_BODIES[body.name]}")
    return caps
