# engrXiv preprint metadata

Revision rev14. This package has not been submitted.

**Title** Constructing Robot Movement from the Body Specification

**Author** Rohit Ravi

**Affiliation** Center for Data Science, Courant Institute of Mathematical Sciences, New York University, New York, New York 10011, USA

**Keywords** Humanoid robots, robot motion, body specification, kinetic chains, actuator envelope, trajectory construction, simulation

**Abstract** (239 words)

We ask how much of a movement is determined by the body that makes it, treating the body's physical capacities both as the input from which movement is constructed and as a variable changed in simulation. A body is described by a simulator model file and a short specification of actuator ratings, kinematic chains and support, with sources recorded. From it we derive an actuator envelope, bounds on joint work and takeoff energy, a static-equilibrium screen and contact-induced joint loads, each with its assumptions. These quantities constrain and seed a search with task objectives and a designed parameterisation (open-loop torque knots, horizon, support contract, start pose). The diversity of positive work shares across joint groups is higher at the largest than the smallest tested takeoff-speed demands on two humanoid models under the original actuator envelope and, on one, levels off near an equal-duration peak-power reference. Under the corrected envelope, a throw constructed for hand speed does most of the counted positive actuator work at the legs, and halving the torque ratings of the legs and trunk, or of the throwing arm, changes the division of work (three seeds per condition). A deep-crouch reference computed from the specification changes the jump strategy found by seeded search under the original actuator envelope. The comparison was repeated on a second robot, and selected push-offs were replayed in Drake. All results are from MuJoCo simulation or Drake replay. No hardware experiments were performed.

**Preprint PDF** `Constructing_Robot_Movement_from_the_Body_Specification_preprint_rev14.pdf`

**Supplement** `Constructing_Robot_Movement_from_the_Body_Specification_supplement_rev14.pdf`

**Source archive** `latex-source.zip` (for local provenance/rebuild; do not assume it is required by the server's current submission form)

**Repository** https://github.com/rohit-ravi2/GRIS-Project-Repo — public consolidated source and reproduction repository.

**License** Not selected by the author. Confirm the current engrXiv license choices and terms before submitting. This unresolved choice means the package is not ready to publish.


## File checksums

| File | SHA-256 |
|---|---|
| `Constructing_Robot_Movement_from_the_Body_Specification_preprint_rev14.pdf` | `bc14b2f1d456a5eabfd4cba5d32ad43c7ee5a96d990ead2390680ab288ebe34a` |
| `Constructing_Robot_Movement_from_the_Body_Specification_supplement_rev14.pdf` | `52bbd81c695889df307b078b29e75a29684d2283097bc9fdcba99ccbb7a784e3` |
| `latex-source.zip` | `973b6bfe87612111f02bfb47e1fe4fea4476f2fba25880681a2c1b1f5c12b6e3` |


**Local source revisions**

- GRIS paper and project-site source: `3f20f990eb76ccfec849aee500c8bf1a8bafdebf`
- Standalone movement-law source: `97920625dce573fc5bb5397ac05f71782e8d2642`
