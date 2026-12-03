# Distinctness audit of the skill catalog — 2026-11-27

Skeptical pass over all 132 catalog rows (`skills/catalog.py` T), done before adding more rows toward 150. **No row has been merged**: every merge below is a *proposal* awaiting the owner's go. Status per row is from the committed evidence ledgers (primary + ports, any form variant): verified / implemented / planned. Nothing here is a certification claim; MATRIX-1 results are a pilot pass only.

## Rules

Two rows are flagged as one behaviour (merge candidate) when the goal's effect test is the same and they differ only by:

- **(a) form / body part** — which locomotion mode or limb makes the contact (wheels, holonomic base, thrust, gait; hand, foot, fingertip; legacy-G1 re-host), within the same level (base vs effector);
- **(b) parameter** — direction, sign, rotation axis, distance, speed, end angle, path shape, disturbance type;
- **(c) constraint** — an added clearance, obstacle or terrain condition on the same effect;
- **(d) repetition / composition** — the same act repeated, sequenced, or chained with another row.

Rows stay distinct when they differ in **end-state type** (relocate vs reorient vs hold vs actuate vs separate vs join), **contact mode** (grasp, push, strike, tool, press, sliding, in-hand, loose payload), or **level** (moving the robot's base vs moving an effector or object).

## Honest counts

| counting rule | behaviours (classes) | implemented | verified |
|---|---|---|---|
| catalog as of HEAD (rows) | 132 | 105 | 96 |
| moderate: merge (a) form re-hosts, legacy G1, (d) repetition only | 94 | 78 | 74 |
| strict: merge (a)-(d) | 61 | 52 | 48 |
| strict, and the 9 weak keeps below also merged | 52 | 43 | 39 |

**Recommended figure to defend: the strict count, 61 behaviours (52 implemented, 48 verified).** The row count (132) mostly counts forms and parameters; 150 rows is not 150 behaviours. Reaching 150 *strict* behaviours would need ~89 genuinely new effects or contact modes.

## Merge candidates (proposed, not applied)

| keep (representative) | merge candidate | rule | status | one-line verdict |
|---|---|---|---|---|
| `bimanual_lift` | `bimanual_carry` | subset | verified | merge candidate: bimanual_lift plus translation |
| `body_tilt` | `body_roll` | b: parameter (rotation axis) | verified | merge candidate: body_tilt about the roll axis |
| `body_tilt` | `body_yaw` | b: parameter (rotation axis) | verified | merge candidate: body_tilt about the yaw axis |
| `carry_payload` | `carry_load` | a: form | planned | merge candidate: legged form (planned) |
| `carry_payload` | `g1_carry` | a: form | implemented | merge candidate: legacy G1 form |
| `catch_object` | `g1_catch` | a: form | implemented | merge candidate: legacy G1 catch |
| `climb_ramp` | `climb_step` | a: form / c: terrain | planned | merge candidate: relocate onto higher ground by gait (planned) |
| `climb_ramp` | `descend_step` | a: form / c: terrain | planned | merge candidate: climb_step reversed (planned) |
| `climb_ramp` | `cross_gap` | a: form / c: terrain | planned | merge candidate: relocate across a terrain gap (planned) |
| `climb_ramp` | `terrain_follow` | a: form / c: terrain | verified | merge candidate: path whose height profile is set by known terrain: terrain constraint (cross-form with climb_ramp) |
| `crouch` | `stand_tall` | b: parameter (translation DOF / sign) | verified | merge candidate: crouch with the opposite sign |
| `crouch` | `com_shift` | b: parameter (translation DOF / sign) | verified | merge candidate: same fixed-stance posture regulation, horizontal COM DOF |
| `dock` | `glide_dock` | a: form | verified | merge candidate: same Docked goal, holonomic form |
| `drive_path` | `walk_path` | a: form / c: constraint | planned | merge candidate: same, by gait (planned) |
| `drive_path` | `follow_line` | a: form / c: constraint | verified | merge candidate: continuous corridor instead of waypoints: path parameterisation |
| `drive_path` | `glide_path` | a: form / c: constraint | verified | merge candidate: same BaseVisited goal, holonomic form |
| `drive_path` | `waypoints` | a: form / c: constraint | verified | merge candidate: same BaseVisited goal by thrust |
| `drive_path` | `orbit` | a: form / c: constraint | verified | merge candidate: BaseVisited on a circle: path shape is a parameter |
| `drive_path` | `drive_through_gates` | a: form / c: constraint | verified | merge candidate: waypoint path with tight clearance: constraint |
| `drive_path` | `glide_orbit` | a: form / c: constraint | verified | merge candidate: circle with the heading coupled to the centre: a heading constraint added to a path (merge with orbit) |
| `drive_to` | `walk_to` | a: form / b: parameter / c: constraint | planned | merge candidate: same point goal by gait: form (planned) |
| `drive_to` | `side_step` | a: form / b: parameter / c: constraint | planned | merge candidate: walk_to sideways: direction parameter (planned) |
| `drive_to` | `trot_to` | a: form / b: parameter / c: constraint | planned | merge candidate: walk_to with a dynamic gait: gait parameter (planned) |
| `drive_to` | `glide_to` | a: form / b: parameter / c: constraint | verified | merge candidate: same BaseAt point goal; holonomic vs diff-drive is the form |
| `drive_to` | `fly_to` | a: form / b: parameter / c: constraint | verified | merge candidate: same point goal by thrust: form |
| `drive_to` | `vertical_climb` | a: form / b: parameter / c: constraint | verified | merge candidate: point goal with a speed cap: parameter |
| `drive_to` | `fly_through_window` | a: form / b: parameter / c: constraint | verified | merge candidate: point goal through an aperture: clearance constraint |
| `drive_to` | `brake_at_mark` | a: form / b: parameter / c: constraint | verified | merge candidate: stop at a mark from a gated entry speed: drive_to with an entry-speed condition (parameter) |
| `drive_to` | `g1_walkto` | a: form / b: parameter / c: constraint | implemented | merge candidate: legacy G1 re-host of walk_to: form |
| `fall_safely` | `g1_fall` | a: form | implemented | merge candidate: legacy G1 fall |
| `finger_gait` | `in_hand_roll` | b: mechanism of the same in-hand reorientation | planned | merge candidate: in-hand reorientation by rolling |
| `hook_pull` | `tool_pull` | a: tool vs hooked effector | verified | merge candidate: pull an object closer with a held rake: same effect as hook_pull with a tool instead of a hook |
| `hover` | `hover_gust` | b: disturbance | verified | merge candidate: hover under a gust |
| `land` | `perch` | b: parameter (target height / motion) | verified | merge candidate: land on a raised platform |
| `land` | `land_moving_pad` | b: parameter (target height / motion) | verified | merge candidate: land on a translating pad (moving target) |
| `lift_foot` | `step_in_place` | d: sequencing | verified | merge candidate: lift_foot for each foot in turn (same FeetLifted goal) |
| `open_door` | `legged_open_door` | d: composition | planned | merge candidate: open_door then walk through (planned) |
| `park` | `glide_park` | a: form | verified | merge candidate: same BasePose goal, holonomic form |
| `pick_place` | `hold_payload` | a: form / c: constraint / d: repetition / subset | verified | merge candidate: grasp and hold at a pose: same as lift_hold |
| `pick_place` | `lift_hold` | a: form / c: constraint / d: repetition / subset | verified | merge candidate: the grasp-and-lift half of pick_place |
| `pick_place` | `unstack` | a: form / c: constraint / d: repetition / subset | verified | merge candidate: pick from the top of a stack |
| `pick_place` | `sort` | a: form / c: constraint / d: repetition / subset | verified | merge candidate: several pick_places |
| `pick_place` | `fetch` | a: form / c: constraint / d: repetition / subset | verified | merge candidate: pick_place with base travel (mobile form) |
| `pick_place` | `deliver` | a: form / c: constraint / d: repetition / subset | verified | merge candidate: pick_place with base travel (mobile form) |
| `pick_place` | `legged_pick` | a: form / c: constraint / d: repetition / subset | planned | merge candidate: pick_place from a legged base (planned) |
| `pick_place` | `pick_from_clutter` | a: form / c: constraint / d: repetition / subset | verified | merge candidate: pick with neighbours to avoid: clearance constraint |
| `pick_place` | `shelf_place` | a: form / c: constraint / d: repetition / subset | verified | merge candidate: place under a ceiling (side approach): clearance constraint |
| `pick_place` | `g1_place` | a: form / c: constraint / d: repetition / subset | implemented | merge candidate: legacy G1 place |
| `power_grasp` | `tool_grip` | a: form / b: load | planned | merge candidate: power grasp under a tool load |
| `power_grasp` | `g1_wrap` | a: form / b: load | implemented | merge candidate: legacy G1 wrap |
| `press` | `finger_press` | a: form | verified | merge candidate: fingertip form (dex) |
| `push_object` | `sweep` | a: body part / d: repetition | verified | merge candidate: push several objects into a zone (repetition) |
| `push_object` | `foot_push` | a: body part / d: repetition | verified | merge candidate: push to a target with a foot |
| `push_with_base` | `loco_push` | a: form | planned | merge candidate: push while walking (planned) |
| `push_with_base` | `glide_push` | a: form | verified | merge candidate: chassis push, holonomic form |
| `reach` | `reach_around` | a: form / c: constraint | verified | merge candidate: reach with an obstacle to clear |
| `reach` | `reach_while_moving` | a: form / c: constraint | verified | merge candidate: reach with the base joining in (mobile form) |
| `reach` | `finger_reach` | a: form / c: constraint | verified | merge candidate: multi-point reach with fingertips (dex form) |
| `recover_push` | `g1_push` | a: form | implemented | merge candidate: legacy G1 push recovery (stance_step) |
| `stack` | `stack_tower` | d: repetition | verified | merge candidate: stack twice |
| `stand_push` | `stand_on_slope` | b: disturbance parameter | verified | merge candidate: keep standing; the disturbance is an incline |
| `stand_push` | `stand_on_moving` | b: disturbance parameter | planned | merge candidate: keep standing; the disturbance is floor motion (planned) |
| `strike` | `tap_sequence` | a: body part / d: repetition | verified | merge candidate: several strikes in order |
| `strike` | `kick_object` | a: body part / d: repetition | verified | merge candidate: strike with a foot toward a zone |
| `throw_object` | `g1_throw` | a: form | implemented | merge candidate: legacy G1 throw |
| `topple` | `pivot_object` | b: end angle of the same edge pivot | verified | merge candidate: edge pivot stopped leaning on a wall |
| `topple` | `flip_object` | b: end angle of the same edge pivot | verified | merge candidate: edge pivot pushed to 180 deg against a stop |
| `turn_in_place` | `turn_on_spot` | a: form | planned | merge candidate: same by stepping (planned) |
| `turn_in_place` | `glide_turn` | a: form | verified | merge candidate: same BaseYaw goal, holonomic |
| `turn_in_place` | `yaw_turn` | a: form | verified | merge candidate: same BaseYaw goal by thrust |
| `wipe` | `draw_line` | b: path parameter | verified | merge candidate: sliding force band along a set line instead of a distance |

## Kept, but weak (a skeptic can argue these)

| row | effect / contact mode | status | verdict |
|---|---|---|---|
| `body_track` | support:posture:tracking / stance | verified | keep (weak): COM-height trajectory tracking vs crouch's setpoint: tracking vs regulation is the only difference (same DOF, same contacts) |
| `face_target` | reorient:base:tracking / thrust | verified | keep (weak): heading tracking vs track_point's position tracking: orientation vs position reference; same thrust, no contact |
| `square_to_wall` | reorient:object:contact_align / push | verified | keep (weak): end state is a contact-fixed yaw (face flush to a fence), not a position: push_object leaves yaw free; but it is a push to a wall |
| `slide_to_edge` | relocate:object:edge / sliding | verified | keep (weak): sliding (top contact) to an overhang that enables a grasp; a skeptic reads push_object to an edge target |
| `turn_lever` | constrained_rotation / push | verified | keep (weak): same hinged-mechanism JointRotated effect as open_door; contact mode push vs grasp |
| `slide_rail` | constrained_translation / push | verified | keep (weak): same JointTranslated effect as open_drawer; contact mode push vs grasp |
| `push_wall` | sustained_force:aerial / thrust_contact | verified | keep (weak): sustained force by the whole aerial body vs press by an effector (base vs effector level) |
| `bimanual_rotate` | reorient:object:bimanual / bimanual | verified | keep (weak): reorient (yaw) a two-arm-held object vs relocate it (bimanual_lift/carry); same squeeze contacts |
| `track_target` | relocate:effector:tracking / none | verified | keep (weak): effector tracking vs track_point base tracking: same tracking goal, different level |

## Kept (distinct effect or contact signature)

| row | effect | contact mode | forms | status |
|---|---|---|---|---|
| `balance_object` | support:object | push | arm | verified |
| `bimanual_lift` | contact:grasp:bimanual | bimanual | dual_arm | verified |
| `body_tilt` | reorient:base | stance | legged | verified |
| `carry_loaded` | transfer:object:loose_payload | tool | mobile_manip | verified |
| `carry_payload` | transfer:load:aerial | thrust | aerial | verified |
| `catch_object` | absorb_momentum:object | grasp | arm | verified |
| `climb_ramp` | relocate:base:ramp | rolling | wheeled | verified |
| `crouch` | support:posture | stance | legged | verified |
| `dock` | relocate:base:contact | rolling | wheeled | verified |
| `drive_path` | relocate:base_path | rolling | wheeled | verified |
| `drive_to` | relocate:base | rolling | wheeled | verified |
| `fall_safely` | absorb_momentum | whole_body | quadruped, biped | planned |
| `finger_gait` | reorient:object:in_hand | in_hand | dex_hand | planned |
| `g1_wipe` | sustained_force | tool_sliding | humanoid_g1 | implemented |
| `handover` | transfer:object | grasp | dual_arm | planned |
| `hook_pull` | relocate:object:hook | hook | arm | verified |
| `hover` | support:hover | thrust | aerial | verified |
| `insert_peg` | join:insert | grasp | arm, dual_arm | planned |
| `jump` | impulse:base | flight | quadruped, biped | verified |
| `land` | absorb_momentum | thrust | aerial | verified |
| `lift_foot` | support:reduced | stance_lift | quadruped, biped | verified |
| `open_door` | constrained_rotation:door | grasp | arm, mobile_manip, legged_arm | verified |
| `open_drawer` | constrained_translation:drawer | grasp | arm, mobile_manip | planned |
| `park` | relocate:base:pose | rolling | wheeled | verified |
| `pick_place` | relocate:object | grasp | arm, mobile_manip, legged_arm, dual_arm | verified |
| `pinch_hold` | contact:grasp:pinch | pinch | dex_hand | planned |
| `pour` | reorient:object:pour | grasp | arm, dual_arm | planned |
| `power_grasp` | contact:grasp:power | power_wrap | dex_hand | planned |
| `press` | sustained_force | press | arm, legged_arm, dual_arm | verified |
| `press_button` | actuate:button | press | arm, mobile_manip | verified |
| `push_object` | relocate:object | push | arm, legged_arm, dual_arm | verified |
| `push_with_base` | relocate:object | base_push | wheeled | verified |
| `reach` | relocate:effector | none | arm, mobile_manip, legged_arm, dual_arm | verified |
| `recover_push` | support:recover | stance_step | quadruped, biped | planned |
| `regrasp` | reorient:object:regrasp | grasp | arm | verified |
| `roll_object` | relocate:object:roll | rolling_contact | arm | planned |
| `scoop` | relocate:object:scoop | tool | arm | verified |
| `sit_down` | support:posture:sit | whole_body | quadruped, biped | verified |
| `squeeze` | contact:grasp:force | grasp | arm, dex_hand | verified |
| `stack` | join | grasp | arm, dual_arm, legged_arm | verified |
| `stand_push` | support:maintain | stance | legged | verified |
| `stand_up` | support:posture:stand_up | whole_body | quadruped, biped | verified |
| `strike` | impulse | strike | arm | verified |
| `throw_object` | impulse:release | grasp | arm | verified |
| `topple` | reorient:object | push | arm | verified |
| `tow` | relocate:object:tow | tow | wheeled | planned |
| `trace_path` | relocate:effector_path | none | arm, dual_arm, legged_arm | verified |
| `track_point` | relocate:base:tracking | thrust | aerial | verified |
| `turn_in_place` | reorient:base | rolling | wheeled | verified |
| `turn_knob` | constrained_rotation:knob | grasp | arm, dex_hand | planned |
| `unscrew_cap` | separate:unscrew | grasp | arm | verified |
| `wipe` | sustained_force:sliding | sliding | arm, dual_arm, legged_arm | verified |

## Specific pairs the owner asked about

- **glide_orbit vs orbit** — merge candidate (b/c): glide_orbit is orbit's circle plus a heading-to-centre constraint; the coupling is a constraint, not a new effect.
- **face_target vs track_target** — keep (weak): face_target tracks a moving HEADING with the base (no position change); track_target tracks a POSITION with an effector; nearest true sibling is track_point (base position tracking), still orientation vs position.
- **terrain_follow vs waypoints / fly_to** — merge candidate (c): with the terrain known at plan time this is a base path whose height profile is fixed by the ground; grouped with climb_ramp (terrain class).
- **square_to_wall vs push_object / pivot_object** — keep (weak): end state is a contact-fixed yaw (face flush), not a position (push_object) or a tilt (pivot_object).
- **brake_at_mark vs drive_to / park** — merge candidate (b): drive_to with an entry-speed condition; the stopping distance is a parameter of the approach.
- **body_track vs crouch / stand_tall** — keep (weak): trajectory tracking vs setpoint regulation of the same DOF.
- **carry_loaded vs deliver** — keep: the payload is never grasped (object-in-tool contact) and must never touch robot or world; deliver grasps.
- **bimanual_rotate vs bimanual_lift / bimanual_carry** — keep (weak): reorient vs relocate end state; same squeeze contacts.

## Proposed actions (await go)

1. Report the strict figure (61; 48 verified) alongside the row count everywhere a count is quoted (SKILL_CATALOG header, README).
2. Optionally add a `behaviour_class` column to catalog rows from this audit (classes in docs/framework/DISTINCTNESS_AUDIT_20261127_classes.py) so `mlaw catalog` prints both counts; rows and cells are kept (form coverage is still useful), only the behaviour count collapses.
3. Future rows: only new end-state types or contact modes; no new form re-hosts or parameter variants counted as behaviours.

MIT licence. Generated from docs/framework/DISTINCTNESS_AUDIT_20261127_classes.py against catalog HEAD bfd73373.

## Addendum: rows added after the audit

| row | nearest rows | verdict |
|---|---|---|
| wall_lift (relocate:object:pinned_lift, pin_slide, arm) | push_object, square_to_wall, pick_place, bimanual_lift | **keep (strict)**: the object is held off the floor by a single effector pressing it into a wall, with no grasp, no squeeze between two effectors and no floor support. The contact signature {robot, wall} only, sustained aloft, appears in no other row. Discriminated by friction asymmetry: with the wall's friction raised to the effector's, the toy fails (rise 19 mm, never pinned) and Franka refuses to build (no lift margin). |

| pump_swing (excite:oscillation, intermittent_push, arm) — brainstorm #1 | strike, tap_sequence, turn_lever, balance_object | **keep (strict)**: new end-state type. The object's *oscillation amplitude* (energy) is the goal, not a pose, an angle or a displacement. The pendulum must swing ±A on both sides in the last 2 s while touched ≤ 40% of that window (observed 3–8%). Holding it tilted (one side only) and a pump that never retreats (constant contact) both fail (test). Verified on toy_arm, franka and vx300s; sweep 36/36. |

| damp_swing (absorb_momentum:oscillation, brake_push, arm) — brainstorm #2 | catch_object, land, perch, balance_object, pump_swing | **keep (strict)**: new end state. A *constrained* object's oscillation energy is removed and the object is RELEASED. For the last 1.5 s the bob is within ±0.02 rad and untouched; held still while touched fails (test), and a passive swing fails (both nulls end at 0.18 rad). The other absorb rows absorb free bodies (catch) or the robot's own momentum (land/perch). Toy, franka and vx300s; sweep 36/36. |

| spin_up (impart:angular_rate, tangential_strike, arm) — brainstorm #3 | turn_lever, turn_knob_arm (factory), open_door, pump_swing, strike | **keep (strict)**: new end-state type. The goal is a sustained *angular rate* of a free lever on a vertical axle (mean |dθ/dt| ≥ ω* over the last 2 s, robot touching ≤ 30% of that window), not an angle (turn_lever/open_door) and not an oscillation (pump_swing: a hanging pendulum). Vacuity: both do-nothing nulls end at rate 0. Discriminator test: a bar turned to an angle and left fails, and the same rate while held fails. Dev sweeps 36/36 (toy_arm, franka, vx300s; 12 each). Plan-side fix during the build (no goal change): lower as soon as the bar clears the wait point and follow it while descending. |

Post-addendum counts: rows 136 (109 implemented / 100 verified); strict 65 (56 / 52); strict with the weak keeps also merged: 56 (47 / 43). No merges applied. Scope set 08:07 EST: stop at 100 verified. trap_rolling (#4) and later candidates are not built (trap_rolling draft parked off-tree).

## Strict-keep candidates (brainstorm, 2026-11-27 07:30 EST; nothing implemented by this section)

**Rule applied:** a candidate is listed only if it adds a new **end-state type**, a new **contact mode**, or a new **level** (an effect class reached by a form that has no row for it). It must survive the strict tier under every counting rule (S1–S3), so a different parameter, object or target does not qualify.

**Excluded:**
- the factory's 10 specs;
- dex-hand rows (P-B5);
- quadruped gait rows (P-B2; Spot and Spot-arm are not evidence);
- fall_safely;
- any g1_* row;
- compositions of existing rows (e.g. open_door then drive_through).

**Ranking:** strength of distinctness first, then feasibility in the current engine (MuJoCo 3.2.7, rigid bodies, our scene builder).

**Feasibility:** H = buildable with today's builders and goal helpers; M = needs one new scene primitive (tendon, hinge pendulum, spring latch, flex) or a new controller piece; L = needs deformables or a capability we lack.

**Bodies:** "toy" = the matching toy body. Real bodies are Menagerie bodies already in spec/bodies, and bodies marked (?) are plausible but untested.

| # | candidate | effect : contact mode : form | strict basis (vs nearest rows) | discriminating signature / vacuity null | feas. | bodies |
|---|---|---|---|---|---|---|
| 1 | pump_swing | excite:oscillation : intermittent_push : arm | new end-state: the object's *energy/amplitude*, not a pose (nearest: strike, turn_lever) | a world-hinged pendulum reaches ≥ A rad amplitude for its last N cycles while touched < 30% of the time; hold/ctrl0 leave it at rest | H/M | toy_arm, franka, vx300s, ur5e |
| 2 | damp_swing | absorb_momentum:oscillation : push/grasp : arm | new end-state: a *constrained* object brought from swinging to rest (catch/land absorb free bodies) | amplitude goes from ≥ A0 to ≤ ε and stays there, touched by the robot only; null: it keeps swinging (lightly damped hinge) | H | toy_arm, franka, vx300s |
| 3 | spin_up | impart:angular_rate : tangential_strike : arm | new end-state: a sustained *rate*, not an angle (turn_lever/turn_knob end on an angle) | a free axle wheel holds ω ≥ ω* over the last T s; touched only intermittently | H | toy_arm, franka, ur5e, kinova_gen3 |
| 4 | trap_rolling | absorb_momentum:object : block (no grasp) : arm | new contact mode for absorb:object (catch_object grasps) | a ball rolling at v0 ends at rest against the effector + floor only, no jaw squeeze (fingers open, one-sided contact) | H | toy_arm, franka, vx300s |
| 5 | lean_prop | support:object:propped : place : arm | new end-state: a slab left *statically leaning* on a wall (contacts {floor, wall} only, tilt in a band) after release | the robot isn't touching; tilt ∈ [θ1, θ2] for T s; null: slab flat/upright | H | toy_arm, franka, vx300s, xarm7 |
| 6 | hang_on_peg | relocate:object:suspended : grasp→release : arm | new end-state: the object supported *only* by a peg (no floor or table); shelf_place/stack end on top surfaces | after release, the object's only contacts are the peg, z > floor; null: object stays on the table | M (ring as a capsule loop) | toy_arm, franka, ur5e |
| 7 | pry_lift | relocate:object:lever : lever_via_fulcrum : arm | new contact mode: force transmitted through a free plank on a fulcrum (tool_pull/scoop use a held tool) | the payload on the far end rises ≥ h while the robot touches only the near end of the plank; null: payload stays down | M | toy_arm, franka, vx300s |
| 8 | tray_steer | relocate:object:via_support : held_tray_tilt : arm | new contact mode: the object is moved *only* by tilting its support (it never touches the robot) | the ball reaches the target region on the tray; robot↔ball contact count = 0; null: ball stays | M | toy_arm, franka |
| 9 | pivot_walk | relocate:object:corner_walk : alternating_pivot : arm | new contact mode: translation of a box by alternating corner pivots (no sliding at the floor) | the box moves ≥ d while its floor contact stays on ≤ 2 corners per phase with near-zero slip; null: box stays | L/M | franka, kuka_iiwa_14, ur10e |
| 10 | dribble | impulse:sustained_ballistic : repeated_strike : arm | new end-state: the object is kept in a *ballistic cycle* (N bounces, never caught or resting); tap_sequence taps a fixed target | ≥ N floor bounces within the region, ball apex ≥ h each cycle; null: one bounce and then rest | M | toy_arm, franka, ur5e |
| 11 | deflect_moving | impulse:moving_object : strike : arm | new end-state: redirecting an *incoming* object's velocity (strike hits resting objects) | the ball's outgoing heading lies within ±α of the goal direction, from an incoming heading > 60° away | M | toy_arm, franka, ur5e |
| 12 | hoist_by_cable | relocate:object:transmission : pull_tendon : arm | new contact mode: actuation through a pulley tendon (slide_rail/open_drawer move the handled body itself) | the remote weight rises ≥ h; the robot never touches the weight; null: weight stays | M (spatial tendon + pulley site) | toy_arm, franka, vx300s |
| 13 | snap_latch | join:latched : press_fit : arm | new end-state: a *bistable* join held by a detent (stack/insert end free or sitting in a seat) | the lid slider ends past the detent and stays when pulled with probe force F; null: lid open | M (spring/detent joint) | toy_arm, franka, ur5e |
| 14 | toggle_switch | actuate:bistable : push : arm | new end-state: a two-state mechanism *left in the other state* (press_button is a momentary spring return) | the switch joint ends in the far well and stays after release; null: stays in the start well | H/M | toy_arm, franka, vx300s, xarm7 |
| 15 | unjam | separate:jammed : wiggle_grasp : arm | new contact mode: extraction from a high-friction fit by oscillation (unstack/unscrew lack this) | the object exits the bore when a straight pull with the same force cap fails (built-in discriminator); null: stays | M | franka, ur5e, kuka_iiwa_14 |
| 16 | aerial_push_object | relocate:object : thrust_contact : aerial | new level: no aerial row moves a free object (push_wall pushes the world) | a box on the floor moves ≥ d toward the target, touched only by the drone's body or guard; null: stays | M | toy_quadrotor, skydio_x2 |
| 17 | aerial_press_button | actuate:button : thrust_contact : aerial | new level for actuate (arm/mobile only) | a wall button is depressed past its trip depth for T s by the airframe; null: not pressed | M | toy_quadrotor, skydio_x2 |
| 18 | aerial_knock_off | impulse:object : body_strike : aerial | new level for impulse (arm/legged only) | an object on a pedestal ends on the floor ≥ r away; drone touches it ≤ 0.2 s (impulse, not push) | M | toy_quadrotor, skydio_x2 |
| 19 | aerial_tether_tension | sustained_force:tether : tension : aerial | new contact mode: force via a tether to a ground anchor (push_wall is compressive) | tendon tension ≥ F for T s while hovering in place; null: slack | M (tendon to anchor) | toy_quadrotor, skydio_x2, crazyflie(?) |
| 20 | herd_objects | relocate:objects : base_push_planar : planar_base | new level: multi-object relocation by a mobile base (sweep is effector-level) | ≥ k of n pucks end inside a pen; base-only contact; null: none in the pen | H | toy_planar, tidybot (base only) |
| 21 | base_toggle_door | constrained_rotation:door : base_push : planar_base/wheeled | new level: hinged-mechanism actuation by the *base* body (open_door/mm_open_door use the effector) | the door hinge passes θ with only base contacts; null: closed | H/M | toy_planar, toy_diffdrive, tidybot |
| 22 | brace_against_wall | support:maintain:braced : stance+environment_contact : legged | new contact mode: support that relies on a deliberate *non-foot* environment contact (stand_push uses feet only) | survives a lateral push P that the unbraced stance fails (built-in discriminator) with a body/leg contact on the wall | M | go2, anymal_c, a1 (stance only, no gait) |
| 23 | self_right | reorient:base:supine_to_prone : whole_body : legged | new end-state: from fully inverted (stand_up starts prone) | base up-axis goes from z < −0.8 to > 0.9, feet down; null: stays inverted | M | go2, a1, anymal_c (not a gait) |
| 24 | biped_stance_kick? | — | rejected while brainstorming: kick_object already covers biped | — | — | — |
| 25 | bimanual_pull_apart | separate:bimanual : opposed_grasp : dual_arm | new level for separate (arm only) and a new contact mode (two opposed grasps) | two halves joined by a friction slider end ≥ d apart; each half touched by one arm; null: joined | M | toy_dual_arm, aloha (ALOHA bimanual grasp is unported, risk) |
| 26 | stabilise_and_turn | separate:unscrew:bimanual : hold+twist : dual_arm | new contact role: one arm *fixtures* the free jar (unscrew_cap's jar is fixed) | the cap comes off while the jar body yaws < 5°; null: cap stays | M | toy_dual_arm, aloha |
| 27 | dual_arm_fixture_wipe? | — | rejected: wipe with a fixtured object is composition | — | — | — |
| 28 | mm_herd_through_door? | — | rejected: composition | — | — | — |
| 29 | balance_pole_effector | support:object:inverted : unactuated_hinge_on_effector : arm | new end-state: an *unstable* equilibrium of an object (balance_object is a ball on a plate, stable with tilt) | a pole hinged on the effector stays within ±θ for T s; null falls within 1 s | M | toy_arm, franka, ur5e |
| 30 | slide_under_lift | — | rejected: scoop (tool : relocate) | — | — | — |
| 31 | drape_cloth | relocate:deformable : grasp : arm | new contact mode/object class (flex) | ≥ x% of cloth vertices hang over the bar | L (flexcomp, slow) | franka |
| 32 | fold_cloth | reorient:deformable : grasp : arm | new end-state (deformable configuration) | corner A within r of corner B, cloth flat | L | franka, aloha |
| 33 | route_cable | relocate:deformable:path : grasp : arm | new contact mode (cable around posts) | cable passes the posts in order | L (cable plugin) | franka |
| 34 | wedge_door | support:mechanism:blocked : place : arm | new end-state: a mechanism *held open by a placed object* after release | the spring door stays at θ ≥ θ* with only the wedge touching; null: door closes | M | franka, vx300s |
| 35 | stop_turnstile_at | constrained_rotation:index : intermittent_push : arm | new end-state: a free-spinning indexer stopped in a detent slot k ≠ start (ratchet) | ends in slot k, robot not touching; null: stays in slot 0 | M | toy_arm, franka |
| 36 | wheeled_wheelie? | — | rejected: no Menagerie diff-drive body (toy only, so not verifiable on a real body) | — | — | — |
| 37 | aerial_perch_inverted? | — | rejected: a perch variant | — | — | — |
| 38 | hold_door_open | sustained_force:mechanism : push : arm | new end-state: sustained *counter-torque* holding a spring door at angle (press is against a rigid surface) | door at θ ± δ for T s against a spring; release closes it (built-in discriminator) | H | toy_arm, franka, tidybot |
| 39 | legged_lean_push_box | relocate:object:stance_lean : body_push : legged | new contact mode for legged object relocation without gait (loco_push is gait) | box moves ≥ d with feet stationary (no step); null: stays | M | go2, anymal_c (stance only) |
| 40 | throw_to_bounce_in | impulse:release:bank : grasp : arm | new end-state: a bank shot (target reached only after a wall rebound) | the ball touches the wall before entering the bin; a direct throw at the same budget can't reach it (geometry) | M | franka, ur5e |
| 41 | catch_on_tray | absorb_momentum:object : support_catch : arm | new contact mode: catching on a flat held surface without grasp | a dropped ball ends at rest on the held tray; never squeezed | M | toy_arm, franka |
| 42 | tidybot_hold_door_drive? | — | rejected: composition | — | — | — |
| 43 | plunger_pump | actuate:cyclic : press : arm | new end-state: a cumulative counter (N strokes of a spring plunger) rather than one state | the counter (pumped volume proxy) ≥ N; null: 0 | H/M | toy_arm, franka |
| 44 | crank_wind | constrained_rotation:continuous : grasp_follow : arm | weak; listed for completeness: probably a turn_knob parameter (more turns) → **not strict**, do not build | — | — | — |

Rejected rows (24, 27, 28, 30, 36, 37, 42, 44) stay in the table so the reasoning is visible. That leaves **36 strict candidates**: 32 buildable now (H or M) and 4 L (#9 pivot_walk plus the 3 deformables).

### Recommended order (feasibility × strength, one row per increment)
1. **H, distinct end-state:**
   - pump_swing (1)
   - damp_swing (2)
   - spin_up (3)
   - trap_rolling (4)
   - lean_prop (5)
   - toggle_switch (14)
   - hold_door_open (38)
   - herd_objects (20)
   - base_toggle_door (21)
2. **M, new primitive reused by several rows:**
   - the hinge pendulum (1, 2, 29);
   - the spring/detent joint (13, 14, 34, 35, 43);
   - the tendon (12, 19);
   - the aerial airframe contacts (16, 17, 18).
3. **Legged non-gait (stance only):** brace_against_wall (22) and self_right (23). These need checking against P-B2 first; they are not gait rows.
4. **L (deformables):** park until the user decides.

**Ceiling:** 133 rows + 32 buildable = 165 if every candidate lands. That makes 150 rows reachable under the moderate count. Under STRICT, 62 + 32 = 94 at most, so **150 is not reachable under the strict rule**. That is the honest consequence of the counting choice.
