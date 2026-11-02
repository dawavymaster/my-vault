---
title: "Brick Texture Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/texture/brick.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/texture/brick.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/texture/brick.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Brick Texture
# Brick Texture Node

Section anchor. ^rst-22e094bfbc266be1

**Note**
This node is ported from shader nodes. The manual and images are
referencing the shader version of the node.
This node accepts field inputs and outputs.
When not connected the Vector input has an implicit `position` attribute value.

**Tip**
Texture nodes can produce details at a higher frequency
than geometry can show. This may cause artifacts such
as Moiré type patterns or a lack of detail due to
insufficient sampling points.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeTexBrick.webp).
> Figure option: :align: right
> Figure option: :alt: Brick Texture node.
The *Brick Texture* is used to add a procedural texture producing bricks.

## Inputs

Section anchor. ^rst-d333af2103d4d175

**Color 1/2**
Color of the bricks.
**Mortar**
The color of the area between bricks.
**Scale**
Overall texture scale.
**Mortar Size**
The size of the filling between the bricks known as "mortar"; 0 means no mortar.
**Mortar Smooth**
Blurs/softens the edge between the mortar and the bricks.
This can be useful with a texture and displacement textures.
**Bias**
The color variation between *Color 1/2*.
Values of -1 and 1 only use one of the two colors; values in between mix the colors.
**Brick Width**
The width of the bricks.
**Row Height**
The height of the brick rows.

## Properties

Section anchor. ^rst-aeeda93eecf3a99b

**Offset**
Determines the brick offset of the various rows.
**Frequency**
Determines the offset frequency. A value of 2 gives an even/uneven pattern of rows.
**Squash**
Amount of brick squashing.
**Frequency**
Brick squashing frequency.

## Outputs

Section anchor. ^rst-a76df83f5e9e73f0

**Color**
Texture color output.
**Factor**
Mortar mask (1 = mortar).

## Examples

Section anchor. ^rst-1da900e082e422f8

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_brick_example.jpg).
> Figure option: :width: 200px
Brick texture: Colors changed, Squash 0.62, Squash Frequency 3.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/texture/brick.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/texture/brick.html)
