# Limitations and failure ledger

Honest list of what does not work or is not claimed. Updated with every release.

## Scope

* **Simulation only.** MuJoCo 3.2.7 is the tested version (`<3.3` pinned). No sim-to-real claim of any kind.
* A certificate covers its grid (timesteps, seeds, named perturbations) only.
* Contact, friction and actuator dynamics are whatever the model file says. Motor bandwidth, thermal limits, backlash and
  sensor noise are not modelled unless the MJCF models them.

## Known failures and gaps (open)

| id | what | status |
|---|---|---|
| TG1-NOTE-01 | The legacy humanoid (G1) controllers fail the TG-1 requested-torque bars: startup overshoot on waist / left shoulder / left wrist pitch up to ~190x rated, right wrist pitch at its limit up to 488 ms (strict rerun raised01_a4, 7/7 certified combinations FAIL). Kept as a note; TG-1 is reported, not gating, by default. | open, documented |
| LEG-01 | The `g1_*` skills run the frozen v1.0 engine on the G1 only; they need the research checkout (not in the wheel) and are not re-certified in the certificate format. | open |
| AER-01 | TG-1 does not cover thrust (site) actuators; thrust saturation is not graded. | open |
| SKL-01 | Generic manipulation skills assume a top-down approach and a parallel-jaw gripper. Dexterous hands have finger_reach and finger_press only (no generic hand grasp: pinch/power/in-hand cells are planned). Tendon-coupled hands (Shadow) fail finger_reach: the per-finger IK ignores the coupling. | open |
| SKL-02 | Legged bodies: standing skills (stand_push, crouch, stand_tall, body_tilt/roll/yaw, com_shift, stand_on_slope) plus quadruped lift_foot and step_in_place (static COM transfer, then one foot lifted). There is no gait yet: every walking cell is planned. stand_push is VACUOUS on quadrupeds (a stiff joint hold also survives the push, toy_quad/toy_quad3/go2/spot); it is verified only on booster_t1, where both nulls tip over. The catalog shows `vacuous on ...`. | open |
| BIP-01 | Bipeds (dev single episodes, not claims). Stance skills pass on op3, t1, g1 and fourier_n1, and com_shift passes on Talos, G1, T1 and H1. Single support is NOT solved: a biped lift_foot tips G1, T1 and Talos within ~1 s even with the reduced-support balance Jacobian, so no biped lift/step cell is registered. h1 has no ankle roll, so its lateral COM reach is 1.8 cm and it falls under a push. talos fails stand_push. cassie (line feet, closed chain), berkeley_humanoid and toddlerbot (soft servos) fail. apollo declares foot bodies with no collidable geom (bodies lane). | open |
| LEG-02 | anymal_b/c body_tilt: the feasible pitch with the feet fixed is about 0.02 rad, and the feet slip, so attitude misses by 0.035 rad. | open |
| MOB-01 | Mobile manipulators: the work surface is now derived from the arm's IK envelope (floor if reachable, else the lowest pedestal), with collision-aware detours, IK restarts, gravcomp-aware servo bias and stiffness-derived press depth. google_robot passes press. Holonomic bases (planar joints) have whole-body cells (library6; Tidybot passes reach_while_moving, mm_reach and mm_pick_place). Still failing: Stretch reaches no top-down spot, TIAGo, and RB-Y1 (reports tip 0, which is suspicious). | partly fixed |
| MOB-02 | Wheeled (non-holonomic) mobile manipulators have no drive-then-act sequence, so arm skills run with the base parked where it starts. | open |
| GEN-01 | Generated task instances are drawn from skill-level ranges. A body may be unable to do an instance (e.g. a lateral COM shift on 2-DoF legs); construction then refuses with the measured reach, which counts as a failure, not a skip. | by design, documented |
| HAND-01 | LEAP tip axis (A9, approved by Rohit 2026-11-23 15:27 EST; merged from bodies-dev) is used by construct.hand: fingertips come from the declared tip_axis, else from a derived axis (the LEAP ring finger). finger_reach and finger_press are verified on LEAP, Allegro and toy_hand (single dev episodes; no hand certificate). | resolved for fingertips; grasp cells open |
| AER-02 | Bodies with very weak attitude authority (e.g. the Menagerie Crazyflie 2 model: 1e-5 N m moment gear) get a proportionally slow lateral loop; `fly_to` then misses its settle window. | open |
| SKL-03 | Two counts, always together: (a) 189 catalog cells, 140 implemented and 131 verified; (b) 136 distinct behaviours (form variants collapsed), 109 implemented and 100 verified. 31 implemented cells are form variants of another cell's behaviour. Rohit's skill-counting rules S1-S3 are unsettled: neither count is presented as 'skills'. None is certified-of-record. MATRIX-1 is a pre-registered pilot / dress rehearsal (a pass there is a MATRIX-1 pilot pass, not certified); the first official round is MATRIX-2 (prereg draft only, not yet run). Form-wrapper cells (`*_legged`, `*_dual`) reuse the arm plan: the idle arm is held, or the legs hold the stance. | open |
| VAC-01 | Verification is a single nominal episode plus two nulls (ctrl0, hold). It is not a certificate and does not cover perturbations or seeds. push_wall shows an 8.3 N impact peak against a 0.69 N hold target; only the hold window is graded. land v2 requires being airborne first (v1 was vacuous). | by design, documented |
| BODY-01 | `add-body` drafts are structural guesses (feet, wheels, effectors); they must be reviewed. Hands with many tendons get a generic `dex_hand` effector without grasp synergies. | open |
| BODY-02 | The groundwork v0 specs for H1 and T1 refer to model variants (`right_palm` exists only in the tuned `scene_palm.xml`; T1 body names follow the held-out onboarding name map), so `mlaw check-body H1` / `T1` report name mismatches against the stock models. Left unchanged (they serve the v1 research harness). | open |
| PKG-01 | Package source code is MIT; bundled toy-body model assets are Apache-2.0 and include the full license text. Third-party models keep their upstream licenses and are fetched separately. Four Menagerie folders are listed as pending redistribution decisions (Skydio X2, Apollo, Stretch, KUKA iiwa — Drake notice kept). | open |

## Things that look like failures but are by design

* `NOT-COVERED` TG-1 verdict on a quadrotor: nothing gradable, so never reported as a pass.
* Release seeds (>= 100) are refused for the legacy skills so held-out sets are never spent by the library.
