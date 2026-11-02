---
title: "Limit Rotation Constraint"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/constraints/transform/limit_rotation.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/limit_rotation.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/limit_rotation.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Object Constraints; Limit Rotation Constraint
Reference anchor: `bpy.types.LimitRotationConstraint`. ^rst-2efea2eaa8a65441

# Limit Rotation Constraint

Section anchor. ^rst-1c5e070e06e64a7e

The *Limit Rotation* constraint limits the Euler rotation angle for each axis
to a certain range.

Angles outside a range are clamped to whichever boundary is closer on a circle.
For example, if an axis is limited to the range 0°-90° and the original rotation
is 340°, the constraint changes this to 0°, not 90°.

This constraint doesn't work for bones that are affected by [Inverse Kinematics](../../armatures/posing/bone_constraints/inverse_kinematics/introduction.md).
Please use the *Limit* settings in the bone's [IK panel](../../armatures/posing/bone_constraints/inverse_kinematics/introduction.md#^rst-1cb464b8b7eda230)
instead.

## Options

Section anchor. ^rst-6aca557fe83e5ca7

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_transform_limit-rotation_panel.png).
Limit Rotation constraint.

**Limit X, Y, Z**
The number fields determine the angle range for each axis.
The checkboxes determine whether each range applies.

**Tip**
Even if all limits are disabled, the constraint still removes shearing
as a side effect.

**Order**
The [Euler](../../../glossary/index.md#^rst-494d7d2b51944dab) order to use when applying the limits.
Defaults to the order of the owner, or XYZ if the owner uses a non-Euler
rotation.

**Affect Transform**
When the owner is manually rotated, restrict not just its
[visual](../introduction.md#^rst-9fa75e07651b9a89) rotation but also its
*Rotation* in the [Properties Editor](../../../editors/properties_editor.md)'s *Transform* panel.

**Legacy Behavior**
For backwards compatibility: make the constraint behave in the semi-broken
way it did prior to Blender 4.2. This old behavior does not properly account
for the looping nature of rotations, and therefore causes
unpredictable/erratic rotation snapping. However, this behavior can still be
useful in some specific circumstances when `Owner` is set to *Local Space*, and
some older rig setups utilize that. However, that behavior is better and more
robustly accomplished with drivers directly on the object/bone's rotation
properties, so new rigs should favor that approach over using this option.

**[Owner](../interface/common.md#^rst-304cd489af2ea94f)**
The space for determining and limiting the rotation of the owner.

**[bpy.types.constraint.influence](../interface/common.md#^rst-e330c41721f9e171)**
How strongly the constraint affects the owner.

## Example

Section anchor. ^rst-fae60fbe5689d941

[External video (not downloaded or viewed)](https://video.blender.org/w/3ce2539e-3bb9-4caf-9911-1217a1e8907c)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/limit_rotation.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/constraints/transform/limit_rotation.html)
