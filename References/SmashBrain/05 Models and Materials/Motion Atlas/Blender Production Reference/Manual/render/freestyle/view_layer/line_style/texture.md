---
title: "Texture"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/freestyle/view_layer/line_style/texture.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/texture.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/texture.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Texture

Section anchor. ^rst-b6caa3e6a8c9e27d

Assigns a texture to the Freestyle stroke.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_freestyle_parameter-editor_line-style_texture_tab.png).
> Figure option: :align: center
> Figure option: :width: 50%
Line Style: Texture.

Reference anchor: `bpy.types.FreestyleLineStyle.use_nodes`. ^rst-166f11e7953d6e7b

**Use Nodes**
In Cycles textures are defined by means of shader [Nodes](texture.md#^rst-aa7d75f4c0bb45ee).

Reference anchor: `bpy.types.FreestyleLineStyle.texture_spacing`. ^rst-5126583e2c9dbce9

**Spacing Along Stroke**
Allows to set the "pace" of textures mapped along the length of strokes.

**Go to Linestyle Textures**
A shortcut to the line style texture properties in the other *Textures* tab of the Properties.
Make sure to first enable *Use Nodes*.

## Nodes

Section anchor. ^rst-aa7d75f4c0bb45ee

### UV Along Stroke Node

Section anchor. ^rst-f0d63076ee4c9abf

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeUVAlongStroke.webp).
> Figure option: :align: right
UV Along Stroke Node.

The *UV Along Stroke* input node is maps textures along the stroke length,
making it possible to mimic pencil, paintbrush, and other art medium marks.

**Note**
These UV maps become available only during the Freestyle rendering process.
Hence, the UV Along Stroke node cannot be replaced by the conventional UV Map input node
which takes an existing UV map already defined as part of mesh data.

#### Inputs

Section anchor. ^rst-906852404d81bb13

This node has no inputs.

#### Properties

Section anchor. ^rst-69ff5bdd39e05ce3

**Use Tips**
Allows to use lower quarters of a texture image for the head and tail tips of a stroke,
while the upper half for the stroke body.

#### Outputs

Section anchor. ^rst-a76df83f5e9e73f0

**UV**
UV maps defined along strokes.

### Line Style Output Node

Section anchor. ^rst-e1c3a666f50748ed

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeOutputLineStyle.webp).
> Figure option: :align: right
Line Style Output Node.

The *Line Style Output* node specifies how to mix the texture information
into the base color of line styles.

#### Inputs

Section anchor. ^rst-ac944f1afac23943

**Color**
Color input for the texture.
**Color Factor**
Standard mix factor of the *Color* value.
**Alpha**
Alpha input for the texture.
**Alpha Factor**
Standard mix factor of the *Alpha* value.

#### Properties

Section anchor. ^rst-158906d78c19ef33

**Mix**
The Blend mode can be selected in the select menu.
See [Color Blend Modes](../../../../glossary/index.md#^rst-7db04645b0aabb8d) for details on each blending mode.
**Clamp**
Limit the highest color value to not exceed 1.0.

#### Outputs

Section anchor. ^rst-8ee77a53f281cb9a

This node has no outputs.

## Example

Section anchor. ^rst-59a77bbe54357a3f

The image below shows a typical shader node tree that maps a floral texture image along strokes.
The UV Along Stroke input node retrieves UV maps defined by Freestyle along generated strokes, and
passes them to the Vector input channel of the Image Texture node.
A texture image is selected in the Image Texture node,
and its color is inputted to the Alpha channel of the Line Style Output node.
Since the Alpha Factor is set to one, the texture image replaces the base alpha transparency of the active line style
(shown in the Freestyle Line Style panel).
On the other hand, the Mix blend mode is selected in the Line Style Output node with the Color Factor set to zero,
so that the gradient line color specified in the active line style is applied along strokes.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_freestyle_parameter-editor_line-style_texture_uv-along-stroke-example.png).
Example of Line Style Nodes
([blend-file ](https://archive.blender.org/wiki/2015/index.php/File:Blender_272_textured_strokes_in_cycles.blend)).

It is noted that the texture image `FS_floral_brush.png`
shown in the screen capture is an example of Freestyle brush images with tips.
Specifically, the upper half of the image is used as a seamless horizontal tile of the stroke body.
Whereas the parts in the lower half are tips (stroke caps) at both ends of the stroke.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/texture.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/freestyle/view_layer/line_style/texture.html)
