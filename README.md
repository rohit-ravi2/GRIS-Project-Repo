# GRIS Project

**GRIS (Generalized Robotic Intelligence Software)** explores how a robot's body specification can guide the construction of movement for a stated physical goal. This repository brings together the research paper and its reproducibility record, the movement-law package, and a browsable project site with recorded simulation demonstrations.

The paper reports simulation studies in MuJoCo, with one comparison also in Drake. It contains no hardware experiments. The wider project pages include additional development demonstrations; those are not all results of the paper, and a recorded video is not a replayable experiment.

## Start here

- For a short executable demo on toy robot models, follow [USER_GUIDE.md](USER_GUIDE.md#run-the-movement-law-quickstart).
- For the paper's source, evidence map, and replay limits, see [manuscript/REPRODUCTION.md](manuscript/REPRODUCTION.md).
- Browse the live [GRIS project site](https://rohit-ravi2.github.io/GRIS-Project-Repo/), its [movement library](https://rohit-ravi2.github.io/GRIS-Project-Repo/library/), and [progression](https://rohit-ravi2.github.io/GRIS-Project-Repo/progression/). The site source is in `docs/`; serve it locally with `python3 -m http.server 8000 --directory docs`.
- For setup details, demos, tests, and paper builds, see [USER_GUIDE.md](USER_GUIDE.md).

## Repository map

| Path | Contents |
|---|---|
| `code/` | Research implementation and scripts used by the paper. |
| `referenced/` | Recorded outputs, source snapshots, and provenance supporting the paper. |
| `manuscript/` | Current IEEE one-column article, supplement, LaTeX sources, and reproduction guide. |
| `paper/ieee-package/` | Locally prepared IEEE package snapshot. |
| `paper/engrxiv-package/` | Locally prepared engrXiv preprint files. They have not been submitted; the preprint license remains an author decision. |
| `movement-law/` | Standalone `movement_law` Python package, `mlaw` CLI, examples, tests, and package documentation. Its own license and third-party notices remain in this directory. |
| `docs/` | Static project site, movement library, progression page, and paper links. |
| `USER_GUIDE.md` | Installation, quickstart, research reproduction, tests, and troubleshooting. |
| `SOURCE_PROVENANCE.md` | Source revisions and assembly scope. |

## Quick demo

The standalone package's quickstart uses bundled toy models and runs on CPU:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e "./movement-law[test]"
bash movement-law/examples/framework/quickstart.sh /tmp/gris-quickstart
```

It exercises body and skill listing, simulation runs, certificate generation and validation, and body-spec creation. All outputs are simulator-specific. See [USER_GUIDE.md](USER_GUIDE.md) before interpreting a certificate or a demonstration.

## Research status and scope

The article is titled *Constructing Robot Movement from the Body Specification*. The current PDF and source are in `manuscript/`; the supplement describes extended engineering demonstrations and provenance. The package's recorded-result map distinguishes analyses that can be rerun from outcomes that are available only as records. Exact replay of every reported simulation is not claimed.

The code and paper components have separate licensing status. The `movement-law/` component licenses package source code under MIT and bundled toy-body model assets under Apache-2.0; both full license texts and third-party notices are included in that subtree. No repository-wide license has been selected for the research code or paper. Do not infer that the package license applies to the rest of this repository.

## Citation and contact

Use the title and author printed in the manuscript when citing it. This repository contains the current manuscript and supporting package; its contents do not by themselves indicate publication status. The specific IEEE journal, preprint license, and research-code license remain author decisions. The public consolidated repository is https://github.com/rohit-ravi2/GRIS-Project-Repo.
