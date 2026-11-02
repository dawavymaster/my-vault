---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/texture_node/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/texture_node/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/texture_node/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

**Source index terms:** Editors; Texture Node Editor
**Source index terms:** Nodes; Texture Nodes
# Introduction

Section anchor. ^rst-47ce73d5d77298bc

The Texture Node Editor allows creating custom textures by combining colors,
procedural patterns, and images in various ways. This is a step up from the
[built-in textures](../../render/materials/legacy_textures/introduction.md),
where you can select a type from a list and not much more.

**Note**
Textures -- both built-in ones and node-based ones -- are a legacy feature.
For their original main purpose, which was of course texturing objects,
they have been replaced by [Materials](../../render/materials/introduction.md)
which are set up in the [Shader Editor](../shader_editor.md).

Today, the use of Textures is limited to:

- [Brushes](../../sculpt_paint/brush/texture.md).
- The [Displace Modifier](../../modeling/modifiers/deform/displace.md).
- Influencing size, density etc. of [particle systems](../../physics/particles/texture_influence.md).
- Influencing emission locations of [fire/smoke simulations](../../physics/fluid/type/flow.md#^rst-1d9cdc681f47019e).

In addition, the Displace modifier and fire/smoke simulations don't support
node-based textures, instead only working with the built-in ones.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_texture-node_introduction_types-combined.png).
> Figure option: :width: 600px
Combined textures based on nodes.

## Using Texture Nodes

Section anchor. ^rst-03ba20bc1852d4da

The default Blender layout has no workspace containing the Texture Node Editor.
You need to manually open it in an [area](../../interface/window_system/areas.md) of choice.

Once the editor is open, you first need to set the empty *Texture Type* selector to *Brush*,
after which you can use the [Data-Block Menu](../../interface/controls/templates/data_block.md)
to start creating textures. Note that you need to enable *Use Nodes* in the header
before you can add nodes.

## Header

Section anchor. ^rst-c54dec740f7db220

See [Nodes](../../interface/controls/nodes/index.md) for the header items common to
all node editors.

**Texture Type**
**World**
Deprecated -- the scene's [World Environment](../../render/lights/world.md) is now defined using
a Material rather than a Texture.
**Brush**
Show brush Textures in the data-block menu. Because the other two types are deprecated,
this effectively shows all Textures.
**Line Style**
Deprecated -- [Line Styles](../../render/freestyle/view_layer/line_style/index.md)
for the Freestyle renderer are now defined using Materials rather than Textures.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/texture_node/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/texture_node/introduction.html)
