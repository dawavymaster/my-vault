---
title: "Brick Texture Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/textures/brick.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/brick.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/brick.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeTexBrick`. ^rst-8f96630aeef1968f

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/brick.rst#L2).

# Brick Texture Node

Section anchor. ^rst-22c557edc6aab9cd

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeTexBrick.webp).
> Figure option: :align: right
> Figure option: :alt: Brick Texture node.
The *Brick Texture* is used to add a procedural texture producing bricks.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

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
The ratio of brick's width relative to the texture scale.
**Row Height**
The ratio of brick's row height relative to the texture scale.

## Properties

Section anchor. ^rst-4f8c51e4ce379cd4

**Offset**
Determines the brick offset of the various rows.
**Frequency**
How often rows are offset; a value of 2 gives an even/uneven pattern of rows.

**Squash**
Factor to adjust the brick's width for particular rows determined by the *Frequency*
**Frequency**
How often rows consist of "squished" bricks.

## Outputs

Section anchor. ^rst-43e488fb80f063ff

**Color**
Texture color output.
**Factor**
Mortar mask (1 = mortar).

## Examples

Section anchor. ^rst-36e50da919b2f33d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_brick_example.jpg).
> Figure option: :width: 200px
Brick texture: Colors changed, Squash 0.62, Squash Frequency 3.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/brick.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/textures/brick.html)
