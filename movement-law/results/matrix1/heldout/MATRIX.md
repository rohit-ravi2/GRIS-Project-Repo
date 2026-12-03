# MATRIX-1 grade

cells 803/803 (complete: True); counts {'CERTIFIED': 323, 'PASS': 0, 'VACUOUS': 27, 'PARTIAL': 23, 'REFUSED': 148, 'FAIL': 282, 'NONDET': 0, 'ERROR': 0}

| slice | n | certified | rate | Wilson 95% | partial | vacuous | refused | fail | error |
|---|---|---|---|---|---|---|---|---|---|
| all | 803 | 323 | 0.4022 | (0.3689, 0.4365) | 23 | 27 | 148 | 282 | 0 |
| real (Menagerie) bodies | 642 | 206 | 0.3209 | (0.2859, 0.358) | 17 | 19 | 142 | 258 | 0 |
| toy bodies | 161 | 117 | 0.7267 | (0.6532, 0.7897) | 6 | 8 | 6 | 24 | 0 |
| support: aerial | 36 | 24 | 0.6667 | (0.5033, 0.7979) | 0 | 0 | 0 | 12 | 0 |
| support: fixed_base | 367 | 217 | 0.5913 | (0.5403, 0.6404) | 8 | 0 | 22 | 120 | 0 |
| support: legged | 250 | 65 | 0.26 | (0.2095, 0.3177) | 14 | 27 | 51 | 93 | 0 |
| support: mounted | 18 | 4 | 0.2222 | (0.09, 0.4522) | 0 | 0 | 10 | 4 | 0 |
| support: wheeled | 132 | 13 | 0.0985 | (0.0585, 0.1612) | 1 | 0 | 65 | 53 | 0 |

skills certified on >= 1 body: 75/89; on >= 1 real body: 59; on >= 2 real bodies: 31
distinct (effect, contact mode) behaviours certified: 56 (real bodies: 50)
bodies with >= 1 certified cell: 39/54 (real: 29)
TG-1 among certified cells (reported, not gating): {'CLEAN': 253, 'FAIL': 21, 'THIN': 49}

## per body

| body | cells | certified | partial | fail+refused | other |
|---|---|---|---|---|---|
| agility_cassie | 8 | 0 | 0 | 8 | 0 |
| aloha | 33 | 13 | 0 | 20 | 0 |
| anybotics_anymal_b | 10 | 2 | 1 | 5 | 2 |
| anybotics_anymal_c | 10 | 2 | 0 | 6 | 2 |
| berkeley_humanoid | 8 | 0 | 0 | 8 | 0 |
| bitcraze_crazyflie_2 | 12 | 3 | 0 | 9 | 0 |
| booster_t1 | 8 | 0 | 1 | 7 | 0 |
| boston_dynamics_spot | 10 | 8 | 0 | 0 | 2 |
| boston_dynamics_spot_arm | 22 | 10 | 4 | 6 | 2 |
| fourier_n1 | 8 | 2 | 2 | 3 | 1 |
| franka_emika_panda | 21 | 16 | 0 | 5 | 0 |
| franka_fr3 | 14 | 10 | 0 | 4 | 0 |
| google_barkour_vb | 10 | 0 | 0 | 8 | 2 |
| google_robot | 21 | 0 | 0 | 21 | 0 |
| hello_robot_stretch_3 | 29 | 0 | 0 | 29 | 0 |
| kinova_gen3 | 14 | 10 | 0 | 4 | 0 |
| kuka_iiwa_14 | 14 | 8 | 0 | 6 | 0 |
| leap_hand_right | 6 | 2 | 0 | 4 | 0 |
| ms_human_700_locomotion | 10 | 0 | 0 | 10 | 0 |
| pal_talos | 20 | 0 | 2 | 18 | 0 |
| pal_tiago | 29 | 6 | 0 | 23 | 0 |
| pal_tiago_dual | 29 | 0 | 0 | 29 | 0 |
| rainbow_robotics_rby1 | 29 | 1 | 0 | 28 | 0 |
| rethink_robotics_sawyer | 14 | 7 | 0 | 7 | 0 |
| robot_soccer_kit | 8 | 0 | 0 | 8 | 0 |
| robotis_op3 | 8 | 3 | 0 | 4 | 1 |
| shadow_dexee | 6 | 0 | 1 | 5 | 0 |
| shadow_hand_right | 6 | 0 | 0 | 6 | 0 |
| skydio_x2 | 12 | 10 | 0 | 2 | 0 |
| stanford_tidybot | 33 | 18 | 3 | 12 | 0 |
| toddlerbot_2xc | 8 | 0 | 1 | 6 | 1 |
| trossen_vx300s | 21 | 15 | 0 | 6 | 0 |
| ufactory_lite6 | 14 | 9 | 0 | 5 | 0 |
| ufactory_xarm7 | 21 | 11 | 0 | 10 | 0 |
| unitree_a1 | 10 | 5 | 1 | 1 | 3 |
| unitree_g1 | 8 | 3 | 0 | 5 | 0 |
| unitree_g1_hands | 22 | 3 | 0 | 19 | 0 |
| unitree_go1 | 10 | 0 | 0 | 10 | 0 |
| unitree_go2 | 10 | 7 | 0 | 0 | 3 |
| unitree_h1 | 8 | 0 | 1 | 7 | 0 |
| unitree_z1 | 14 | 3 | 0 | 11 | 0 |
| universal_robots_ur10e | 14 | 9 | 0 | 5 | 0 |
| universal_robots_ur5e | 14 | 8 | 0 | 6 | 0 |
| wonik_allegro_right | 6 | 2 | 0 | 4 | 0 |
| toy_arm | 21 | 19 | 0 | 2 | 0 |
| toy_diffdrive | 8 | 6 | 1 | 1 | 0 |
| toy_dual_arm | 33 | 30 | 1 | 2 | 0 |
| toy_hand | 6 | 1 | 1 | 4 | 0 |
| toy_legged_arm | 22 | 12 | 0 | 7 | 3 |
| toy_mobile_manip | 33 | 25 | 2 | 6 | 0 |
| toy_planar | 6 | 5 | 0 | 1 | 0 |
| toy_quad | 10 | 2 | 0 | 6 | 2 |
| toy_quad3 | 10 | 6 | 1 | 0 | 3 |
| toy_quadrotor | 12 | 11 | 0 | 1 | 0 |

