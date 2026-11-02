---
title: "Set Spline Type Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/write/set_spline_type.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/write/set_spline_type.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/write/set_spline_type.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Set Spline Type
Reference anchor: `bpy.types.GeometryNodeCurveSplineType`. ^rst-1893546e08c0451a

# Set Spline Type Node

Section anchor. ^rst-b11680983a6470da

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeCurveSplineType.webp).
> Figure option: :align: right
> Figure option: :alt: The Set Spline Type node.
Sets the spline type for the splines in the curve component that
are in the selection.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Curve**
Standard geometry input with a curve component.

**Selection**
The splines whose spline types will be changed.

## Properties

Section anchor. ^rst-d6a311b102b2073b

**Spline Type**
The type to convert the splines in the selection to.
Read the [Spline Types](../../../curves_new/structure.md#^rst-df058d07e04bb4a9) page for more details
on the different spline types.

**:Bézier:**
Convert to a Bézier spline. A spline converted from a poly spline gets vector handles,
while one converted from NURBS or Catmull Rom spline gets auto handles.

**Note**
When converting from a NURBS spline to a Bézier spline,
at least six points are needed.
When the number of points is not a multiple of three
a full conversion is not possible and the spline has to be truncated.
**:NURBS:**
Convert to a NURBS spline.
**:Poly:**
Convert to a poly spline.
**:Catmull Rom:**
Convert to a Catmull Rom spline.

## Outputs

Section anchor. ^rst-43e488fb80f063ff

**Curve**
Standard curve output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/write/set_spline_type.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/write/set_spline_type.html)
