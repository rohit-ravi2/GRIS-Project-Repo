# Generalized Robotic Intelligence Software (GRIS)


The Python package and CLI in this tree are still named `movement-law` and `mlaw` (`import movement_law`). Those identifiers will be renamed after the current campaign; this document uses the product name GRIS.
A simulation toolkit for constructing robot controllers from an MJCF model, a short YAML specification, and a physical effect ("the object ends here, at rest", "the base holds stance under a push"). Implemented skills derive model properties, build controllers, and evaluate them in MuJoCo. A run can write a machine-checkable record for its stated model and test grid; documented limitations define the supported coverage.

This directory preserves the standalone movement-law package as one component of the GRIS project repository. The package retains its `movement_law` import, `mlaw` command, component license, and third-party notices. Its catalog and validation status are defined in the docs below; do not treat a development pass as hardware validation or as a general guarantee.

## Component status and scope

- **Licensing:** package source code is MIT; bundled toy-body model assets are Apache-2.0. Full license texts are included. Separately fetched third-party robot models retain their upstream licenses (see `NOTICE` and `THIRD_PARTY.md`).
- **Two counts, always together** (skill-counting rules are not settled; neither number is a "skill count"):
  - (a) catalog cells `(effect, contact mode, form)`
  - (b) distinct behaviours `(effect, contact mode)` with form variants (`*_legged`, `*_dual`, `mm_*`) collapsed — this is the proposed counting rule toward the 150 target
- Run `mlaw catalog` or see [docs/framework/SKILL_CATALOG.md](docs/framework/SKILL_CATALOG.md) for the current numbers.
- **MATRIX-1** (`tools/matrix1`, `results/matrix1`) is a pre-registered body×skill **pilot / dress rehearsal** only. It is **not** the certification of record. A cell that passed under that run is a **MATRIX-1 pilot pass**, not certified.
- **MATRIX-2** is the first official certification round (prereg draft only; not yet run). It is written to fix the MATRIX-1 caveats (reserved held-out flag, grader NOT-COVERED reporting, required `repeat_equal`, non-vacuous goals plus a full null screen as a gate, stronger perturbations that defeat open-loop replay, no bar changes after drafting, fresh held-out seeds).
- A `certificate.json` produced by `mlaw certify` is a statement about this simulator, this model file and this grid. It is not a hardware claim.

## Install (CPU, Python >= 3.10)

```bash
python -m venv .venv && . .venv/bin/activate
pip install -e ".[test]"
mlaw list-bodies
bash examples/framework/quickstart.sh /tmp/mlaw_qs
```

Bundled toy bodies ship with the package (arms, hands, quadrupeds, a quadrotor, wheeled bases, a mobile manipulator). Third-party [MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie) models are fetched, unedited, at the pinned commit:

```bash
models/fetch_menagerie.sh
```

Then `spec/bodies/<id>/body.yaml` is enough for `mlaw list-bodies` / `mlaw run`. The pin and license survey are in `models/MENAGERIE_PIN` and `models/LICENSES.md`. This repo pins MuJoCo 3.2.x; a few upstream models require MuJoCo >= 3.3 (see the pending-decision list below).

## CLI

```bash
mlaw catalog                  # both counts; also --markdown
mlaw run toy_arm pick_place
mlaw certify toy_arm pick_place --out cert/ --seeds 0,1 --perturbations nominal,offset
mlaw validate-cert cert/certificate.json
mlaw vacuity toy_arm pick_place
```

`mlaw render` (offscreen mp4/gif) may not be in this snapshot yet.

Docs: [docs/framework/README_PACKAGE.md](docs/framework/README_PACKAGE.md) · [QUICKSTART](docs/framework/QUICKSTART.md) · [BRING_YOUR_OWN_ROBOT](docs/framework/BRING_YOUR_OWN_ROBOT.md) · [ADD_A_SKILL](docs/framework/ADD_A_SKILL.md) · [CERTIFICATE](docs/framework/CERTIFICATE.md) · [LIMITATIONS](docs/framework/LIMITATIONS.md).

## Third-party models — pending redistribution decisions

These Menagerie folders are listed **pending a decision** (ship or exclude) before any public release. They are not bundled here; `fetch_menagerie.sh` would still pull them with upstream. Vendor names are used nominatively.

| folder | issue |
|---|---|
| `skydio_x2` | LICENSE copyright line names Shadow Robot Company Ltd (possible upstream copy-paste). Confirm the holder. |
| `apptronik_apollo` | LICENSE header is the template `Copyright [2024] [Apptronik]`. |
| `hello_robot_stretch` / `hello_robot_stretch_3` | Stretch 2 is BSD-3-Clause-Clear (no patent grant). Both need MuJoCo >= 3.3; this repo pins 3.2.x. |
| `kuka_iiwa_14` | BSD-3-Clause text is inherited from Drake (Robot Locomotion Group @ CSAIL), not from KUKA. **The Drake notice is kept** in `THIRD_PARTY.md`. |

## Hygiene

`python tools/scrub_gate.py` must pass on this tree (no home paths, no internal bot/tool names, no secret-like patterns).
