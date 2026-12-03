# MATRIX-1: body x skill certification on held-out task instances (PREREGISTRATION)

Status: **DRAFT until the commit that says "freeze MATRIX-1" in its subject.** That commit is the pin: the held-out run uses exactly
that tree (`git status` clean for `src/`, `spec/`, `tools/matrix1/`), and any later change is a dated addendum committed before the
data it affects. Draft started 2026-11-24 11:35 EST; frozen 2026-11-25.

## 1. Question
Given only a robot's model file and its small body spec, on how many (body, skill) cells does the library construct a movement
that is certified by the library's own decision rule, on task instances nobody has looked at?

## 2. Population (fixed by `tools/matrix1/cells.py` at the pin; listed in `results/matrix1/cells_frozen.json`)
Every (body, skill) pair where the skill runs on the `movement_law` backend and the body meets the skill's capability
requirements. Bodies: the bundled toy bodies plus every reviewed spec under `spec/bodies/`. Excluded, declared now: the five
legacy v0 research specs (G1, G1H, H1, T1, Apollo: they serve the v1 research harness and have known name mismatches,
LIMITATIONS BODY-02; the same robots enter through `spec/bodies/`), and the nine legacy `g1_*` skills (engine.v1 backend; their
numbers are the v1.0 release's, not re-certified here). At the pin: 803 cells, 89 skills, 54 bodies with at least one capable cell (44 third-party, 10 toy) out of 56 loaded
(apptronik_apollo and robotiq_2f85 have no capable cell).
Toy bodies are the project's own models; they are reported separately and the headline is the REAL (third-party) bodies.

## 3. Procedure per cell (`tools/matrix1/cell.py --heldout`)
- Grid: dt {1 ms, 0.5 ms} x held-out instances {1000, 1001, 1002} x every perturbation the skill defines. Each seed is also the
  task instance drawn from the skill's generator ranges (every one of the 89 skills declares ranges at the pin; `has_ranges` is
  recorded per cell).
- Fresh process per cell, fresh plant per rollout, MuJoCo 3.2.7, one thread.
- Vacuity control: the two declared null controllers (`ctrl0`, `hold`, vacuity version 1) on the nominal rollout of instance 1000
  at both dt. Non-vacuous iff every null fails at every dt.
- Determinism control: the first rollout repeated twice in-process; verdict and metrics must be bitwise equal.
- TG-1 requested-torque probe on every rollout: reported, never gating (project decision recorded in CERTIFICATE.md; D3).

## 4. Grading (`tools/matrix1/grade.py`, frozen at the pin; labels quoted from its docstring)
ERROR / NONDET / CERTIFIED (every rollout passes AND every null fails) / VACUOUS / PARTIAL (pass rate >= 0.70, or all rollouts
at one dt) / REFUSED (every rollout failed at construction) / FAIL.
The grader also computes the tier of section 5 and, for readers who want TG-1 to gate, the count of real-body cells that are
CERTIFIED with a TG-1 verdict other than FAIL.
Reported: counts and Wilson 95% intervals for all, real bodies, toy bodies, each support mode; skills certified on >= 1 body,
on >= 1 real body, on >= 2 real bodies; distinct (effect, contact mode) behaviours certified; bodies with >= 1 certified cell;
TG-1 verdict census among certified cells. Every failing cell is listed with its first failure reason. Nothing is dropped.

Wording that the result licenses: "N of M (body, skill) cells certified on held-out instances in MuJoCo simulation". It does NOT
license "skills" as a count (counting rules S1-S3 unsettled), any hardware claim, or "robust" beyond the declared perturbations.

