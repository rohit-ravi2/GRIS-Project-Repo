# Source provenance and assembly scope

This consolidated repository was assembled on 2026-12-03 from the active GRIS paper checkout and the standalone movement-law checkout. The source directories were left in place. The repository is public at https://github.com/rohit-ravi2/GRIS-Project-Repo; GitHub Pages publishes `docs/` at https://rohit-ravi2.github.io/GRIS-Project-Repo/.

| Candidate path | Source | Source revision |
|---|---|---|
| `code/`, `referenced/`, `manuscript/`, `docs/`, top-level project files | GRIS paper and project-site checkout | `3f20f990eb76ccfec849aee500c8bf1a8bafdebf` |
| `movement-law/` | Standalone movement-law checkout | `97920625dce573fc5bb5397ac05f71782e8d2642` |
| `paper/ieee-package/` | rebuilt IEEE rev14 package | local snapshot; see its metadata and hashes |
| `paper/engrxiv-package/` | prepared engrXiv rev14 files | local snapshot; not submitted |

The paper source and PDFs are included in `manuscript/`. Package snapshots are retained as separate working materials and are not evidence that a submission or deposit occurred.

## Files intentionally excluded

The source projects contain generated environments and caches, nested model checkouts, browser profiles, render scratch, stale paper revisions, and review-session artifacts. They are not part of this candidate. The assembly used the tracked files from the two selected source commits rather than copying entire work directories. It also omitted hostile-review inputs, internal grade ledgers, stale equation-audit notes, RSS and sitemap artifacts, and superseded manuscript and deposit folders.

No files were copied from unrelated projects. Credentials, browser-profile databases, environment variables, local virtual environments, caches, and machine-specific files were excluded. This is a scoped consolidation, not an indiscriminate copy of the workstation.

## Licensing boundaries

The standalone `movement-law/` subtree preserves its existing `LICENSE`, `NOTICE`, and `THIRD_PARTY.md`. Those notices do not license the paper, `code/`, `referenced/`, or the repository as a whole. No repository-wide license is selected here. Upstream robot-model licensing remains documented in the model directories and must be retained if models are later fetched or redistributed.
