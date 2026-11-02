---
title: "Star Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/primitives/star.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/primitives/star.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/primitives/star.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Star
Reference anchor: `bpy.types.GeometryNodeCurveStar`. ^rst-7465e6f71bc8e1d6

# Star Node

Section anchor. ^rst-b2a372ecd04f3cd4

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeCurveStar.webp).
> Figure option: :align: right
> Figure option: :alt: Star Node.
The *Star* node generates a poly spline in a star pattern by connecting alternating points of two circles.
The points on the inner circle are offset by a rotation so that they lie in between the points on the outer circle.
This offset can be changed with the twist input.

## Inputs

Section anchor. ^rst-b5966dcc54711a53

**Points**
Number of points on each of the circles.

**Inner Radius, Outer Radius**
Radii of the two circles on which to place the control points.
The inner radius can be larger than the outer radius.

**Twist**
Angle offset of the inner circle.
The twist value rotates the points on the circle corresponding with the inner radius
counterclockwise by the given angle.

## Outputs

Section anchor. ^rst-366d8d5ae34debe0

**Curve**
Poly spline generated from the inputs.

**Outer Points**
A boolean attribute field with a selection of the points on the *Outer Radius*, which is every
other point.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/primitives/star.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/primitives/star.html)
