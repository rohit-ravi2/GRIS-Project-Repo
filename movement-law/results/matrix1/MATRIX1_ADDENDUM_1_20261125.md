# MATRIX-1 addendum 1 (2026-11-25, written at 00:10 EST, about two minutes after the held-out launch at 00:09; no held-out record existed yet)

The frozen preregistration (`MATRIX1_PREREG.md`, commit 3f5ee1f1) is not edited. This addendum records one erratum and one declaration.

1. **Erratum, pilot count.** Sections 6 and 10 say the 14-cell development pilot gave "7/14 certified, 6/11 real-body cells".
   The pilot records (`results/matrix1/pilot/records_lane0.jsonl`) show **6/14 certified, 5/11 third-party cells** (certified:
   anymal_c step_in_place, iiwa press_button, skydio_x2 hover_gust, vx300s sort, g1 crouch, toy_arm turn_lever). The count was
   mis-tallied when the expectations were written. The expectations of section 6 stand as written; nothing in the procedure,
   grader, tiers or stop rules depends on this number.

2. **Post-hoc analysis declared.** A decomposition of the decision rule (how many cells would pass with one instance at one
   timestep, then adding instances, perturbations, the second timestep, the nulls, the torque probe) will be computed from the
   per-rollout records of the stage-1 run by `tools/matrix1_post/ablate.py`. It was conceived after the freeze, changes no label
   and no tier, and will be marked "not preregistered" wherever it appears.

3. **Tools outside the pin.** `tools/matrix1_post/` and later edits to `tools/matrix1/paper.py` (tables and figures only) are not
   part of the frozen procedure. Stage 2 will be launched with `--pin` on a later commit only if
   `git diff 3f5ee1f1 -- src spec tools/matrix1/cell.py tools/matrix1/drive.py tools/matrix1/cells.py tools/matrix1/grade.py` is empty.
