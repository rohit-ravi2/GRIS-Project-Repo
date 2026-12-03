# Constructing Robot Movement from the Body Specification

Rohit Ravi, Center for Data Science, Courant Institute of Mathematical Sciences, New York University.

This repository holds the paper, the code behind it, and the files the paper cites. Everything is a **MuJoCo simulation** study of the Unitree G1 and H1 humanoid models (selected jump trajectories were replayed in Drake). No hardware experiments were run.

## Repository layout

| Path | Contents |
|---|---|
| `manuscript/` | IEEE one-column LaTeX source (`main.tex`, `sec/`, `refs.bib`, `fig/`), the built `main.pdf`, derivations and equation-source notes in the article and supplement, and this reproduction guide |
| `referenced/` | The G1 body specification, analysis and search scripts, and recorded result files used to support the manuscript. Historical internal-grade ledgers and superseded review records are excluded. |
| `code/` | The implementation: Python package `movement_law` (`src/`), body specifications (`spec/`), model fetch script (`models/`), tests, tools, examples |

## What you need to install

- Linux x86-64 (the results were produced on Linux), Python 3.10 or newer (3.12 used), `git`, and network access to github.com
- LaTeX (TeX Live with `latexmk`, `IEEEtran`) only if you want to rebuild the PDF
- Python packages, pinned in `code/requirements-research-lock.txt` (minimal research environment) and `code/requirements-v1.txt` (full pip freeze of the environment used):
  - `mujoco==3.2.7` (other versions are untested; the package accepts `>=3.2.7,<3.3`)
  - `numpy`, `scipy`, `PyYAML`
  - `cma==4.5.0` (used by all the search scripts)
  - `matplotlib`, `imageio`, `imageio-ffmpeg` (plots and rendering only)
  - `pytest` (tests)
- Optional: `drake` (`pydrake`), only for the second-simulator replication scripts; `torch`, only for the learned-baseline scripts in `code/src/baselines/`

## Setup

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r code/requirements-research-lock.txt   # pinned versions
pip install -e code              # installs the movement_law package; cma is now a declared dependency
# optional: pip install -e "code[drake]"   or   pip install -e "code[baselines]"

bash code/models/fetch_menagerie.sh --minimal   # G1 and H1 only (~80 MB); omit --minimal for every Menagerie robot
```

## Robot models (G1 and H1)

The repository does not contain robot meshes. The body specifications point at [MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie) (Google DeepMind, each robot folder carries its own upstream license, summarised in `code/models/LICENSES.md`). `code/models/fetch_menagerie.sh`:

1. clones Menagerie into `code/models/menagerie`,
2. checks out the exact commit in `code/models/MENAGERIE_PIN` (`370c43965323c0944b433b202aac5058b5f907a9`),
3. creates the link `code/models/mujoco_menagerie -> menagerie` (the spec registry and the research scripts use that name),
4. adds the older Menagerie folders some bodies need under `code/models/menagerie_pinned/`.

`--minimal` fetches only `unitree_g1` and `unitree_h1` (with their LICENSE files) by sparse checkout at the same commit, about 80 MB; this supplies the upstream G1 and H1 scenes; derived scenes and supplemental models may need additional inputs. Without `--minimal` the script fetches every robot, which the cross-body demonstrations in `code/` use. Model files are never edited. The full fetched folder is about 2.5 GB with git history (2.0 GB of files; G1 is 38 MB and H1 17 MB) and is git-ignored. After the script, these exist:

- `code/models/menagerie/unitree_g1/scene_mjx.xml` (G1, used by `referenced/spec/g1.yaml`; 29 actuated joints in the file, 36 coordinates)
- `code/models/menagerie/unitree_h1/scene.xml` (H1)

`movement_law.paths.MODELS` defaults to `code/models`. To keep the models elsewhere set `MOVEMENT_LAW_MODELS=/path/to/models` (it must contain `mujoco_menagerie`), or `MOVEMENT_LAW_MENAGERIE=/path/to/mujoco_menagerie`.

Check it worked:

```bash
python - <<'PY'
import mujoco
from movement_law.spec.registry import resolve_path
for p in ["<menagerie>/unitree_g1/scene_mjx.xml", "<menagerie>/unitree_h1/scene.xml"]:
    print(resolve_path(p), mujoco.MjModel.from_xml_path(resolve_path(p)).nq)
