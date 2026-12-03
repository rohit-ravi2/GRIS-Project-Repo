# IEEE submission metadata

Prepared locally as revision rev14. The article is 24 pages; its separate supplement is 4 pages. Both are letter size. The article uses `\documentclass[journal,onecolumn]{IEEEtran}`.

| File | SHA-256 |
|---|---|
| `Constructing_Robot_Movement_from_the_Body_Specification_IEEE_rev14.pdf` | `482d23880a6070d4b13b30f3442cc050e2de77c2b07c112ffc6acc1b9a01cb36` |
| `latex-source.zip` | `45f7c0bc846d595e1c36835505729848dbce4020e70c8ad9371cd02651a91b11` |
| `Constructing_Robot_Movement_from_the_Body_Specification_supplement_rev14.pdf` | `214f1040ddbbeb3a47bc181ceb85336e79df7f008f6fbd5f95a5231dbab4f87b` |

The source archive builds the article and supplement at 24 and 4 pages, respectively. Their extracted text matches the distributed PDFs. The archive includes the current reproduction map, reference verification log, and reference candidates.

**Title** Constructing Robot Movement from the Body Specification

**Author** Rohit Ravi

**Affiliation** Center for Data Science, Courant Institute of Mathematical Sciences, New York University, New York, New York 10011, USA

**Keywords** Humanoid robots, robot motion, body specification, kinetic chains, actuator envelope, trajectory construction, simulation

**Abstract** (239 words)

We ask how much of a movement is determined by the body that makes it, treating the body's physical capacities both as the input from which movement is constructed and as a variable changed in simulation. A body is described by a simulator model file and a short specification of actuator ratings, kinematic chains and support, with sources recorded. From it we derive an actuator envelope, bounds on joint work and takeoff energy, a static-equilibrium screen and contact-induced joint loads, each with its assumptions. These quantities constrain and seed a search with task objectives and a designed parameterisation (open-loop torque knots, horizon, support contract, start pose). The diversity of positive work shares across joint groups is higher at the largest than the smallest tested takeoff-speed demands on two humanoid models under the original actuator envelope and, on one, levels off near an equal-duration peak-power reference. Under the corrected envelope, a throw constructed for hand speed does most of the counted positive actuator work at the legs, and halving the torque ratings of the legs and trunk, or of the throwing arm, changes the division of work (three seeds per condition). A deep-crouch reference computed from the specification changes the jump strategy found by seeded search under the original actuator envelope. The comparison was repeated on a second robot, and selected push-offs were replayed in Drake. All results are from MuJoCo simulation or Drake replay. No hardware experiments were performed.

**Repository** https://github.com/rohit-ravi2/GRIS-Project-Repo

The consolidated repository is a local candidate and has not been pushed. The specific IEEE journal has not been selected. Check its page limits, reference rules, anonymity requirements, and AI-assistance policy before submission.


**Local source revisions**

- GRIS paper and project-site source: `3f20f990eb76ccfec849aee500c8bf1a8bafdebf`
- Standalone movement-law source: `97920625dce573fc5bb5397ac05f71782e8d2642`