## per skill

| skill | cells | certified | certified bodies |
|---|---|---|---|
| body_roll | 22 | 0 |  |
| body_tilt | 22 | 11 | boston_dynamics_spot, boston_dynamics_spot_arm, fourier_n1, robotis_op3, toy_legged_arm, toy_quad, toy_quad3, unitree_a1, unitree_g1, unitree_g1_hands, unitree_go2 |
| body_yaw | 22 | 6 | boston_dynamics_spot, boston_dynamics_spot_arm, toy_legged_arm, toy_quad3, unitree_a1, unitree_go2 |
| carry_payload | 3 | 2 | skydio_x2, toy_quadrotor |
| climb_ramp | 6 | 1 | toy_diffdrive |
| com_shift | 22 | 8 | boston_dynamics_spot, robotis_op3, toy_legged_arm, toy_quad3, unitree_a1, unitree_g1, unitree_g1_hands, unitree_go2 |
| crouch | 22 | 13 | anybotics_anymal_b, anybotics_anymal_c, boston_dynamics_spot, boston_dynamics_spot_arm, fourier_n1, robotis_op3, toy_legged_arm, toy_quad, toy_quad3, unitree_a1, unitree_g1, unitree_g1_hands, unitree_go2 |
| deliver | 2 | 1 | toy_mobile_manip |
| dock | 6 | 1 | toy_diffdrive |
| draw_line | 21 | 0 |  |
| drive_path | 6 | 2 | pal_tiago, toy_diffdrive |
| drive_to | 6 | 2 | pal_tiago, toy_diffdrive |
| fetch | 2 | 1 | toy_mobile_manip |
| finger_press | 6 | 3 | leap_hand_right, toy_hand, wonik_allegro_right |
| finger_reach | 6 | 2 | leap_hand_right, wonik_allegro_right |
| fly_to | 3 | 2 | skydio_x2, toy_quadrotor |
| follow_line | 6 | 2 | pal_tiago, toy_diffdrive |
| glide_dock | 3 | 1 | toy_planar |
| glide_park | 3 | 3 | stanford_tidybot, toy_mobile_manip, toy_planar |
| glide_path | 3 | 3 | stanford_tidybot, toy_mobile_manip, toy_planar |
| glide_push | 3 | 0 |  |
| glide_to | 3 | 3 | stanford_tidybot, toy_mobile_manip, toy_planar |
| glide_turn | 3 | 3 | stanford_tidybot, toy_mobile_manip, toy_planar |
| hold_payload | 13 | 6 | franka_emika_panda, stanford_tidybot, toy_arm, toy_dual_arm, toy_mobile_manip, trossen_vx300s |
| hold_payload_dual | 2 | 1 | toy_dual_arm |
| hold_payload_legged | 4 | 2 | boston_dynamics_spot_arm, toy_legged_arm |
| hover | 3 | 2 | skydio_x2, toy_quadrotor |
| hover_gust | 3 | 2 | skydio_x2, toy_quadrotor |
| land | 3 | 3 | bitcraze_crazyflie_2, skydio_x2, toy_quadrotor |
| lift_foot | 12 | 6 | anybotics_anymal_b, boston_dynamics_spot, boston_dynamics_spot_arm, toy_legged_arm, toy_quad3, unitree_go2 |
| lift_hold | 13 | 6 | franka_emika_panda, stanford_tidybot, toy_arm, toy_dual_arm, toy_mobile_manip, trossen_vx300s |
| lift_hold_dual | 2 | 1 | toy_dual_arm |
| lift_hold_legged | 4 | 2 | boston_dynamics_spot_arm, toy_legged_arm |
| mm_pick_place | 2 | 0 |  |
| mm_press_button | 2 | 1 | toy_mobile_manip |
| mm_reach | 2 | 0 |  |
| orbit | 3 | 0 |  |
| park | 6 | 2 | pal_tiago, toy_diffdrive |
| perch | 3 | 3 | bitcraze_crazyflie_2, skydio_x2, toy_quadrotor |
| pick_place | 13 | 6 | franka_emika_panda, stanford_tidybot, toy_arm, toy_dual_arm, toy_mobile_manip, trossen_vx300s |
| pick_place_dual | 2 | 1 | toy_dual_arm |
| pick_place_legged | 4 | 0 |  |
| press | 21 | 13 | aloha, franka_emika_panda, franka_fr3, kinova_gen3, kuka_iiwa_14, rethink_robotics_sawyer, toy_arm, toy_dual_arm, toy_mobile_manip, trossen_vx300s, ufactory_xarm7, universal_robots_ur10e, universal_robots_ur5e |
| press_button | 21 | 12 | franka_emika_panda, franka_fr3, kinova_gen3, kuka_iiwa_14, stanford_tidybot, toy_arm, toy_dual_arm, toy_mobile_manip, ufactory_lite6, ufactory_xarm7, universal_robots_ur10e, universal_robots_ur5e |
| press_dual | 2 | 2 | aloha, toy_dual_arm |
| press_legged | 4 | 2 | boston_dynamics_spot_arm, toy_legged_arm |
| push_object | 21 | 4 | toy_arm, toy_dual_arm, toy_mobile_manip, ufactory_xarm7 |
| push_object_dual | 2 | 1 | toy_dual_arm |
| push_object_legged | 4 | 0 |  |
| push_wall | 3 | 2 | skydio_x2, toy_quadrotor |
| push_with_base | 6 | 0 |  |
| reach | 26 | 15 | aloha, franka_emika_panda, franka_fr3, kinova_gen3, kuka_iiwa_14, stanford_tidybot, toy_arm, toy_dual_arm, toy_mobile_manip, trossen_vx300s, ufactory_lite6, ufactory_xarm7, unitree_z1, universal_robots_ur10e, universal_robots_ur5e |
| reach_around | 26 | 4 | toy_arm, toy_dual_arm, trossen_vx300s, ufactory_xarm7 |
| reach_dual | 2 | 2 | aloha, toy_dual_arm |
| reach_legged | 4 | 1 | toy_legged_arm |
| reach_while_moving | 2 | 2 | stanford_tidybot, toy_mobile_manip |
| slide_rail | 21 | 14 | aloha, franka_emika_panda, franka_fr3, kinova_gen3, kuka_iiwa_14, rethink_robotics_sawyer, toy_arm, toy_dual_arm, toy_mobile_manip, trossen_vx300s, ufactory_lite6, ufactory_xarm7, universal_robots_ur10e, universal_robots_ur5e |
| slide_rail_dual | 2 | 2 | aloha, toy_dual_arm |
| slide_rail_legged | 4 | 0 |  |
| sort | 13 | 5 | stanford_tidybot, toy_arm, toy_dual_arm, toy_mobile_manip, trossen_vx300s |
| stack | 13 | 6 | franka_emika_panda, stanford_tidybot, toy_arm, toy_dual_arm, toy_mobile_manip, trossen_vx300s |
| stack_dual | 2 | 0 |  |
| stack_legged | 4 | 0 |  |
| stack_tower | 13 | 5 | stanford_tidybot, toy_arm, toy_dual_arm, toy_mobile_manip, trossen_vx300s |
| stand_on_slope | 22 | 3 | boston_dynamics_spot, unitree_a1, unitree_go2 |
| stand_push | 22 | 0 |  |
| stand_tall | 22 | 2 | boston_dynamics_spot, boston_dynamics_spot_arm |
| step_in_place | 12 | 6 | anybotics_anymal_c, boston_dynamics_spot, boston_dynamics_spot_arm, toy_legged_arm, toy_quad3, unitree_go2 |
| strike | 21 | 12 | aloha, franka_emika_panda, franka_fr3, kinova_gen3, rethink_robotics_sawyer, toy_arm, toy_dual_arm, toy_mobile_manip, ufactory_lite6, ufactory_xarm7, universal_robots_ur10e, universal_robots_ur5e |
| tap_sequence | 21 | 14 | franka_emika_panda, franka_fr3, kinova_gen3, kuka_iiwa_14, rethink_robotics_sawyer, stanford_tidybot, toy_arm, toy_dual_arm, toy_mobile_manip, trossen_vx300s, ufactory_lite6, ufactory_xarm7, universal_robots_ur10e, universal_robots_ur5e |
| topple | 21 | 16 | aloha, franka_emika_panda, franka_fr3, kinova_gen3, kuka_iiwa_14, rainbow_robotics_rby1, rethink_robotics_sawyer, stanford_tidybot, toy_arm, toy_dual_arm, toy_mobile_manip, trossen_vx300s, ufactory_lite6, ufactory_xarm7, universal_robots_ur10e, universal_robots_ur5e |
| trace_path | 26 | 15 | aloha, franka_emika_panda, franka_fr3, kinova_gen3, kuka_iiwa_14, rethink_robotics_sawyer, stanford_tidybot, toy_arm, toy_dual_arm, toy_mobile_manip, trossen_vx300s, ufactory_lite6, ufactory_xarm7, unitree_z1, universal_robots_ur10e |
| trace_path_dual | 2 | 2 | aloha, toy_dual_arm |
| trace_path_legged | 4 | 1 | toy_legged_arm |
| track_point | 3 | 1 | toy_quadrotor |
| track_target | 26 | 10 | aloha, franka_emika_panda, franka_fr3, kinova_gen3, pal_tiago, stanford_tidybot, toy_arm, toy_dual_arm, ufactory_lite6, unitree_z1 |
| track_target_dual | 2 | 1 | toy_dual_arm |
| track_target_legged | 4 | 1 | toy_legged_arm |
| turn_in_place | 6 | 1 | pal_tiago |
| turn_lever | 21 | 15 | aloha, franka_emika_panda, franka_fr3, kinova_gen3, kuka_iiwa_14, rethink_robotics_sawyer, stanford_tidybot, toy_arm, toy_dual_arm, toy_mobile_manip, trossen_vx300s, ufactory_lite6, ufactory_xarm7, universal_robots_ur10e, universal_robots_ur5e |
| turn_lever_dual | 2 | 2 | aloha, toy_dual_arm |
| turn_lever_legged | 4 | 1 | boston_dynamics_spot_arm |
| unstack | 13 | 2 | franka_emika_panda, trossen_vx300s |
| vertical_climb | 3 | 3 | bitcraze_crazyflie_2, skydio_x2, toy_quadrotor |
| waypoints | 3 | 2 | skydio_x2, toy_quadrotor |
| wipe | 21 | 4 | franka_emika_panda, toy_arm, toy_dual_arm, toy_mobile_manip |
| wipe_dual | 2 | 1 | toy_dual_arm |
| wipe_legged | 4 | 0 |  |
| yaw_turn | 3 | 2 | skydio_x2, toy_quadrotor |
