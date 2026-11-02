---
title: "Texture Slots"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/texture_paint/tool_settings/texture_slots.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/texture_paint/tool_settings/texture_slots.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/texture_paint/tool_settings/texture_slots.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ImagePaint.mode`. ^rst-4000790bb4969cf6

Reference anchor: `bpy.types.ImagePaint.interpolation`. ^rst-f640592d287f8da8

# Texture Slots

Section anchor. ^rst-ce1d3bdbe6718025

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_texture-paint_tool-settings_texture-slots_panel.png).
> Figure option: :align: right
Texture Slots settings.

The combination of images associated with UV maps is called "slots".

Selecting a *Paint Slots* or *Canvas Image*
will also display the corresponding image in the Image Editor.

**Mode**
The slot system includes two painting modes:

**Material**
This mode tries to detect the slots from the materials of the mesh.

For the Cycles renderer, all textures (*Image Texture* node) in the material's node tree
are added in the slots tab.

**Active Paint Texture Index**
A [List view](../../../interface/controls/templates/list_view.md#^rst-30b0b2b861105e66) of slots.
Activate a certain slot to use it for painting by **LMB** click on it.

**Single Image**
You can just select an existing image and painting will use the active UV layer for painting.

**Image**
Allows you to select the image used as a canvas.

**New**
Create a new image.
**UV Map**
Allows you to select the UV layer for painting.
(Same as the currently active UV map in the mesh's *UV Maps* panel.)
**Texture Filter Type**
Set the interpolation mode of the texture. This can be Linear or Closest.

**Save All Images**
Repack (or save if external file) all edited images.
Same as in the [Image Editor](../../../editors/image/introduction.md).

Reference anchor: `bpy.ops.paint.add_simple_uvs`. ^rst-8e0ae7bf6c16c1ee

**Add Simple UVs**
The *Add Simple UVs* does a simple cube unwrap followed by a pack operation.
It's still recommended to make a custom unwrap.

This operator is available when the object does not already have a UV Map.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/texture_paint/tool_settings/texture_slots.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/texture_paint/tool_settings/texture_slots.html)
