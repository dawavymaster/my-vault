---
title: "Solver"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/soft_body/settings/solver.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/soft_body/settings/solver.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/soft_body/settings/solver.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `physics-softbody-settings-solver`. ^rst-5313506e5c23c04a

# Solver

Section anchor. ^rst-26942a6922dd8c33

**UI reference**
:Panel:     **Physics → Soft Body → Solver**
The settings in the *Soft Body Solver* panel determine the accuracy of the simulation.

Reference anchor: `bpy.types.SoftBodySettings.step_min`. ^rst-d3e903c823b5fb94

**Step Size Min**
Minimum simulation steps per frame. Increase this value, if the soft body misses fast-moving collision objects.

Reference anchor: `bpy.types.SoftBodySettings.step_max`. ^rst-a2612a0fb5c3f2a1

**Max**
Maximum simulation steps per frame.
Normally the number of simulation steps is set dynamically
(with the *Error Limit*) but you have probably a good reason to change it.

Reference anchor: `bpy.types.SoftBodySettings.use_auto_step`. ^rst-3e65f088e7314f8b

**Auto-Step**
Use velocities for automatic step sizes.
Helps the Solver figure out how much work it needs to do based on how fast things are moving.

Reference anchor: `bpy.types.SoftBodySettings.error_threshold`. ^rst-706c77fd3ab058aa

**Error Limit**
Rules the overall quality of the solution delivered.
The most critical setting that defines how precise the solver should check for collisions.
Start with a value that is half the average edge length.
If there are visible errors, jitter, or over-exaggerated responses, decrease the value.
The solver keeps track of how "bad" it is doing and the *Error Limit* causes the solver to
do some "adaptive step sizing".

## Diagnostics

Section anchor. ^rst-81bf371d13398e3f

Reference anchor: `bpy.types.SoftBodySettings.use_diagnose`. ^rst-12defde4e3c3d3b3

**Print Performance to Console**
Prints on the console how the solver is doing.

Reference anchor: `bpy.types.SoftBodySettings.use_estimate_matrix`. ^rst-bb4a6a4351ae91ac

**Estimate Transforms**
Estimate matrix, split to `COM`, `ROT`, `SCALE`.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/soft_body/settings/solver.rst#L55).

## Helpers

Section anchor. ^rst-41703a2c335db596

These settings control how the soft body will react (deform)
once it either gets close to or actually intersects (cuts into) another collision object on the same layer.

Reference anchor: `bpy.types.SoftBodySettings.choke`. ^rst-19eb07359b607d4f

**Choke**
Calms down (reduces the exit velocity of) a vertex or edge once it penetrates a collision mesh.

Reference anchor: `bpy.types.SoftBodySettings.fuzzy`. ^rst-b9aedbdd156940dc

**Fuzzy**
Fuzziness while on collision, high values make collision handling faster but less stable.
Simulation is faster, but less accurate.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/soft_body/settings/solver.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/soft_body/settings/solver.html)
