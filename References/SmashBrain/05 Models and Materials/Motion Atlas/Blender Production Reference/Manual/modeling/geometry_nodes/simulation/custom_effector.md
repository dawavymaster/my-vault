---
title: "Custom Effector"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/simulation/custom_effector.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/simulation/custom_effector.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/simulation/custom_effector.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Custom Effector
# Custom Effector

Section anchor. ^rst-55e55abb49f3f1c7

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeCustomEffector.webp).
> Figure option: :align: right
> Figure option: :alt: Custom Effector node.
Create a custom effector for use in a simulation. This can be used to modify geometry or the
simulation world as a whole. A closure must be provided which is evaluated by the simulation
at some point during the time step update, depending on the *Stage*.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Type**
Defines the data the effector is applied to and the closure signature used.

**:Geometry:**
Apply the effector to all geometries in the simulation world that match the *Filter* tags.
**:World:**
Apply the effector to the simulation world as a whole.

**Stage**
Stage during the simulation update at which the effector is executed.

**:Default:**
Executed at the end of each time step (same as *Post-Solve*).
**:Pre-Simulation:**
Executed at the beginning of each frame before simulation state is applied.
**:Pre-Solve:**
Executed during the time step before the simulation is updated.
**:Post-Solve:**
Executed during the time step after the simulation is updated.
**:Custom:**
Named effector stage for custom solver builds. This is not used by the XPBD simulation Nodes
but is intended for experimentation.

**Geometry Effector **Geometry****
Closure that is used with *Geometry* type effectors. The closure has a *Geometry* input and
output that can be modified by the effector. It also has a *To World Transform* input which
transforms from *simulation space* to world space.

**World Effector **World****
Closure that is used with *World* type effectors. The closure has a *World* bundle input and
output that can be modified by the effector. It also has a *To World Transform* input which
transforms from *simulation space* to world space.

**Filter **Geometry****
Optional comma-separated list of filter tags to limit the geometries that effector is applied to.
Only geometries with at least one matching tag will be processed by the effector.

## Outputs

Section anchor. ^rst-7bb5cd4d1df8b1e3

**Effector**
Resulting effector bundle. This should be stored in the simulation world.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/simulation/custom_effector.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/simulation/custom_effector.html)
