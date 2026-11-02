---
title: "Set Spline Cyclic Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/write/set_spline_cyclic.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/write/set_spline_cyclic.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/write/set_spline_cyclic.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Set Spline Cyclic
Reference anchor: `bpy.types.GeometryNodeSetSplineCyclic`. ^rst-9c45d41fb2146009

# Set Spline Cyclic Node

Section anchor. ^rst-40c61d84431d5220

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSetSplineCyclic.webp).
> Figure option: :align: right
> Figure option: :alt: Set Spline Cyclic node.
The *Set Spline Cyclic* node changes whether splines loop back on themselves --
that is, whether their first and last control points are connected.

You can use the [Is Spline Cyclic Node](../read/is_spline_cyclic.md)
to read this property.

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

**Curve**
Standard geometry input.

**Selection**
Whether to change the cyclic setting for each spline. *True* means the
setting will be changed, *false* means it will stay the same.

**Cyclic**
Whether to connect the first and last control points of each spline.

## Outputs

Section anchor. ^rst-366d8d5ae34debe0

**Curve**
Standard geometry output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/write/set_spline_cyclic.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/write/set_spline_cyclic.html)
