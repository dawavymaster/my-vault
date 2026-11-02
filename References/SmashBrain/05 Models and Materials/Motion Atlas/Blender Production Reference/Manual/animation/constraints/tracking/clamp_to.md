---
title: "Clamp To Constraint"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/constraints/tracking/clamp_to.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/tracking/clamp_to.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/tracking/clamp_to.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Object Constraints; Clamp To Constraint
Reference anchor: `bpy.types.ClampToConstraint`. ^rst-d5f4286b5fce7d9b

# Clamp To Constraint

Section anchor. ^rst-90880c935021434c

The *Clamp To* constraint snaps an object or bone to a [Curve](../../../modeling/curves/introduction.md).
Specifically, it works as follows:

- If no explicit *Main Axis* is chosen, the constraint picks one automatically based on the longest
side of the Curve's bounding box.
- Using this axis, it compares the original coordinate of the object or bone to the minimum and maximum
coordinates of the Curve, and remaps it to the range 0-1 accordingly.
- This remapped coordinate is then used as a "curve time" to determine the position along the Curve,
where a value of 0 corresponds to the first control point and 1 to the last.

Unless the Curve is a perfectly straight line, the object's/bone's coordinate along the *Main Axis*
will likely change.

If the object or bone moves along the Curve in the opposite direction than the expected one,
use [bpy.ops.curve.switch_direction](../../../modeling/curves/editing/segments.md#^rst-32e38dfdfaef6e05) to flip the order of the Curve's control points.

**Important**
While the object's/bone's original coordinate is evaluated in world space, the Curve's bounding box
is evaluated in the Curve's local space.

This means that, if the Curve originally stretched from -5 to 10 on the global X axis but was then moved,
rotated, and scaled so that it now stretches from 20 to 90 on the global Z axis, the *Main Axis* will
still be chosen as X, and the object/bone still needs to move from -5 to 10 on the global X axis to be
successfully moved along the Curve.

For the most intuitive results, keep the Curve object at the default rotation.

**Note**
[Bézier handles](../../../modeling/curves/structure.md#^rst-6955c452cce8f305) and control point [radii](../../../modeling/curves/editing/curve.md#^rst-b9156ac2b0b46a31)
are included in the calculation of the bounding box.

**See also**
The [Follow Path Constraint](../relationship/follow_path.md) can not just position an
object/bone on a Curve, but also orient it along the Curve's direction.

## Options

Section anchor. ^rst-d458d0bf6e123b8d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_tracking_clamp-to_panel.png).
Clamp To constraint.

**[Target](../interface/common.md#^rst-656bd2cb12df401d)**
The Curve object to snap to.

**Main Axis**
The axis for determining the constraint owner's coordinate and the Curve's minimum/maximum
coordinates.

**Cyclic**
When disabled, the constraint owner will stop at the start/end of the Curve when it leaves
the range of the Curve's bounding box. When enabled, it will jump to the opposite side
and begin another run along the Curve.

This option is mainly useful for Curves that are also [cyclic](../../../modeling/curves/editing/curve.md#^rst-c30999d8b3b4122c)
(closed).

**[bpy.types.constraint.influence](../interface/common.md#^rst-e330c41721f9e171)**
How strongly the constraint affects the object.

## Example

Section anchor. ^rst-ed32d52dbde2f9df

[External video (not downloaded or viewed)](https://video.blender.org/w/c3e07449-aff7-43d6-b017-5bbd888cf52c)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/tracking/clamp_to.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/constraints/tracking/clamp_to.html)
