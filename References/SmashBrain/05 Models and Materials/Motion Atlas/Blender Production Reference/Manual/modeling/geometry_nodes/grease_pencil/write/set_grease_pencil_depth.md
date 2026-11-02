---
title: "Set Grease Pencil Depth Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/grease_pencil/write/set_grease_pencil_depth.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/grease_pencil/write/set_grease_pencil_depth.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/grease_pencil/write/set_grease_pencil_depth.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Set Grease Pencil Depth
Reference anchor: `bpy.types.GeometryNodeSetGreasePencilDepth`. ^rst-9993347a9dfeb684

# Set Grease Pencil Depth Node

Section anchor. ^rst-d3a24c6a67c8b2ed

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSetGreasePencilDepth.webp).
> Figure option: :align: right
> Figure option: :alt: Set Grease Pencil Depth Node.
The *Set Grease Pencil Depth* node sets the Grease Pencil
[depth order](../../../../grease_pencil/properties/strokes.md#^rst-9e68d6d6cd1582d2) to use.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Grease Pencil**
The input Grease Pencil geometry.
**Depth Order**
Defines how the strokes are ordered in 3D space (for objects not displayed *In Front*).

**:2D Layers:**
The Strokes drawing order respect the order of the 2D layers list (top to bottom)
and ignores the real position of the strokes in 3D space.
See [2D Layers](../../../../grease_pencil/properties/layers.md) for more information.
**:3D Location:**
The strokes drawing order is based on the stroke location in 3D space.

## Outputs

Section anchor. ^rst-9327edf4fa2dc434

**Grease Pencil**
The modified Grease Pencil geometry.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/grease_pencil/write/set_grease_pencil_depth.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/grease_pencil/write/set_grease_pencil_depth.html)
