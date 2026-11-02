---
title: "Offset Point in Curve Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/topology/offset_point_in_curve.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/topology/offset_point_in_curve.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/topology/offset_point_in_curve.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Offset Point in Curve
Reference anchor: `bpy.types.GeometryNodeOffsetPointInCurve`. ^rst-04a2d7b246d53004

# Offset Point in Curve Node

Section anchor. ^rst-c76cf3362b498fb2

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeOffsetPointInCurve.webp).
> Figure option: :align: right
> Figure option: :alt: Offset Point in Curve node.
The *Offset Point in Curve* node retrieves other points in the same curve as
the input control point. This is like starting at a specific control point and
walking along neighboring points toward the start or end of the curve.

Conceptually the operation is similar to the
[Offset Corner in Face Node](../../mesh/topology/offset_corner_in_face.md),
but the point index doesn't wrap around to the other end of the curve unless it is cyclic.

## Inputs

Section anchor. ^rst-4625dd8b214bedbb

**Point Index**
The index of the input control point.

**Note**
By default this uses the [index](../../geometry/read/input_index.md)
from the field context, which makes it important that the node is evaluated on
the point domain.

**Offset**
The number of points to move around the curve before finding the result.
If the curve is [cyclic](../read/is_spline_cyclic.md)
and the offset goes past the start or end point of the curve, it will wrap around
to the other side.

## Outputs

Section anchor. ^rst-e1c65d5e7fad5950

**Is Valid Offset**
Whether the input control point plus the offset is a valid index of the original curve.
Any offset in a cyclic curve is always valid.

**Point Index**
The index of the offset curve point.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/topology/offset_point_in_curve.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/topology/offset_point_in_curve.html)
