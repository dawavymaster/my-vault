---
title: "Set NURBS Weight Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/write/set_nurbs_weight.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/write/set_nurbs_weight.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/write/set_nurbs_weight.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Set NURBS Weight
Reference anchor: `bpy.types.GeometryNodeSetNURBSWeight`. ^rst-6088510f5bd33acb

# Set NURBS Weight Node

Section anchor. ^rst-4a55e6969357554a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSetNURBSWeight.webp).
> Figure option: :align: right
> Figure option: :alt: Set NURBS Weight node.
The *Set NURBS Weight* node sets the weight of control points
on NURBS curves by modifying the `nurbs_weight` attribute.

In NURBS curves, the weight influences how strongly a control point affects the
shape of the curve. Higher weights pull the curve closer to the control point,
while lower weights reduce its influence.

## Inputs

Section anchor. ^rst-5a5f0c955a473853

**Curve**
Input curve geometry. Only curves of type NURBS are affected; other curve
types are passed through unchanged.

**Selection**
The control points whose weights will be modified.

**Weight**
The weight value assigned to the selected control points.

## Outputs

Section anchor. ^rst-617e68818cd89d9e

**Curve**
The modified curve geometry with updated NURBS weights.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/write/set_nurbs_weight.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/write/set_nurbs_weight.html)
