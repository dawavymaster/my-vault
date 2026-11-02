---
title: "Follow Path Constraint"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/constraints/relationship/follow_path.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/relationship/follow_path.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/relationship/follow_path.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Object Constraints; Follow Path Constraint
Reference anchor: `bpy.types.FollowPathConstraint`. ^rst-7db92f002688b7c8

# Follow Path Constraint

Section anchor. ^rst-3883c39c28aacf67

The *Follow Path* constraint positions an object or bone on a [Curve](../../../modeling/curves/introduction.md).
The desired position can be specified in two ways:

- Using a frame number, namely the [bpy.types.Curve.eval_time](../../../modeling/curves/properties/path_animation.md#^rst-f9be13caed41d821) of the Curve with an optional
*Offset* in the constraint.
- Using a number between 0 and 1, namely the *Offset Factor* in the constraint.

By animating these properties, the object or bone can be made to move along the Curve.
It's also possible to make it rotate to match the Curve's direction.
Use cases include cameras on rails, vehicles on roads, boxes on conveyor belts, and so on.

To set up the constraint more quickly, select the object, add the Curve to the selection,
press **Ctrl-P**, and click *Path Constraint*.

**Tip**
The *Follow Path* constraint can be combined with a
[tracking constraint](../tracking/index.md) to, for example,
keep a moving camera pointed at an object.

**See also**
The [Clamp To Constraint](../tracking/clamp_to.md) snaps an object or bone to
a Curve based on its location.

## Position Offsetting

Section anchor. ^rst-3bcf71ca59515b0f

The constraint uses its owner's position and rotation in [World Space](../../../glossary/index.md#^rst-9f14099ab2eea066)
as offsets to the position and rotation on the Curve. If *Follow Curve*
is disabled, the offsets are added in the Curve's [Local Space](../../../glossary/index.md#^rst-7fc1a3e91438d2f2).
If it's enabled, the offsets are added in the space of the current curve point,
with the global Y axis corresponding to the tangent direction.

In both cases, the Curve's scale acts as a multiplier for the position offset.

**Table — structured rows**
Table option: :widths: 1 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_relationship_follow-path_offset-no-constraint.png).
Before adding the constraint, the cone is offset along the world Y axis.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_relationship_follow-path_offset-no-follow-curve.png).
After adding the constraint, the cone is offset along the Curve's local Y axis.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_relationship_follow-path_offset-follow-curve.png).
When enabling Follow Curve, the cone is offset along the curve point's tangent.

To have the owner perfectly positioned and aligned on the Curve, ensure its
world position and rotation are both zero. This can be done by pressing **Alt-G**
and **Alt-R** respectively.

## Options

Section anchor. ^rst-559212e9e005db73

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_relationship_follow-path_panel.png).
Follow Path constraint.

**[Target](../interface/common.md#^rst-656bd2cb12df401d)**
The Curve object to follow.

**Offset **Fixed Position disabled****
The number of frames to subtract from the Curve's *Evaluation Time*. A positive value will
move the owner to an earlier point on the Curve, while a negative value will move it to
a later point.

**Offset Factor **Fixed Position enabled****
Relative position along the Curve, independent of its *Evaluation Time*. A value of 0 corresponds
to the start of the Curve while a value of 1 corresponds to the end.

**Forward Axis**
The local axis of the owner that should be aligned to the Curve's tangent direction.
Requires that *Follow Curve* is enabled.

A negative axis will make the owner point in the opposite direction.

**Up Axis**
The local axis of the owner that should be aligned (as much as possible) to the global Z axis.
Requires that *Follow Curve* is enabled.

**Important**
The *Forward Axis* and the *Up Axis* must be different. If they are the same,
the constraint will stop working and its icon will turn red.

**Fixed Position**
Ignore the Curve's *Evaluation Time* and position the owner using only the *Offset Factor*.

Despite the name of this property, the owner can still be moved over time by animating
the *Offset Factor*.

**Curve Radius**
Scale the owner based on the [radii](../../../modeling/curves/editing/curve.md#^rst-b9156ac2b0b46a31) of the Curve's
control points.

**Follow Curve**
Rotate the owner according to the *Forward Axis* and the *Up Axis*.

Reference anchor: `bpy.ops.constraint.followpath_path_animate`. ^rst-b88bbb983faa2491

**Animate Path**
By default, the Curve's *Evaluation Time* is static and the constraint owner doesn't move.
Clicking this button will animate the *Evaluation Time* so that it's always equal to the
current scene frame.

Of course, it's also possible to skip this button and animate the *Evaluation Time* by hand.

**[bpy.types.constraint.influence](../interface/common.md#^rst-e330c41721f9e171)**
How strongly the constraint affects the owner.

## Example

Section anchor. ^rst-8adff9d233cadd0f

[External video (not downloaded or viewed)](https://video.blender.org/w/24507160-624d-423e-a8dd-5110ff8823d1)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/relationship/follow_path.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/constraints/relationship/follow_path.html)
