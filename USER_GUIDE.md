# GRIS user guide

This guide separates the runnable movement-law demo from the paper's research reproduction. The former uses small bundled models. The paper's headline results use particular simulation models, search drivers, recorded inputs, and conditions described in the manuscript. A quickstart run does not reproduce the paper.

## 1. Run the movement-law quickstart

Requirements: Python 3.10 or newer, a C compiler where required by Python wheels, and a CPU. From the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e "./movement-law[test]"
bash movement-law/examples/framework/quickstart.sh /tmp/gris-quickstart
```

The quickstart lists bodies and skills, evaluates toy-arm, toy-quadruped, quadrotor, and differential-drive examples, then writes and validates a simulator-specific certificate. Output files go under `/tmp/gris-quickstart`.

Useful commands after installation:

```bash
mlaw list-bodies
mlaw list-skills --body toy_arm
mlaw run toy_arm pick_place
mlaw catalog --markdown
```

To try a different bundled task, use `mlaw list-skills --body BODY` to find skills available for that body, then `mlaw run BODY SKILL`. The complete package instructions are in `movement-law/docs/framework/QUICKSTART.md`.

### Bring in a robot model

The movement-law package includes toy bodies. Third-party models are fetched separately and keep their own licenses. Read `movement-law/NOTICE`, `movement-law/THIRD_PARTY.md`, and `movement-law/models/LICENSES.md` before redistribution. To fetch the package's pinned Menagerie models:

```bash
bash movement-law/models/fetch_menagerie.sh
```

For the research implementation's G1/H1 models, use its separate fetch script:

```bash
bash code/models/fetch_menagerie.sh --minimal
```

These scripts access upstream repositories. They do not install hardware drivers and do not make a simulation a hardware result.

## 2. Reproduce and inspect the paper

The article is in `manuscript/`; its result-to-code map and known replay limits are in `manuscript/REPRODUCTION.md`.

Build the article from its source directory:

```bash
cd manuscript
latexmk -pdf main.tex
```

Build the separate supplement with:

```bash
latexmk -pdf supplement.tex
```

The source archive and prepared distribution packages are snapshots. The manuscript uses IEEEtran journal one-column format. The current plan is an engrXiv preprint followed by an IEEE journal submission; the specific IEEE journal has not been selected. Before submission, check that journal's length, reference, anonymity, and AI-assistance disclosure requirements. The preprint license is also still an author decision.

For the recorded G1 work-share analysis, the reproduction map gives the required input files and command. From the repository root, its documented analysis setup is:

```bash
mkdir -p code/results/phase9
cp referenced/results/phase9/*_faithful.json code/results/phase9/
python code/src/analysis9.py
```

This reruns a descriptive analysis from recorded rows. It is not a fresh experiment and does not replay every trajectory. Verify packaged replay inputs with:

```bash
cd referenced/results
sha256sum -c REPLAY_INPUTS.sha256
```

Other commands, model requirements, and per-result limitations are listed in `manuscript/REPRODUCTION.md`. Some outcomes, including the Drake comparison and corrected-envelope throw, are explicitly recorded-only or lack the exact inputs needed for numerical replay. Do not describe those as exact reproductions.

## 3. Run tests

Run the standalone movement-law package tests in the currently active environment:

```bash
PYTHONPATH=movement-law/src:code/src pytest -q \
  movement-law/tests/test_mlaw_package.py \
  movement-law/tests/test_mlaw_catalog.py \
  movement-law/tests/test_mlaw_spec_v11.py \
  movement-law/tests/test_mlaw_two_counts.py \
  movement-law/tests/test_mlaw_examples.py
```

This focused package test set does not require fetched robot models. To run the broader model-dependent suite, install the pinned research dependencies and fetch the model assets named by each test and the reproduction guide, then run `PYTHONPATH=movement-law/src:code/src pytest -q movement-law/tests`. Without those external assets, model-loading tests fail because the referenced model files are absent; do not interpret that as a failed physical experiment. The paper research tree also has focused regression checks:

```bash
PYTHONPATH=code/src pytest -q code/tests/test_unified_layout.py
```

Some research scripts require the pinned MuJoCo version, Menagerie models, derived scenes, or optional packages such as Drake. The research requirements lock and reproduction guide describe their scope. A passing software test checks the tested code path; it does not verify all claims in the paper or establish hardware performance.

## 4. Browse the project demonstrations

The `docs/` directory is a static site intended for GitHub Pages. Preview it locally:

```bash
python3 -m http.server 8000 --directory docs
```

Then open `http://localhost:8000/`. The project page links to the movement library, progression notes, article, and supplement. The videos are renders of recorded simulation trajectories. They are illustrative and are not substitutes for source data or a replay command.

## 5. Interpreting terms and results

- **Simulation only:** the paper and demonstrations report simulated behavior; this repository does not report hardware experiments.
- **Candidate movement:** a constructed trajectory or controller that is evaluated against its specified goal in the stated model and simulation conditions.
- **Development pass:** a result under the named development checks. It does not mean independently certified or hardware validated.
- **Certificate:** a structured result for the model, task, timestep, seeds, and perturbations included in the certificate. It is not a general guarantee about other robots or hardware.
- **Recorded-only result:** the outcome is supplied as a record, but exact numerical replay is not established. The paper's reproduction guide marks these cases.
- **Toy quickstart:** an executable package demonstration, separate from the paper's reported humanoid studies.

## Troubleshooting

- If `mlaw` is not found, activate the virtual environment and repeat `python -m pip install -e "./movement-law[test]"` from the repository root.
- If a task is not listed for a body, use `mlaw list-skills --body BODY`; skills are not available on every model.
- If a body model cannot be loaded, check the appropriate Menagerie fetch step and the model-specific MuJoCo version noted in its license/build record.
- If rendering fails on a headless machine, try the task without rendering. The quickstart and paper checks do not require a hardware connection.
- If a paper result cannot be replayed from the checkout, consult the result-specific limits in `manuscript/REPRODUCTION.md`; do not substitute a new run and call it the recorded outcome.
