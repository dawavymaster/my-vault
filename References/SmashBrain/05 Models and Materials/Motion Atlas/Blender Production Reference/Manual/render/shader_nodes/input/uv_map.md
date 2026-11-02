---
title: "UV Map Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/input/uv_map.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/uv_map.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/uv_map.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeUVMap`. ^rst-032e2e9663cd69a8

# UV Map Node

Section anchor. ^rst-d08ac3ec851d7e95

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeUVMap.webp).
> Figure option: :align: right
> Figure option: :alt: UV Map Node.
The *UV Map* node outputs texture coordinates from a specific [UV map](../../../modeling/meshes/uv/uv_texture_spaces.md#^rst-0192a80ca8874779).
It is especially useful when working with multiple UV layouts in the same material.
The node is most commonly connected to the *Vector* input of texture nodes,
allowing textures to be placed or manipulated.

**Note**
Unlike the [Texture Coordinate Node](texture_coordinate.md),
which only outputs the active render UV map, this node can access any UV map assigned to the object.

## Inputs

Section anchor. ^rst-45e3479462aab11c

This node has no inputs.

## Properties

Section anchor. ^rst-80ddd3af6ce5dede

**From Instancer **Cycles Only****
See the [From Instancer](texture_coordinate.md#^rst-3aa94f1d71272887)
option of the [Texture Coordinate Node](texture_coordinate.md).

**UV Map**
The name of the [UV map](../../../modeling/meshes/uv/uv_texture_spaces.md#^rst-0192a80ca8874779) to use.
This list is populated from the UV maps available on the object's mesh data-block.
If left unset, the [Active Render](../../../modeling/meshes/uv/uv_texture_spaces.md#^rst-8ee1c0372bfd36da) UV map is used.

## Outputs

Section anchor. ^rst-6f890506f1209385

**UV**
UV coordinates from the specified UV map.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/uv_map.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/input/uv_map.html)
