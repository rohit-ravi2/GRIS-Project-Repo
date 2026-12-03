# What a certificate says

`mlaw certify BODY SKILL --out DIR` writes `DIR/certificate.json` (schema `movement-law.certificate/1`), `DIR/REPORT.md`, and the
raw TG-1 probe records under `DIR/probe/`.

**Decision rule** (also written into every certificate): *certified* iff every rollout in `dts x seeds x perturbations` reaches the
skill's goal without a simulation error. Default grid: dts 1 ms and 0.5 ms, seeds 0, 1, 2, every perturbation the skill defines.

| field | content |
|---|---|
| `subject` | `skill` (the library's own controller), `trajectory` (another system's open-loop commands, sha256 recorded), or `policy` |
| `body` | name, model sha256, spec sha256, draft flag, base/support, the derived actuator table with each rated limit and its tag |
| `skill` | card (effect, contact mode, requires, version, status) + the exact parameters |
| `runs[]` | per rollout: dt, seed, perturbation, ok, metrics, reasons, sim/wall time, TG-1 verdict |
| `summary` | counts by dt and by perturbation, first failures |
| `tg1` | probe mode, the frozen bars, verdict counts, worst peak applied/rated, failing bars, harness errors, actuators not covered |
| `environment` | movement_law version + git revision, MuJoCo, Python, platform |
| `limitations` | what the certificate does not cover |

`mlaw validate-cert` re-checks structure and that the `certified` flag follows from the runs (a hand-edited flag fails).

## TG-1 (requested torque)

The probe wraps `mujoco.mj_step` read-only and records, every step, the torque each actuator was asked for before any clamp and
what was applied, against the rated limit. The judge's bars: an episode at the limit longer than 50 ms (F1), more than 5% of the
rollout at the limit (F2), or a command above 1.5x rated for more than 5 ms (F3) is FAIL; peak applied >= 0.90x rated is
PASS-THIN; else PASS-CLEAN. The probe and judge are byte-identical copies of the research harness's files (a test checks this).
Bodies whose actuators are all thrust/site transmissions get `NOT-COVERED`, never a pass.

By default TG-1 is **reported, not gating**: this is a deliberate project decision (Nov 2026) after the probe showed that the
legacy humanoid controllers command large startup overshoots; the finding is kept as a documented note rather than silently
hidden or retroactively changing earlier certificates. Pass `--tg1-gate` to make it gate.

## Certifying another system's output

```python
certify_trajectory(body, skill, ctrl, ctrl_dt, out_dir, names=[...])   # T x k commands, zero-order hold
certify_policy(body, skill, policy, out_dir, control_dt=0.02)          # policy(obs dict) -> ctrl (nu,)
mlaw certify toy_arm reach --out c --trajectory ctrl.npz               # npz with ctrl, ctrl_dt, names
mlaw certify toy_diffdrive drive_to --out c --policy mypkg.mod:policy
```
The scene, initial state, perturbations and goal are the skill's; only the commands come from outside.
