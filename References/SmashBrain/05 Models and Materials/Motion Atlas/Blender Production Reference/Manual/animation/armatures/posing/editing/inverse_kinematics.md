---
title: "Add IK to Bone"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/posing/editing/inverse_kinematics.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/posing/editing/inverse_kinematics.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/posing/editing/inverse_kinematics.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.pose.ik_add`. ^rst-66a07a8ee9c5e69a

# Add IK to Bone

Section anchor. ^rst-763455f633057750

**UI reference**
:Mode:      Pose Mode
:Menu:      **Pose → Inverse Kinematics → Add IK to Bone**
:Shortcut:  **Shift-I**
Adds an [Inverse Kinematics Constraint](../../../constraints/tracking/ik_solver.md) to the active bone.
The operator shows a menu for selecting the target of the constraint:

**Without Target**
Creates the constraint without a *Target*. Only available when no other bone
or object is selected.
**Target New Empty Object**
Creates an [Empty](../../../../modeling/empties.md) at the bone's tail and uses it
as the constraint target. Only available when no other bone or object is
selected.
**Target Selected Bone**
Sets the target to the selected bone (that's not active).
**Target Selected Object**
Sets the target to the selected object (that's not active). Either select
the object before selecting the Armature and entering Pose Mode,
or select it in the [Outliner](../../../../editors/outliner/introduction.md) when
already in Pose Mode.

Reference anchor: `bpy.ops.pose.ik_clear`. ^rst-9e10ec5e34a5db8a

# Remove IK

Section anchor. ^rst-49ea2bbad9bcfcc5

**UI reference**
:Mode:      Pose Mode
:Menu:      **Pose → Inverse Kinematics → Remove IK**
:Shortcut:  **Ctrl-Alt-I**
Removes the [Inverse Kinematics Constraint](../../../constraints/tracking/ik_solver.md) from the selected bones.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/posing/editing/inverse_kinematics.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/posing/editing/inverse_kinematics.html)
