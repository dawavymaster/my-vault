---
title: "Spline Parameter Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/read/spline_parameter.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/read/spline_parameter.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/read/spline_parameter.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Spline Parameter
Reference anchor: `bpy.types.GeometryNodeSplineParameter`. ^rst-9b3b29584a68e883

# Spline Parameter Node

Section anchor. ^rst-3dea204deafa2452

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSplineParameter.webp).
> Figure option: :align: right
> Figure option: :alt: Spline Parameter node.
The *Spline Parameter* node outputs how far along each spline a control point is.
The *Factor* output is different from dividing the index by the total number of control points,
because the control points might not be equally spaced along the curve.

The first value is zero, so the output corresponds to the length at the control point rather than
including the length of the following segment.

When used on the spline domain, the node outputs the portion of the total length of the curve (including
all splines) has been traversed at the start of each spline. The order of the curve's splines is visible
in the [Spreadsheet Editor](../../../../editors/spreadsheet.md).

**Warning**
For NURBS and Bézier spline curves, keep in mind that the value retrieved from this node is
the value at every control point, which may not correspond to the visible *evaluated* points.
For NURBS splines the difference may be even more pronounced and the result may not be as expected.
A [Resample Curve Node](../operations/resample_curve.md) node can be used to create a poly spline,
where there is a control point for every evaluated point.

**Note**
When the *Length* is zero, the *Factor* is arbitrary. In this case the result is
exceptionally calculated dividing the index by the total number of control points or curves.

## Inputs

Section anchor. ^rst-9e3b561ff62664ea

This node has no inputs.

## Outputs

Section anchor. ^rst-2bbeec486521dcca

**Factor**
When the node is used on the point domain, the value is the portion of the spline's
total length at each control point. On the spline domain it is the portion of the
curve's total length at the start of the spline.

**Length**
When the node is used on the point domain, the value is the distance along the spline to each
control point. On the spline domain it is the length along the entire curve at the start
of the spline.

**Index**
Each control point's index on its spline. This is different from the output of the
[index node](../../geometry/read/input_index.md), which also counts the
control points in all previous splines.

## Examples

Section anchor. ^rst-36e50da919b2f33d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_curve_curve-parameter_example.png).
> Figure option: :align: right
The parameter used to control the radius of the curve.
The beginning of the spline has a radius of 0, the end has a radius of 1.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/read/spline_parameter.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/read/spline_parameter.html)
