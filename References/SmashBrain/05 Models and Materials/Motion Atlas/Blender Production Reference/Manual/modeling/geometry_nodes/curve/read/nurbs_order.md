---
title: "NURBS Order Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/read/nurbs_order.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/read/nurbs_order.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/read/nurbs_order.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; NURBS Order
Reference anchor: `bpy.types.GeometryNodeNURBSOrder`. ^rst-a49e047f996c5b78

# NURBS Order Node

Section anchor. ^rst-73f2681bbb94cc01

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeNURBSOrder.webp).
> Figure option: :align: center
> Figure option: :alt: NURBS Order node.
The *NURBS Order* node outputs the order of each NURBS spline.

The order determines how many control points influence each segment of the curve.
Higher orders produce smoother curves with broader control over the curve shape.

**Note**
This node reads the built-in `nurbs_order` attribute. The same values
can be accessed, modified, or transferred using nodes that operate on attributes.

## Inputs

Section anchor. ^rst-d289e2f817e758e0

This node has no inputs.

## Outputs

Section anchor. ^rst-ed94acd5cb431203

**Order**
The order of the NURBS spline.

For geometry that is not a NURBS curve, the output is zero.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/read/nurbs_order.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/read/nurbs_order.html)
