# Quickstart (CPU, about 10 minutes)

    git clone <this repo> && cd <repo>          # (pre-release: local checkout only)
    python -m venv .venv && . .venv/bin/activate
    pip install .                                 # or: pip install -e .  /  PYTHONPATH=src for a no-install checkout
    bash examples/framework/quickstart.sh out/    # every step below, about 20 s on one core

Nothing opens a window and nothing needs a GPU: `mlaw` sets `MUJOCO_GL=disable` and single-threaded BLAS before MuJoCo is
imported (your own settings win). `mlaw --mem-max 4 ...` caps the process's address space.

## 1. What is there

    mlaw list-bodies                  # bundled toy bodies + any spec on $MOVEMENT_LAW_SPEC_PATH
    mlaw list-skills --body toy_arm   # which skills this body can run, and what is missing for the others
    mlaw matrix                       # body x skill instantiation matrix

## 2. Run one episode

    mlaw run toy_arm pick_place
    mlaw run toy_quad stand_push --perturbation push
    mlaw run toy_quadrotor hover --dt 5e-4 --seed 3
    mlaw run toy_arm reach --param tol=0.005 --json      # full result incl. the controller's plan info

Exit code 0 = goal reached, 2 = goal missed (the reasons are printed).

## 3. Certify

    mlaw certify toy_arm pick_place --out cert/pick_place            # dts 1e-3,5e-4 x seeds 0,1,2 x every perturbation the skill defines
    mlaw certify toy_arm pick_place --out c2 --seeds 0 --perturbations nominal,mass
    mlaw validate-cert cert/pick_place/certificate.json
    cat cert/pick_place/REPORT.md

`--max-runs` (default 64) refuses accidentally huge grids. `--tg1-gate` makes the torque gate part of the decision (by default it
is reported, see [CERTIFICATE](CERTIFICATE.md)).

## 4. Your own robot

    mlaw add-body path/to/robot.xml --out my_bodies/my_robot/body.yaml
    MOVEMENT_LAW_SPEC_PATH=my_bodies mlaw check-body my_robot
    MOVEMENT_LAW_SPEC_PATH=my_bodies mlaw list-skills --body my_robot

See [BRING_YOUR_OWN_ROBOT](BRING_YOUR_OWN_ROBOT.md).

## 5. From Python

```python
from movement_law.runner import run_episode
from movement_law.certify import certify_skill, certify_trajectory, certify_policy

r = run_episode("toy_arm", "stack", dt=1e-3, seed=0, perturbation="offset")
print(r["ok"], r["metrics"], r["reasons"])
cert = certify_skill("toy_quadrotor", "fly_to", "cert/fly_to", seeds=(0, 1))
```
