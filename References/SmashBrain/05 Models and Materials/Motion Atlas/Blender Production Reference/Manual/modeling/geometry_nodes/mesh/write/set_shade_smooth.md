---
title: "Set Shade Smooth Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/write/set_shade_smooth.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/write/set_shade_smooth.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/write/set_shade_smooth.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Set Shade Smooth
Reference anchor: `bpy.types.GeometryNodeSetShadeSmooth`. ^rst-0a5d73c87548a8b7

# Set Shade Smooth Node

Section anchor. ^rst-3f8b54f1faf9a9e7

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSetShadeSmooth.webp).
> Figure option: :align: right
> Figure option: :alt: Set Shade Smooth node.
The *Set Shade Smooth* node controls whether the mesh's faces look smooth in the viewport and renders.
The smooth status of both edges and faces can be controlled, corresponding to the `sharp_edge` and
`sharp_face` attributes.
The input node for this data is the [Is Face Smooth Node](../read/is_face_smooth.md).

## Inputs

Section anchor. ^rst-91a080332db7fa43

**Mesh**
Standard geometry input.

**Shade Smooth**
When true, the selected faces will be marked to render smooth shaded.
Otherwise the faces will be rendered flat shaded.

**Selection**
Boolean input for selecting which faces will have the Shade Smooth value applied.

## Properties

Section anchor. ^rst-53407c235084421a

**Domain**
Whether to write smoothness of mesh faces or edges.

## Outputs

Section anchor. ^rst-0a9edfd3162e9a80

**Mesh**
Standard geometry output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/write/set_shade_smooth.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/write/set_shade_smooth.html)
