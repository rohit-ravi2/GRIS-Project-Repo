# Seed-0 port robustness sweep (dev seeds, 2026-11-27)

Instances 0-5 x each skill's perturbations (nominal / offset / init_noise / mass, as the skill declares), one capped job per cell.
Sample: 16 of the 88 verified seed-0 ports, at least two per body. Dev evidence only: not graded, not a certification run.

| body | skill | pass |
|---|---|---|
| franka_emika_panda | pick_place | 24/24 |
| franka_emika_panda | stack | 18/18 |
| franka_emika_panda | wipe | 18/18 |
| franka_emika_panda | catch_object | 24/24 |
| unitree_go2 | stand_up | 12/12 |
| unitree_go2 | jump | 12/12 |
| unitree_go2 | kick_object | 23/24 |
| skydio_x2 | hover_gust | 12/12 |
| skydio_x2 | land_moving_pad | 12/12 |
| skydio_x2 | waypoints | 12/12 |
| stanford_tidybot | mm_pick_place | 22/24 |
| stanford_tidybot | glide_path | 12/12 |
| trossen_vx300s | open_door | 12/24 |
| trossen_vx300s | stack_tower | 24/24 |
| aloha | press_dual | 18/18 |
| aloha | turn_lever_dual | 18/18 |

Total 273/288 (94.8%). 13 of the 16 cells pass every instance.

Also swept while fixing (item 2):
- throw_object: franka 24/24, vx300s 24/24, toy_arm 24/24.
- squeeze: vx300s 20/24 (instance 4: the jaw command is clamped at the gripper's ctrlrange close limit, a body limit), toy_arm 24/24.
- fetch: tidybot 24/24.

Findings:
- vx300s open_door: instances 0, 2 and 5 fail under every perturbation. The door turns 0.55-0.63 rad against 0.65-0.67 needed, a
  systematic shortfall on some instance geometries (not perturbation sensitivity). The seed-0 port does not hold up there. Open, not diagnosed.
- tidybot mm_pick_place: 2 init_noise cells drift the base 0.016 / 0.033 m (limit 0.01).
- go2 kick_object: 1 miss in 24.
