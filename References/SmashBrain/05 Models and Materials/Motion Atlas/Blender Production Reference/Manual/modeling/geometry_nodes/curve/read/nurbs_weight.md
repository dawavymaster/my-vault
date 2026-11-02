---
title: "NURBS Weight Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/read/nurbs_weight.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/read/nurbs_weight.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/read/nurbs_weight.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; NURBS Weight
Reference anchor: `bpy.types.GeometryNodeNURBSWeight`. ^rst-ce19f61125260393

# NURBS Weight Node

Section anchor. ^rst-ef5e1607d0e98158

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeNURBSWeight.webp).
> Figure option: :align: center
> Figure option: :alt: NURBS Weight node.
The *NURBS Weight* node outputs the NURBS weight of each control point in a NURBS curve.

NURBS weights influence how strongly each control point affects the shape of
the curve. Higher weights pull the curve closer to the corresponding control point.

**Note**
This node reads the built-in `nurbs_weight` attribute. The same values
can be accessed, modified, or transferred using nodes that operate on attributes.

## Inputs

Section anchor. ^rst-d289e2f817e758e0

This node has no inputs.

## Outputs

Section anchor. ^rst-ed94acd5cb431203

**Weight**
The NURBS weight of each control point.

For geometry that is not a NURBS curve, the output is zero.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/read/nurbs_weight.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/read/nurbs_weight.html)
