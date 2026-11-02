---
title: "Color"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modes/draw/tool_settings/color.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/tool_settings/color.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/tool_settings/color.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `grease-pencil-draw-color`. ^rst-666e6b23ef8f6cc3

# Color

Section anchor. ^rst-ab2a8a42f4d61010

Reference anchor: `bpy.types.GpPaint.color_mode`. ^rst-493ee39603d4fadc

**Paint Mode**
Controls the source of the stroke color.
The mode can be pinned to the brush by enabling the Pin icon in the Tool Settings header.

- :Material: Use the stroke/fill base color material.
- :Color Attribute: Use Color Attribute.

**Color Picker**
Sets the primary brush color.

**Color, Secondary Color**
The color of the brush. See [ui-color-picker](../../../../interface/controls/templates/color_picker.md#^rst-ad485eb3e51fe333).

Reference anchor: `bpy.types.BrushGpencilSettings.vertex_mode`. ^rst-5166cc7c7afaf3aa

**Mode**
The color transformation will be applied on the stroke and/or the fill color.

- :Stroke: Only paint over strokes.
- :Fill: Only paint over fill areas.
- :Stroke & Fill: Paint over strokes and fill areas.

Reference anchor: `bpy.types.BrushGpencilSettings.vertex_color_factor`. ^rst-69b2377270a868da

**Mix Factor**
Mixing factor between the selected color and the base material color.

## Palette

Section anchor. ^rst-5c333e0c53c859fb

Active Color Palette. See [bpy.types.PaletteColor](../../../../interface/controls/templates/color_palette.md#^rst-c15a915e7e1d4381).

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/tool_settings/color.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modes/draw/tool_settings/color.html)