PY
pytest -q code/tests/test_unified_layout.py
python code/tests/g1_identity_regression.py --tree code --case plant_G1     # builds the G1 plant, prints digests
```

## Reproducing the work

Run the documented commands from the root of this consolidated `GRIS-Project-Repo` checkout with the Python environment active. The former public `gris-paper` repository is a prior revision and does not contain this consolidated rev14 candidate. Use the included source archive for a paper-only build. To inspect the original result values, use the recorded files below. Search drivers are included for inspection and new runs where their inputs are available. Exact replay requires the original solution and configuration in addition to the driver.

| Result | Driver or analysis | Recorded evidence |
|---|---|---|
| Work and energy screens, sampled frontier | `code/src/robot_bound.py`, `code/src/analytic_verdict.py` | `referenced/results/phase9/{achieved_bound,analytic_verdict}.json`, `referenced/results/pose_bank_certified_v2.pkl`. Use the supplied pose bank to inspect the recorded sample. The original bank is supplied for inspection. The builder now derives repeatable subject seeds with SHA-256; rebuilding with that updated seed rule is not claimed to recreate the earlier bank. |
| Jump demand and work diversity | `code/src/branch_i.py`, `code/src/analysis9.py` | `referenced/results/phase9/{pr_demand_faithful,pr_duration_faithful,analysis9}.json`. To rerun the descriptive analysis from the repository root, create `code/results` if needed and run `mkdir -p code/results/phase9`, then `cp referenced/results/phase9/*_faithful.json code/results/phase9/` and `python code/src/analysis9.py`. This regenerates `code/results/phase9/analysis9.json`. The rerun reproduces the reported G1 values at their printed precision. |
| Jump reference, budgets and capacity placement | `code/src/{jump13,ns04_sens,branch_i}.py` | `referenced/results/phase13/jump_budget_record.md`, `referenced/results/phase9/{asym_budget_faithful,asym_budget_v2_faithful}.json` and `referenced/results/phase10/ns04_sensitivity.json`. Recorded comparisons. The ladder record does not retain all reference parameters needed for exact replay. |
| Drake replay | `code/src/{xsim_export,xsim_drake,xsim_drake_score}.py` | `referenced/results/phase10/xsim/{drake_results.json,drake_sweep_log.txt,armature.json}`. Recorded only. The original exported solutions and exact Drake dependency version are unavailable in this checkout. Drake uses its own settled state and individual holding torques in place of the MuJoCo left–right averages. |
| Throw under torque interventions | `code/src/engine/construct.py` | `referenced/results/construct_full/throw_*.json`. Recorded comparisons. |
| Corrected-envelope wind-up throw | `code/src/engine/emergence.py` | `referenced/results/mechanism_corrected_throw.json`. Recorded summary. The input `referenced/results/atlas/throw_gated_v1.json` matches the audit manifest’s SHA-256. Exact replay remains unverified because the public source snapshots differ from the manifest. |
| Landing and balance | `code/src/engine/`, `code/src/balance_law/` | `referenced/results/phase14/*.json`. Recorded comparisons. |
| Backflip and push recovery | `code/src/engine/{backflip,robust_push}.py` | Backflip feasibility record at `referenced/results/unified/cycle3/backflip/backflip_feasibility.json`. The companion sprint and box-jump perturbation validation records are in `referenced/results/robustness_push/validation_*.json`. The full backflip replay is unavailable in this checkout. |

From the repository root, run `(cd referenced/results && sha256sum -c REPLAY_INPUTS.sha256)` to verify the included snapshots. The minimal Python lock covers the main MuJoCo tooling and does not recreate the Drake environment. The H1 demand driver also needs the supplied `referenced/results/phase9/h1_start_soleflat.npy` copied into `code/results/phase9/`. The derived palm scenes are tracked at `code/spec/g1_hands_palm/scene_hands_palm.xml` and `code/spec/h1_palm/scene_palm.xml`. Apollo and Booster T1 need the full Menagerie checkout; the held-out Apollo scene is a separate derived input described by `code/src/heldout_onboard.py`. Optional dataset adapters read local paths configured through `GRIS_BEHAVIOR_DEFINITIONS`, `GRIS_LIBERO_DEFINITIONS` and `GRIS_ROBOCASA_DEFINITIONS`.

The package also provides the `mlaw` command (`mlaw list-skills`); see `code/docs/framework/README_PACKAGE.md`.

## Rebuilding the paper

```bash
cd manuscript
latexmk -pdf main.tex
```

The document class is `IEEEtran` in one-column journal mode.

## Repository limits

- The G1 and H1 robot models come from Menagerie (the fetch step above). Unitree's manufacturer URDFs, named in the `urdf:` fields of the specs as the sources of torque and speed limits, are not included. The historical file revisions are unverified.
- Some JSON records under `code/tests/` had home-directory paths of the machine they were produced on; these are shortened to `~/...`. Scratch outputs of test scripts go to `$SCRATCH` (default `/tmp`).
- Some scripts under `code/src/` were written for the research tree and write to or read from `results/...` folders relative to `code/`; those folders are created by running the scripts. The recorded outputs used by the paper are in `referenced/results/` as listed above.

No code license has been chosen. Third-party model licenses are documented in `code/models/LICENSES.md`.

The historical H1 summary records a slope of +0.90 per m/s and interval [0.61, 1.35]. The original interval calculation is undocumented and the article reports the endpoint means and slope descriptively.

The archived H1 deep-crouch comparison also reports intervals [0.59, 0.81] and [0.31, 0.62] m/s for the unconstrained and rotation-limited tasks. The article reports the recorded contrasts descriptively. The G1 re-optimisation and Drake summaries concern the recorded comparisons.

The archived human-clip comparison reports a pooled interval of [−0.14, +0.15] m/s for the +0.006 m/s rotation-limited difference. The article reports the point estimate descriptively. The six-variant interval construction is not available in the public record.

The Phase 11 throw-seeding record reports 95% bootstrap intervals of [−4.7, +4.2] m/s at 2,400 evaluations and [−1.3, +5.6] m/s at 9,600 evaluations. The resampling unit is not specified there. The article describes the medians and per-budget validity counts.
