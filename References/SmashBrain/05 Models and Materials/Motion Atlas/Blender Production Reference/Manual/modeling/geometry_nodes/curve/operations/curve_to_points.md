---
title: "Curve to Points Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/operations/curve_to_points.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/curve_to_points.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/curve_to_points.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Curve to Points
Reference anchor: `bpy.types.GeometryNodeCurveToPoints`. ^rst-43d681da08f0bcca

# Curve to Points Node

Section anchor. ^rst-da3eca40ed3d428d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeCurveToPoints.webp).
> Figure option: :align: right
> Figure option: :alt: Curve to Points node.
The *Curve to Points* node generates a point cloud from a curve.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Curve**
Standard curve input.

**Count**
Number of points generated. This input is only available for *Count* mode.

**Length**
Length of the curve. This input is only available for *Length* mode.

## Properties

Section anchor. ^rst-a02d65067e7aa069

**Mode**
**:Evaluated:**
Creates points from the curve's evaluated points based on
the [resolution](../read/spline_resolution.md) attribute
for NURBS and Bézier splines. This mode will generally be the fastest,
since the second step of sampling equal lengths is not necessary.

**:Count:**
Sample each spline by evenly distributing the specified number of points.

**:Length:**
Sample each spline by splitting it into segments with specified length.
The length will be rounded down so that a whole number of samples will fit in
each input spline. To counteract jumping when the length of the spline changes,
the [Trim Curve Node](trim_curve.md) can be used with
a multiple of this length.

## Outputs

Section anchor. ^rst-dd8fb767d710e375

**Points**
Generated point cloud.

**Tangent**
The normalized [curve tangent](../read/curve_tangent.md) at the sampled
position, or the direct evaluated normal in *Evaluated* mode.

**Normal**
The normal value from the evaluated curve at each result point.
This is the same value from the [Normal Node](../../geometry/read/normal.md)
at those positions.

**Rotation**
The [Euler](../../../../glossary/index.md#^rst-494d7d2b51944dab) rotation build from the *Tangent* and *Normal* outputs, for convenience.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/curve_to_points.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/operations/curve_to_points.html)
