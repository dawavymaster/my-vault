---
title: "Spline IK Constraint"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/constraints/tracking/spline_ik.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/tracking/spline_ik.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/tracking/spline_ik.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Object Constraints; Spline IK Constraint
Reference anchor: `bpy.types.SplineIKConstraint`. ^rst-dbfe1e6d4118f6fd

# Spline IK Constraint

Section anchor. ^rst-2d9a623f828cdde2

The *Spline IK* constraint fits a chain of bones to the shape of a
[Curve](../../../modeling/curves/introduction.md).
It's particularly well suited for rigging flexible body parts such as tails, tentacles,
and spines, as well as inorganic objects such as ropes.

**Note**
The IK constraints are special in that they modify multiple bones.
For this reason, they ignore their position in the stack and always run after
all other constraints on the affected bones. To apply constraints after IK,
it is necessary to first copy the final transformation to a new bone chain,
e.g. using [Copy Transforms](../transform/copy_transforms.md).

## Options

Section anchor. ^rst-f32aef9289545e41

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_tracking_spline-ik_panel.png).
Spline IK constraint.

**[Target](../interface/common.md#^rst-656bd2cb12df401d)**
The Curve whose shape to match.

**[bpy.types.constraint.influence](../interface/common.md#^rst-e330c41721f9e171)**
How strongly the constraint affects the bone chain.

### Fitting

Section anchor. ^rst-8d52395775695f0e

**Chain Length**
The number of bones affected by the constraint, starting with the owner bone
and walking up its chain of ancestors. A value of 1 will only fit the bone
itself, a value of 2 will fit the bone and its parent, and so on.

**Even Divisions**
When disabled, each bone will cover a distance along the curve relative to its
rest length. When enabled, each bone will cover the same distance regardless
of its rest length.

**Chain Offset**
When disabled, the bone chain will move to match the position of the curve.
When enabled, the bone chain will stay at its original starting location and
mimic the shape of the curve from there.

### Chain Scaling

Section anchor. ^rst-6ebc17e1fc720228

**Use Curve Radius**
Whether to use the [radii](../../../modeling/curves/editing/curve.md#^rst-b9156ac2b0b46a31) of the curve control points
as additional X and Z scaling factors for the bones.

**Y Scale Mode**
How to stretch the bones along the length of the curve.

- :None: Reset the bones to their rest length.
- :Fit Curve: Stretch the bones to cover the entire length of the curve.
- :Bone Original: Keep the bones' original length (including their Pose Mode scale).

**XZ Scale Mode**
How to scale the bones along the normals of the curve (or in other words, how to determine
the thickness of the bones).

- :None: Reset the bones' X and Z scales to 1.
- :Bone Original: Keep the bones' original X and Z scales from Pose Mode.
- :Inverse Scale: Set the X and Z scales to the inverse of the Y scale.
- :Volume Preservation: Similar to the [Stretch To](stretch_to.md#^rst-d7e81db1f3aedd76) constraint.

**Use Original Scale**
Apply *Inverse Scale* or *Volume Preservation* on top of the Pose Mode bone scales,
like in the Stretch To constraint.

**See also**
This subject is seen in-depth in
the [Armature Posing section](../../armatures/posing/bone_constraints/inverse_kinematics/spline_ik.md).

## Example

Section anchor. ^rst-1d0bfd2bdce78362

[External video (not downloaded or viewed)](https://video.blender.org/w/c17c1489-e4ae-440a-85e5-3ca5349d0cb9)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/tracking/spline_ik.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/constraints/tracking/spline_ik.html)
