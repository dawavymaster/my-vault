---
title: "Set Grease Pencil Color Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/grease_pencil/write/set_grease_pencil_color.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/grease_pencil/write/set_grease_pencil_color.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/grease_pencil/write/set_grease_pencil_color.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Set Grease Pencil Color
Reference anchor: `bpy.types.GeometryNodeSetGreasePencilColor`. ^rst-3444455269e50854

# Set Grease Pencil Color Node

Section anchor. ^rst-16ca0dc1e3c725f4

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSetGreasePencilColor.webp).
> Figure option: :align: right
> Figure option: :alt: Set Grease Pencil Color Node.
The *Set Grease Pencil Color* node sets the color and opacity attributes
of strokes and fills on Grease Pencil geometry.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Grease Pencil**
The input Grease Pencil geometry.

**Selection**
A boolean field to determine which elements to affect.
Elements with a value of true will be modified.

**Mode**
Determines which component of the stroke is affected:

- :Stroke: Apply the color and opacity to stroke points.
- :Fill: Apply the color and opacity to stroke fills.

**Color**
The new color to apply.

**Opacity**
The opacity value to apply.

## Outputs

Section anchor. ^rst-0a9edfd3162e9a80

**Grease Pencil**
The modified Grease Pencil geometry.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/grease_pencil/write/set_grease_pencil_color.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/grease_pencil/write/set_grease_pencil_color.html)