## 5. Outcome tiers (loose on purpose; real-body cells)
- **Strong:** >= 50% of real-body cells certified AND certified cells on >= 4 support modes/form factors AND >= 25 real bodies with a certified cell.
- **Counts:** >= 30% of real-body cells certified AND >= 3 form factors.
- **Needs work:** 10-30% (or >= 30% on fewer than 3 form factors). The matrix is then published as a failure map; the claim is the certifier, not coverage.
- **Fails:** < 10% of real-body cells, or the toy bodies fall below 65% (the library regressed on its own models).
"Form factor" = the body's support mode (fixed_base, legged, wheeled, aerial, mounted), counted when it has a certified real-body cell.
The toy bar was 80% in the first draft. It was lowered to 65% on 2026-11-24 after the dev pass showed toy bodies at 83% BEFORE
the null screen (134/161 at seed 0, two of them known vacuous): 80% sat on the observed value and would have made the tier a coin
flip on a clause meant to catch a broken library. The real-body bars were not changed.
Partial and parameter-dependent results are reported, not discarded (PARTIAL label; per-dt and per-perturbation counts in every certificate).

## 6. Expectations (written 2026-11-24 after the 14-cell dev pilot: 7/14 certified on dev seeds 0-2, 6/11 real-body cells; before the full dev pass finished)
- E1 real-body certified rate: median 0.40, 80% interval [0.25, 0.55].
- E2 toy-body certified rate: median 0.85, 80% interval [0.70, 0.95].
- E3 fixed-base arms certify at a higher rate than legged bodies: 85%. Bipeds < 20% certified: 70%.
- E4 at least one cell is VACUOUS on held-out instances: 60% (quadruped stand_push is known vacuous on dev).
- E5 held-out certified rate is lower than the dev-seed pass rate of the same pin by 0-10 points: 70%; lower by more than 10: 15%.
- E6 zero NONDET cells: 90%.
- E7 among certified real-body cells, TG-1 FAIL on >= 10%: 55% (mobile bases and legged holds command above rating at start-up).
- E8 tier: Strong 15%, Counts 50%, Needs work 30%, Fails 5%.

## 7. Kill criteria
- K1 harness: a cell process killed by a signal (memory cap) -> the lane stops (exit 6); diagnose; record; resume only the
  UNRUN cells under a dated ops addendum. No cell is ever re-run: its first record stands.
- K2 determinism: any NONDET cell is reported; more than 5 -> stop and diagnose before grading.
- K3 memory: peak RSS above 80% of the 4G cap on any cell -> stop, amend the cap.
- K4 wall: 3600 s per cell (a timeout is an ERROR label for that cell, not a retry; the slowest dev cell took 638 s for one
  instance, so three instances plus nulls need about 2400 s); 48 h per lane (dev pass: 9 h for one instance; projection 25-30 h).
- K5 tree: the pin check (`git status --porcelain src spec tools/matrix1` empty, HEAD == pin) fails -> do not start.

## 8. Ops
rohit-pc, 2 lanes, each lane one cell at a time inside its own `run_capped.sh 4G` scope (pilot peak 1.37 GB per cell),
launch only with MemAvailable >= 12 GiB. Outputs `results/matrix1/heldout/`: one certificate folder per cell, `records_lane*.jsonl`,
`grade.json`, `MATRIX.md`, `matrix.csv`. Nothing is pushed or published.

## 9. What was seen before freezing
Dev-seed runs only (seeds < 1000): the pilot above and the full dev pass `results/matrix1/dev0` (seed 0), plus any dev fix loop,
each summarised in section 10 before the freeze commit. No held-out instance (>= 1000) of any skill has been drawn or run by this
line or, to the author's knowledge from the repo history, by any earlier one (the generator refuses them without `allow_heldout`).

## 10. Dev record before freeze (everything seen; all on development instances, seeds < 1000)
- **Pilot** (`results/matrix1/pilot`, 14 cells, seeds 0-2): 7/14 certified. Section 6 was written after it and has not been edited since.
- **Full dev pass** (`results/matrix1/dev0`, tree 5784e29f, seed 0, both dt, no null screen, no repeat; 9 h on 2 lanes):
  383/803 pass; third-party 249/642 (38.8%), toy 134/161 (83.2%).
