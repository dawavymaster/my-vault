---
title: "Set Grease Pencil Softness Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/grease_pencil/write/set_grease_pencil_softness.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/grease_pencil/write/set_grease_pencil_softness.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/grease_pencil/write/set_grease_pencil_softness.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Set Grease Pencil Softness
Reference anchor: `bpy.types.GeometryNodeSetGreasePencilSoftness`. ^rst-234acf7c2ccd1be6

# Set Grease Pencil Softness Node

Section anchor. ^rst-bf9f70f03ee65e27

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSetGreasePencilSoftness.webp).
> Figure option: :align: right
> Figure option: :alt: Set Grease Pencil Softness node.
The *Set Grease Pencil Softness* node sets a stroke's softness,
which controls how much a stroke's edges fade out. Higher softness values create more transparent,
blurred edges, while lower values produce crisper, more defined strokes.

## Inputs

Section anchor. ^rst-b5966dcc54711a53

**Grease Pencil**
Grease Pencil geometry input.

**Selection**
A boolean field that controls which stroke points are affected.
Only elements where the selection is true will be modified.
By default, all strokes are affected.

**Softness**
The softness value to assign. Higher values increase the fade at stroke edges.
This input sets the value for the `softness` attribute.

## Outputs

Section anchor. ^rst-366d8d5ae34debe0

**Grease Pencil**
The modified Grease Pencil geometry with updated softness values.

## Example

Section anchor. ^rst-a782278d52e1b61d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/geometry_nodes-grease_pencil-set_gp_softness.png).
> Figure option: :align: center
Softness of 0.0 (left) compared to softness of 0.16 (right).

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/grease_pencil/write/set_grease_pencil_softness.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/grease_pencil/write/set_grease_pencil_softness.html)
