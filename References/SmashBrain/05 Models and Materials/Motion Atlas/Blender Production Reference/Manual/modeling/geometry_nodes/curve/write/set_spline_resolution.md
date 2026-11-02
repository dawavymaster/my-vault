---
title: "Set Spline Resolution Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/write/set_spline_resolution.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/write/set_spline_resolution.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/write/set_spline_resolution.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Set Spline Resolution
Reference anchor: `bpy.types.GeometryNodeSetSplineResolution`. ^rst-5de27b41eae087f0

# Set Spline Resolution Node

Section anchor. ^rst-0c33bbf5379ba6c5

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSetSplineResolution.webp).
> Figure option: :align: right
> Figure option: :alt: Set Spline Resolution node.
The *Set Spline Resolution* node sets the value for how many evaluated points should be generated on the curve for
every control point. It only has an effect on [NURBS](../../../../glossary/index.md#^rst-3e249c323c42a7b9), [Bézier](../../../../glossary/index.md#^rst-afcfdb177ae1810f), and Catmull Rom splines. In case of
Bézier splines, the resolution does not have an effect on segments between vector handles.

The evaluated points are displayed in the viewport, used in the
[Curve to Mesh Node](../operations/curve_to_mesh.md) node,
and optionally used in the [Resample Curve Node](../operations/resample_curve.md).

The input node for this data is the [Spline Resolution Node](../read/spline_resolution.md).

## Inputs

Section anchor. ^rst-d289e2f817e758e0

**Curve**
Standard geometry input.

**Selection**
Whether or not to change the resolution value on each spline. True values mean the value will be changed,
false values mean the resolution will remain the same.

**Resolution**
The number of evaluated points generated for each control point in NURBS and Bézier splines.
It controls the accuracy of operations like trimming or sampling a curve.
Higher resolutions are more accurate, but slower.

## Outputs

Section anchor. ^rst-0a9edfd3162e9a80

**Curve**
Standard geometry output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/write/set_spline_resolution.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/write/set_spline_resolution.html)
