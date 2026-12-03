# Third-party notices

The Python package source in this component is MIT (see LICENSE). Bundled toy-body model assets are Apache-2.0 (see the full text at src/movement_law/bodies/LICENSE-APACHE-2.0 and NOTICE).

## MuJoCo Menagerie

Robot models are fetched unedited from https://github.com/google-deepmind/mujoco_menagerie at the commit in `models/MENAGERIE_PIN`. Each model keeps its upstream license. A survey of those licenses is in `models/LICENSES.md` (and `models/licenses.json`). Menagerie itself is Apache-2.0. Vendor names are used nominatively only.

## Pending redistribution decisions

These folders are **pending a decision** (ship or exclude) before any public release:

1. **skydio_x2** — Apache-2.0 license text, but the copyright line names Shadow Robot Company Ltd for a Skydio X2 model (possible upstream copy-paste). Confirm the holder.
2. **apptronik_apollo** — LICENSE header is the template `Copyright [2024] [Apptronik]`.
3. **hello_robot_stretch** (BSD-3-Clause-Clear, no patent grant) and **hello_robot_stretch_3** (Apache-2.0). Both need MuJoCo >= 3.3; this repository pins MuJoCo 3.2.x.
4. **kuka_iiwa_14** — see the Drake notice below. Decision pending on whether to ship the model; the Drake notice is kept either way.

## kuka_iiwa_14 — Drake BSD-3-Clause notice (kept)

The Menagerie `kuka_iiwa_14` license text is inherited from Drake (Robot Locomotion Group @ CSAIL), not from KUKA. The upstream LICENSE is reproduced below.

----

All components of Drake are licensed under the BSD 3-Clause License
shown below. Where noted in the source code, some portions may
be subject to other permissive, non-viral licenses.

Copyright 2012-2022 Robot Locomotion Group @ CSAIL
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

Redistributions of source code must retain the above copyright notice,
this list of conditions and the following disclaimer.  Redistributions
in binary form must reproduce the above copyright notice, this list of
conditions and the following disclaimer in the documentation and/or
other materials provided with the distribution.  Neither the name of
the Massachusetts Institute of Technology nor the names of its
contributors may be used to endorse or promote products derived from
this software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
"AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR
A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT
HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT
LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE,
DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY
THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
(INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
