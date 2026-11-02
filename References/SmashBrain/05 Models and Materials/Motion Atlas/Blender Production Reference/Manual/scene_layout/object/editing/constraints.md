---
title: "Constraints"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/editing/constraints.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/constraints.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/constraints.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Constraints

Section anchor. ^rst-a51f552efe0806ed

Operators for working with an object's [Constraints](../../../animation/constraints/index.md).

Reference anchor: `bpy.ops.object.constraint_add_with_targets`. ^rst-492710fafe7e3a19

## Add Constraint (with Targets)

Section anchor. ^rst-b9bdcbb29b29b15c

**UI reference**
:Mode:      Object Mode and Pose Mode
:Menu:      **Object → Constraint → Add Constraint (with Targets)**
Adds a constraint to the active object.
The type of constraint must be chosen from a pop-up menu,
though it can be changed later from the *Add Constraint (with Targets)*
[bpy.ops.screen.redo_last](../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel.
If there is an other object selected besides the active one,
that object will be the constraint target (if the chosen constraint accepts targets).

When using a bone from another armature as the target for a constraint, the tool
will look inside the non-active armature and use its active bone,
provided that armature is in Pose Mode.

Reference anchor: `bpy.ops.object.constraints_copy`. ^rst-fc16de1ade167d7e

## Copy Constraints to Selected Objects

Section anchor. ^rst-8993047f3061d6d8

**UI reference**
:Mode:      Object Mode and Pose Mode
:Menu:      **Object → Constraint → Copy Constraints to Selected Objects**
Copies the active object Constraints to the rest of the selected objects.

Reference anchor: `bpy.ops.object.constraints_clear`. ^rst-98ccb58324d3d19b

## Clear Object Constraints

Section anchor. ^rst-cec62eed02bb8486

**UI reference**
:Mode:      Object Mode and Pose Mode
:Panel:     **Object → Constraint → Clear Object Constraints**
Removes all Constraints of the selected object(s).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/constraints.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/editing/constraints.html)
