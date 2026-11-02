---
title: "Bézier Segment Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/primitives/bezier_segment.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/primitives/bezier_segment.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/primitives/bezier_segment.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Bézier Segment
Reference anchor: `bpy.types.GeometryNodeCurvePrimitiveBezierSegment`. ^rst-0a54f7d05a31190a

# Bézier Segment Node

Section anchor. ^rst-ee0072351ccd24a6

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeCurvePrimitiveBezierSegment.webp).
> Figure option: :align: right
> Figure option: :alt: Bézier Segment Node.
The *Bézier Segment* node generates a 2D Bézier spline from the given control points and handles.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Resolution**
The number of edges on the curve.

**Start, End**
Positions of the start and end control point of the curve.

**Start Handle, End Handle**
Positions of the handles used to define the shape of the curve.

## Properties

Section anchor. ^rst-80ddd3af6ce5dede

**Mode**
**:Position:**
The handle inputs are the absolute positions of the handles in 3D space.
**:Offset:**
The handle positions are relative to the control point on the curve.
The handle inputs give the offset from the control points.

## Outputs

Section anchor. ^rst-0a9edfd3162e9a80

**Curve**
Bézier spline generated from the inputs.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/primitives/bezier_segment.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/primitives/bezier_segment.html)