- **Fix loop.** Two failure clusters were diagnosed on seed 0 and fixed generically (commit c669d449; no per-body or per-cell
  parameter was added): wheels counted as support and true wheel radius / actuator gear; floor-relative placement of scene
  objects; exact fingertip extent for contact heights; opt-in velocity feed-forward for the tap skill; construction failures
  raised as refusals instead of crashes. One task parameter changed: tap_sequence strike forces were raised (75-290 N band) for
  every body. Skill goals, tolerances and generator ranges were otherwise not changed. Known failures left unfixed on purpose
  (sliding-contact force dropouts in wipe/draw_line, omni bases, GoTo overshoot, reach_around) are listed in the session's
  triage reports and will appear as FAIL/REFUSED.
- **Recheck** (`results/matrix1/dev1`, tree c669d449, the 218 cells the fixes could touch: every cell of the six wheeled-base
  bodies and ms_human, plus seven contact skills on every body): 18 fail->pass, 42 pass->pass, 158 unchanged non-pass, 0 pass->non-pass.
  The other 585 cells were NOT re-run on the fixed tree; their dev record is from 5784e29f.
- **Dev baseline for E5** (`results/matrix1/dev_pin` = dev0 with the 218 rechecked cells replaced by dev1): 401/803 pass;
  third-party 267/642 (41.6%; fixed_base 145/268, legged 96/208, wheeled 7/124, aerial 15/24, mounted 4/18; 33 bodies, 5 forms);
  toy 134/161 (83.2%). Torque probe among third-party passes: 224 clean, 31 thin, 12 fail.
  Honest note: E3 (bipeds < 20%) and E7 (probe FAIL >= 10% of certified) already look unlikely on this record. They are left as
  written; they were stated before the full dev pass.
- **Changes to this document after the first draft:** population counts corrected (54 bodies with a cell, not 56); toy tier bar
  80% -> 65% (section 5); K4 limits raised after the measured dev wall time; tier and strict-probe count moved into the grader;
  section 11 added. The real-body tier bars and section 6 are unchanged.
- **Regression gates at the pin:** G1 identity 7/7 identical against base-18a277b7 (`logs/identity_cc1.out`); `src/engine` untouched
  (frozen generator hashes unchanged); core suite `logs/suite_cc1`: four files non-zero, none in code changed by this line
  (test_ab_combo, test_geometry, test_rearrange, test_unified_layout).
- **Cells:** `results/matrix1/cells_frozen.json` enumerated at the pin tree, identical to the dev list (803 cells; sha256 7103fbed...).
- Max per-cell peak RSS on dev: 2.37 GB (cap 4G; K3 threshold 3.2 GB). Slowest dev cell 638 s.

## 11. Stage 2: secondary measurements (declared now; run only after stage 1 is graded; they never change a stage-1 label or the tier)
- **S-A timestep ladder.** Every stage-1 CERTIFIED cell is re-run on instance 1000 at dt {2 ms, 0.25 ms}, every perturbation, no
  null screen (`drive.py --dts 2e-3,2.5e-4 --seeds 1000 --heldout --no-nulls --no-repeat`, output `results/matrix1/heldout_dt`).
  Reported: the fraction of certified cells whose rollouts all pass at each rung, for third-party and toy bodies.
  Expectations: at 0.25 ms at least 90% of certified third-party cells pass (probability 70%); at 2 ms at least 70% pass (55%).
  (Four dev cells were tried at these rungs on seed 0 to check the option runs; all passed.)
- **S-B instance depth.** Every stage-1 CERTIFIED third-party cell is re-run on held-out instances 1003-1007, both dt, every
  perturbation, no null screen (output `results/matrix1/heldout_depth`). Reported: the fraction of cells with every rollout
  passing, and the pooled rollout pass rate with a body-clustered bootstrap interval.
  Expectations: at least 80% of cells stay perfect (60%); pooled rollout pass rate at least 95% (75%).
- Instances 1003-1007 are not drawn before stage 1 is graded. K1-K5 apply to stage 2 unchanged.
- The paper's uncertainty statement uses a body-clustered bootstrap (10000 draws, fixed seed, `tools/matrix1/paper.py`) next to the
  Wilson intervals, because cells that share a body are not independent.
