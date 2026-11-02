---
title: "Set NURBS Order Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/write/set_nurbs_order.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/write/set_nurbs_order.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/write/set_nurbs_order.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Set NURBS Order
Reference anchor: `bpy.types.GeometryNodeSetNURBSOrder`. ^rst-b105965cb8323f76

# Set NURBS Order Node

Section anchor. ^rst-cda81c60449a403c

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSetNURBSOrder.webp).
> Figure option: :align: right
> Figure option: :alt: Set NURBS Order node.
Controls how many control points influence each evaluated point of a NURBS curve
by modifying the `nurbs_order` attribute.

Higher order values result in smoother curves with broader influence from control points,
while lower values make the curve follow control points more closely.

Typical use cases include:

- Increasing smoothness for organic or flowing shapes.
- Reducing order to tighten control around sharp features.
- Matching curve behavior between different NURBS splines.
- Refining procedural curve generation.

## Inputs

Section anchor. ^rst-3c913407e636edd1

**Curve**
Input curves. The node only affects curves of type NURBS.

**Selection**
The points whose NURBS order will be changed.

**Order**
The number of control points influencing each evaluated point.

Valid values depend on the number of control points in the spline.
Higher values increase smoothness but require more points.

## Outputs

Section anchor. ^rst-2bbeec486521dcca

**Curve**
Standard curve output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/write/set_nurbs_order.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/write/set_nurbs_order.html)
