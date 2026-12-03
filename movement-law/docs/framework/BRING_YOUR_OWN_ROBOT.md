# Bring your own robot

A body is **one MJCF file + one YAML spec**. Everything the MJCF already says (kinematic tree, joint ranges, actuator types,
gears and force limits, transmissions, masses, inertias) is *derived* from the compiled model at run time and never copied into
the YAML. The YAML says only what a model cannot: the license, which parts touch the ground, which parts are end effectors,
the support mode, and any cited actuator ratings (each with a source).

## 1. Draft a spec

    mlaw add-body robot.xml --out my_bodies/my_robot/body.yaml --name my_robot

The drafter compiles the model and guesses, structurally: base (free joint -> floating, none -> fixed), support (thrust sites ->
aerial, wheel-like hinge + cylinder geoms -> wheeled, leaf bodies with ground-height geoms -> legged feet), end effectors (leaf
chains with >= 3 actuated joints; two opposed slide/hinge fingers -> parallel_jaw), and writes a header listing the derived
actuator table. It never overwrites a file: `--overwrite` moves the old one to `_attic/` first.

**Review every line**, then remove the `draft:` block. A draft loads (so you can try it) but certificates mark it `draft: true`.

## 2. The spec (schema `movement-law/body-spec/v1`)

```yaml
schema: movement-law/body-spec/v1
name: my_robot
model: {mjcf: robot.xml, license: "BSD-3-Clause (vendor)", floor_geom: floor}   # mjcf: relative to this file, or <menagerie>/...
base: {type: floating, root_body: trunk, attitude_body: trunk}       # floating | fixed | mounted | wheeled
support:
  mode: legged                                                       # legged | fixed_base | mounted | wheeled | aerial | floating
  contacts:                                                          # where the body may touch the ground
    - {name: lf, body: lf_foot, shape: point}                        # shape: point | line | surface
  stability: {up_min: 0.85}
end_effectors:
  gripper: {kind: parallel_jaw, body: hand, site: tcp, closing_actuators: [f1, f2], open: {f1: 0.04, f2: 0.04}, close: {f1: 0, f2: 0}}
actuators:                                                           # optional rows; only to ADD what the MJCF lacks
  - {name: knee, rated_torque: {value: 33.5, src: "vendor datasheet rev C, table 2", tag: CITED}, tg_class: graded, role: support}
keyframes: [home]                                                    # initial state (first keyframe if omitted)
sim: {dt_opt: 0.001, dt_check: 0.0005}
tuned: {}                                                            # must stay empty for a "from spec" body
```

* Rated limit precedence: a spec row (`CITED` / `DECLARED`) beats the model's own clamp (`DERIVED`). Every number carries a tag;
  `INVENTED` is allowed only in a draft.
* Actuator types are classified from gain/bias/transmission: `torque` (motor), `position` / `velocity` (servo), `thrust` (site
  transmission), `moment`, `other`. Tendon transmissions are supported.
* Optional v1.1 fields (additive; a v1 file without them means what it did):
  * `base.planar_joints: [x, y, yaw]`: a holonomic base modelled as joints. It gets `planar_base`, `mobile_base` and `supported_base`, and the glide_* skills.
  * `base.roots: [...]`: extra robot roots. World children carrying actuated joints are also found automatically, for example two arms welded to the world.
  * `support.passive_contacts: root_low | [geom or body names]`: casters and skids, which may touch the floor without counting as a fall.
  * `keyframes: ["#1"]`: a keyframe by index, for unnamed keyframes.
  * `muscle` actuators are classified, rated at F0 × |gear|.
  * Joint equalities (gear trains, mimic joints) are read as couplings, so an actuator that drives a chain joint through one counts for that chain.
  * A `dex_hand` effector rooted at its palm counts its finger chains.
  * Two feet are a static stance when their sole patches span a support polygon that holds the COM with at least 1 cm margin (`biped`, `flat_feet`).
* Paths may use `<menagerie>` (env `MOVEMENT_LAW_MENAGERIE`), `<models>` (env `MOVEMENT_LAW_MODELS`), `<spec_dir>`.

## 3. Where specs are found

1. specs registered in-process (`movement_law.spec.register_spec(raw)`),
2. every directory on `$MOVEMENT_LAW_SPEC_PATH` (os.pathsep-separated),
3. `<repo>/spec/bodies` in a checkout,
4. the bundled `movement_law/bodies`.

Each may hold `<name>.yaml` or `<name>/body.yaml` (keep the model, the spec and its LICENSE together in one folder).

## 4. Check it

    mlaw check-body my_robot       # derived actuator table, capabilities, problems (exit 1 if any)
    mlaw list-skills --body my_robot

Capabilities decide which skills instantiate: `arm` (>= 3 actuated chain joints to an effector), `effector`, `grasp`,
`legged`, `legs:N`, `support_geometry` (>= 3 point feet or a surface foot), `aerial`, `wheeled`, `fixed_support`,
`actuator:<type>`, `base:<type>`, `support:<mode>`.

## 5. What makes a body work well

* Sensible actuator limits in the MJCF (`forcerange`, `ctrlrange` for motors, `actuatorfrcrange`) — they become the rated limits
  TG-1 grades against unless you cite better ones.
* A keyframe with the robot at rest in its nominal pose.
* Contact geoms on feet / fingers with realistic friction; no overlapping geoms between non-adjacent bodies (the loader's
  `check()` reports contacts present at the initial state).
