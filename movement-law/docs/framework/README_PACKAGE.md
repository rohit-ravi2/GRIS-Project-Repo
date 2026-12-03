# movement_law

Product name: **Generalized Robotic Intelligence Software (GRIS)**. The importable package remains `movement_law` until a planned rename.

Simulation-based movement construction from a robot body model and a physical goal. The package includes bundled toy examples and supports selected external models; coverage and limitations are listed below. No demonstrations or training data are used by the included construction workflow.

You give it a robot (one MJCF file plus a short YAML spec) and a skill defined by its physical *effect* ("the object ends at
this spot, at rest", "the base keeps its stance under a 0.5 x body-weight push", "hold position in the air"). It derives what it
needs from the model (actuator types and limits, the joint chain to each end effector, mass and inertia, support contacts),
builds a controller and evaluates it in MuJoCo. The separate TG-1 probe records requested and applied actuator torque for each step when that check is run. A run can write a simulator-specific `certificate.json` and a human-readable `REPORT.md`; the record applies only to its stated model and test grid. The package catalog does not claim general certification.

    pip install .                 # Python >= 3.10, CPU only: mujoco 3.2.x, numpy, scipy, PyYAML
    mlaw list-skills
    mlaw run toy_arm pick_place
    mlaw certify toy_arm pick_place --out cert/

| form factor | bundled body | what it runs today |
|---|---|---|
| fixed-base arm with parallel gripper | `toy_arm` | reach, trace_path, track_target, pick_place, lift_hold, hold_payload, stack, unstack, stack_tower, sort, push_object, topple, slide_rail, press, press_button, tap_sequence, draw_line, wipe, strike, turn_lever, reach_around |
| two arms | `toy_dual_arm` | `<arm skill>_dual` for 12 arm skills (the arm that can do it; the other arm held) |
| legged arm | `toy_legged_arm` | `<arm skill>_legged` for 12 arm skills (the legs hold the stance under the arm) |
| dexterous hand | `toy_hand` | finger_reach, finger_press |
| mobile manipulator (planar base) | `toy_mobile_manip` | reach_while_moving, mm_reach, mm_pick_place, deliver, fetch, mm_press_button |
| legged (point-foot quadruped; 2-DoF and 3-DoF legs) | `toy_quad`, `toy_quad3` | stand_push, crouch, stand_tall, body_tilt, body_roll, body_yaw, com_shift, stand_on_slope, lift_foot, step_in_place |
| aerial (quadrotor) | `toy_quadrotor` | hover, fly_to, land, yaw_turn, waypoints, orbit, vertical_climb, track_point, hover_gust, carry_payload, perch, push_wall |
| wheeled (differential drive) | `toy_diffdrive` | drive_to, turn_in_place, drive_path, push_with_base, park, follow_line, dock, climb_ramp |
| holonomic base modelled as planar joints | `toy_planar` | glide_to, glide_turn, glide_path, glide_park, glide_dock, glide_push |
| 44 Menagerie bodies (arms, mobile manipulators, quadrupeds, bipeds, hands, drones) | `spec/bodies/<id>/body.yaml` (checkout; fetch the models with `models/fetch_menagerie.sh`) | whatever their capabilities instantiate (`mlaw matrix`) |
| humanoid (Unitree G1 + Dex3 hands, research checkout) | `G1`, `G1H` | the v1.0 engine capabilities as `g1_*` skills |

The planned library, reported as two counts side by side (Rohit's skill-counting rules S1-S3 are unsettled, so neither is a skill count): (a) catalog cells (effect x contact mode x form): 140 implemented / 131 verified of 189; (b) distinct behaviours (form variants such as `*_legged`, `*_dual`, `mm_*` collapsed): 109 implemented / 100 verified of 136. `mlaw catalog` prints both. The full table is in [SKILL_CATALOG](SKILL_CATALOG.md)
(`mlaw catalog`). Every bundled skill has a task-instance generator (`mlaw run B S --instance N`, `mlaw certify --generated`;
instances >= 1000 are held out for pre-registered runs).

Docs: [QUICKSTART](QUICKSTART.md) · [BRING_YOUR_OWN_ROBOT](BRING_YOUR_OWN_ROBOT.md) · [ADD_A_SKILL](ADD_A_SKILL.md) ·
[CERTIFICATE](CERTIFICATE.md) · [LIMITATIONS](LIMITATIONS.md) · [SKILL_CATALOG](SKILL_CATALOG.md)

Status: pre-release (0.9.0.dev0), not published. Package source code is MIT; bundled toy-body models are Apache-2.0 (full license text is included with the package). A certificate is a statement about this simulator, this model file and this
grid; it is not a hardware claim. MATRIX-1 (in `results/matrix1`) is a pre-registered body×skill *pilot / dress rehearsal* only:
Rohit has not accepted it as the certification of record, so a cell that passed there is a **MATRIX-1 pilot pass**, not certified.
The first official certification round is MATRIX-2 (prereg draft only; not yet run).
