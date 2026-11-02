---
title: "Apply"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/posing/editing/apply.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/posing/editing/apply.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/posing/editing/apply.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.pose.armature_apply`. ^rst-6d04c7dfca3e6743

# Apply

Section anchor. ^rst-ffbc5b2d8bfa3feb

**UI reference**
:Mode:      Pose Mode
:Menu:      **Pose → Apply**
:Shortcut:  **Ctrl-A**
The Apply menu contains operators for converting the current pose,
constraint results, or custom property values into a new default state.

**Note**
Applying a pose from a pose Library can still work correctly
even when the bone's [rotation mode](../../../../advanced/appendices/rotations.md)
mode has changed since the pose was created.

Blender determines the stored rotation representation from the pose data's
RNA paths and converts the rotation internally before applying it to the
current bone rotation mode.

However, poses stored using Euler rotations may lose the original rotation
order information. In these cases Blender falls back to `XYZ` order,
which can result in slightly different rotations when applying the pose.

## Pose as Rest Pose

Section anchor. ^rst-7efe242d095253e8

Defines the current pose as the new armature rest pose by applying the current
bone transforms to the armature in *Edit Mode*.

After applying the pose, the armature's undeformed state changes to match the
current pose. Meshes and other geometry deformed by the armature are also reset
to their undeformed state relative to the new rest pose.

This operation permanently changes the armature structure and can require
re-binding or adjusting existing skinning, constraints, drivers, animations,
and exported assets.

## Pose Selected as Rest Pose

Section anchor. ^rst-230db422820f719c

Similar to *Pose as Rest Pose*, but only applies the selected bones.

Unselected bones retain their original rest pose transforms.

Reference anchor: `bpy.ops.pose.visual_transform_apply`. ^rst-9822e880aaf48314

## Visual Transform to Pose

Section anchor. ^rst-8377f5302609a155

Applies the evaluated visual transforms of bones after constraints are evaluated.

This converts the final constrained position, rotation, and scale into regular
pose transforms, allowing constraints to be removed while preserving the
current visual result.

This is useful for baking constrained poses, preparing rigs for export,
or simplifying complex constraint setups.

Reference anchor: `bpy.ops.object.assign_property_defaults`. ^rst-10a7739455af188e

## Assign Custom Property Values as Default

Section anchor. ^rst-46e1f1ed5447375a

Stores the current values of custom properties as their default values.

These defaults are used as part of the armature's rest state for
[NLA](../../../../editors/nla/index.md) track blending and animation evaluation.

This is useful when rigs rely on custom properties to control rig behavior,
IK/FK switching, corrective shapes, or driver-based systems.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/posing/editing/apply.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/posing/editing/apply.html)
