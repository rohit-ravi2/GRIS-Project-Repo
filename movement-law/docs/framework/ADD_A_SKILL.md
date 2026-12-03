# Add a skill

A skill is **one physical effect x one contact mode x a stated use**, defined so that it instantiates on every body with the
required capabilities. Parameter variants of one skill (another target, another object size) are the same skill. Working
example: [`examples/framework/my_skill.py`](../../examples/framework/my_skill.py) (`trace_square`).

## The contract

```python
Skill(name, effect, contact_mode, requires: frozenset, build, description, use, defaults, perturbations, version, status)
build(body, params, dt, seed, perturbation) -> Episode(model_fn, init_fn, controller, goal, horizon, objects, events, effector, info)
```

* `model_fn()` returns a FRESH compiled model at `dt` (scene objects via `movement_law.scene.Scene`).
* `init_fn(m, d)` sets the initial state (keyframe, init noise, mass perturbation).
* `controller(m, d)` writes `d.ctrl` each physics step. Wrap it in `Lazy(factory)` so gains are derived from the compiled model
  and the initial state (`construct.JointServo`, `construct.Stance`, `construct.AerialController`, `construct.DiffDrive`, IK in
  `construct.ik`, min-jerk plans in `construct.traj`).
* `goal` is a `movement_law.goals.Goal`: `monitor(m, d)` every step, `evaluate(m, d, trace) -> (ok, metrics, reasons)` at the
  end. Compose with `AllOf`; add `NoForbiddenContact()` unless the effect needs other contacts.
* `perturbations` names the grid entries the certifier will run (`nominal`, `offset`, `init_noise`, `mass`, `push`); their sizes
  are skill constants in `defaults`.

## Rules

1. Nothing body-specific: no body or joint names, no gains fitted to a body. Everything comes from the spec and the model
   (`tests/test_mlaw_package.py::test_body_general_modules_name_no_body` scans the library for body names).
2. The goal must not be vacuous: a do-nothing controller must fail it (see `tests/test_mlaw_skills.py::test_goal_is_not_vacuous`).
3. Declared constants are part of the version. Once a skill has been certified anywhere, changing a constant or the goal means a
   new `version`, never a silent edit.
4. Register with `movement_law.skills.register(skill)`; it then shows up in `mlaw list-skills`, `matrix` and `certify`.
5. Add a test that runs one nominal episode on a capable toy body.
