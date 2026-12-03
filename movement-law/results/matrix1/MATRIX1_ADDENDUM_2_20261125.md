# MATRIX-1 addendum 2 (2026-11-25 06:55 EST): stage 3, open-loop replay control

Written after stage 1 was graded (206 of 642 third-party cells certified) and while stage 2 was running. No replay rollout of any
kind had been run when this was committed; the tool (`tools/matrix1_post/replay.py`) had only been syntax-checked.

**Question.** Does the test grid distinguish a feedback controller from a memorised control signal? If an open-loop replay of the
controller's own nominal commands also passes the perturbed rollouts, the perturbations are too weak to show that feedback is doing work.

**Population.** The 206 stage-1 CERTIFIED third-party cells (`results/matrix1/cells_stage2_depth.json`).

**Procedure per cell** (`replay.py --heldout --seeds 1000`, one fresh process per cell, lane driver `tools/matrix1_post/drive_any.py`,
one 4G-capped lane, output `results/matrix1/heldout_replay`): record the control vector at every physics step of the skill's own
controller on instance 1000, nominal, 1 ms. Replay it by zero-order hold on simulation time, with no feedback, on the same instance:
(i) nominal at 1 ms, (ii) nominal at 0.5 ms, (iii) every declared perturbation at 1 ms. Goals and monitors are the skill's, unchanged.

**Reported** (no label or tier changes): the number of cells where the replay passes (i); passes (ii); passes every perturbed
rollout in (iii); passes everything. Cells where the source rollout or (i) fails are reported separately and excluded from the
denominators of (ii) and (iii), because a replay that does not reproduce its own source says nothing about the grid.
Position- and velocity-actuated bodies keep their low-level servo inside the simulator's actuator model during replay; the replay
removes the task-level feedback only. This is stated wherever the result appears.

**Expectations.** (i) passes on at least 95% of cells (probability 75%). Among those: (ii) passes on at least 70% (55%); the
replay passes every perturbed rollout on at most 60% of cells (60%). A result where the replay passes everything on more than
80% of cells would mean the declared perturbations do not test feedback, and will be reported as such.

**Before the run:** a pilot of the tool on development seed 0 for a few cells (checking only that it runs and its memory), then the lane.
K1-K5 of the frozen protocol apply.
