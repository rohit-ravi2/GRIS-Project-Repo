# MATRIX-1 addendum 3 (2026-11-25): grader reporting erratum, tier disclosure, and stage 4 (full null screen, step-level determinism)

Written after the stage-1 held-out grading and after the first round of external-style review of the manuscript, and
committed before any stage-4 rollout on held-out instances. The frozen preregistration, the frozen grader, `grade.json`,
`MATRIX.md` and `matrix.csv` are not edited. Cell labels, the headline rate and the tier are unchanged by anything here.

## 1. Erratum: the frozen grader reports NOT-COVERED probe cells as CLEAN

`tools/matrix1/grade.py`, function `tg`, returns NOT-COVERED only when a record has `tg1_not_covered` set and an empty
verdict dictionary. The cell script writes the verdict dictionary as `{"NOT-COVERED": n}` for cells whose actuators the
torque probe cannot grade (thrust and site actuators), so the dictionary is never empty and the function falls through
to CLEAN. Consequence, in the frozen `grade.json` column `tg1`:

| | frozen grader says | recomputed from the same records |
|---|---|---|
| all 803 cells | CLEAN 443 | CLEAN 388, NOT-COVERED 55 |
| certified third-party (206) | CLEAN 142, THIN 49, FAIL 15 | CLEAN 125, THIN 49, FAIL 15, NOT-COVERED 17 |
| certified toy (117) | CLEAN 111, FAIL 6 | CLEAN 99, FAIL 6, NOT-COVERED 12 |

The probe never gates a label (preregistration D3), so no label, rate or tier changes. What changes is the secondary
"probe as a gate" count: 191 certified third-party cells have no probe FAIL, but 17 of those were never graded by the
probe; 174 were graded and did not fail. The paper's probe table and stricter-reading count are recomputed from the
records with the rule "NOT-COVERED when every probe record of the cell is NOT-COVERED", and both 191 and 174 are reported.
The frozen files keep the wrong column; this addendum is the correction of record.

## 2. Disclosure: the tier under the first-draft toy bar

The preregistration (section on tiers) records that the toy clause of the "Fails" tier was lowered from 80% to 65%
before the freeze, after the development pass had shown toy bodies at 83%. The held-out toy rate is 117 of 161 = 72.7%.
Under the frozen rule the tier is "Counts". Under the first-draft 80% bar the same data would be graded "Fails" through
the toy clause, whatever the third-party rate. The change was made before any held-out rollout and is recorded in the
frozen document, but it was made with development results in view and it decides the tier. The paper will state both
readings wherever the tier is stated.

## 3. Clarifications of what the frozen procedure checks (no change)

- Null screen: both nulls run on the nominal rollout of the first instance (1000) at both timesteps, and nowhere else.
- Determinism: the first-perturbation rollout of the first instance at the coarse timestep is run twice more, and the
  verdict and the recorded metrics dictionary must be equal as serialized. Controls and states are not compared.
  All 803 stage-1 records carry `repeat_equal = true`. The grader rejects `repeat_equal = false`; it does not require the field.
- Lane limits actually used in stage 1: cell timeout 3600 s, lane wall 172800 s (the driver defaults are lower).

## 4. Stage 4: full null screen and step-level determinism (post hoc)

Motivation: a null controller could fail on instance 1000 nominal and pass on another instance or under a perturbation,
and a repeat could differ step by step while giving equal metrics. Neither is excluded by the frozen procedure.

- Cells: the 350 cells that passed the whole rollout grid in stage 1 (323 CERTIFIED and 27 VACUOUS),
  `cells_stage4_nulldepth.json`.
- Tool: `tools/matrix1_post/nulldepth.py` through `tools/matrix1_post/drive_any.py`, pinned to the commit that carries this addendum.
  The frozen source, specifications and procedure files are unchanged since the stage-1 pin.
- (a) Each null (ctrl0, hold) on instances 1000, 1001, 1002 x every declared perturbation, at 1 ms only. The 0.5 ms
  step is left out because stage 1 found no cell whose verdict needs it and it triples the cost.
- (b) The skill's own controller twice on the nominal rollout of instance 1000 at 1 ms; SHA-256 over the control vector,
  joint positions and joint velocities at every control call must match.
- Reported: number of certified cells where some null passes some rollout ("certified under the full null screen" is
  the complement), split by form and skill; number of cells whose two step-level digests differ.
- Expectations: (i) at most 5% of the 206 certified third-party cells have a null pass anywhere (fails as an
  expectation above 15%); (ii) all 27 vacuous cells show a null pass again at the frozen slot; (iii) zero cells with
  differing digests.
- Status: secondary, post hoc. The headline count stays the frozen 206. If (i) fails, the paper leads its vacuity
  section with the full-screen count.
- Pilot: three cells on development instances 0, 1, 2 before the lane.
