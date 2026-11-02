---
title: "Curve Tangent Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/read/curve_tangent.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/read/curve_tangent.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/read/curve_tangent.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Curve Tangent
Reference anchor: `bpy.types.GeometryNodeInputTangent`. ^rst-014e0537c616287f

# Curve Tangent Node

Section anchor. ^rst-c92b1abc784c9b09

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeInputTangent.webp).
> Figure option: :align: right
> Figure option: :alt: Curve Tangent node.
The *Curve Tangent* node outputs the direction that a curve points in at each control point,
depending on the direction of the curve (which can be controlled with
the [Reverse Curve Node](../operations/reverse_curve.md)). The output values are normalized vectors.

**Warning**
For NURBS and Bézier spline curves, keep in mind that the value retrieved from this node is
the value at every control point, which may not correspond to the visible *evaluated* points.
For example, a Bézier spline might have 48 evaluated points, but only four control points,
if its resolution is 12. For NURBS splines the difference may be even more pronounced and the result
may not be as expected. A [Resample Curve Node](../operations/resample_curve.md) can be used to
create a poly spline, where there is a control point for every evaluated point.

## Inputs

Section anchor. ^rst-3c913407e636edd1

This node has no inputs.

## Outputs

Section anchor. ^rst-9327edf4fa2dc434

**Tangent**
The direction of the curve at every control point.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/read/curve_tangent.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/read/curve_tangent.html)
