---
title: "Mask"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/texture_paint/tool_settings/mask.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/texture_paint/tool_settings/mask.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/texture_paint/tool_settings/mask.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Mask

Section anchor. ^rst-7cfcd02db0f2b11d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_texture-paint_tool-settings_mask_panel.png).
> Figure option: :align: right
Mask settings.

Reference anchor: `bpy.types.ImagePaint.stencil`. ^rst-a0a9ffc20292adf1

## Stencil Mask

Section anchor. ^rst-e0feef54878808bd

Specify an additional image texture that defines masked surfaces.
Masked surfaces can be defined with the Mask brush
and will not be affected by painting.

The mask can be deactivated by the checkbox in the header.

**Stencil Image**
Image used as a mask. See [ui-data-block](../../../interface/controls/templates/data_block.md#^rst-00f0f25bd9d2ab5a).
**UV Layer**
Allows you to select the UV layer for the mask image.
**Display Color**
Mask color in the viewport. See [ui-color-picker](../../../interface/controls/templates/color_picker.md#^rst-ad485eb3e51fe333).

**[icon omitted: image_alpha] Invert**
Inverts the mask.

Reference anchor: `bpy.types.Paint.use_cavity`. ^rst-182a1ad3be3df40e

## Cavity Mask

Section anchor. ^rst-58bbdc2f505cd926

Cavity masking means that the brush will be masked if there is a cavity or a hill
on the mesh surface depending on the mesh options. The cavity algorithm is vertex-based.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/texture_paint/tool_settings/mask.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/texture_paint/tool_settings/mask.html)
