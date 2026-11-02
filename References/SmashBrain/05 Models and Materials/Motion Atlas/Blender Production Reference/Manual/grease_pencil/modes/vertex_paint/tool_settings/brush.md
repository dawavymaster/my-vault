---
title: "Brush Settings"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modes/vertex_paint/tool_settings/brush.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/vertex_paint/tool_settings/brush.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/vertex_paint/tool_settings/brush.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Brush Settings

Section anchor. ^rst-bc5d3084c5da20c8

Painting needs paint brushes and Blender provides a Brush panel within the Toolbar
when in *Vertex Paint Mode*.

**Brush**
In the [Data-Block menu](../../../../interface/controls/templates/data_block.md#^rst-00f0f25bd9d2ab5a) you find predefined Brush presets.
And you can create your own custom presets as needed.

**Blend**
The blending mode used when applying the brush.

See [bpy.types.Brush.blend](../../../../sculpt_paint/brush/brush_settings.md#^rst-41316b081580f168) for more information.

**Size**
This option controls the diameter of the brush, measured in pixels.
**F** allows you to change the brush size interactively by
dragging the mouse and then **LMB** (the texture of the brush should be visible inside the circle).
Typing a number then enter while using **F** allows you to enter the size numerically.

**[icon omitted: stylus_pressure] (Size Pressure)**
Adjusts the brush size based on the stylus pressure when using a [Graphics Tablet](../../../../getting_started/configuration/hardware.md#^rst-a2c3c080c225cce7).

**Strength**
How powerful the brush is when applied.

**[icon omitted: stylus_pressure] (Strength Pressure)**
Adjusts the brush strength based on the stylus pressure when using a [Graphics Tablet](../../../../getting_started/configuration/hardware.md#^rst-a2c3c080c225cce7).

**Mode**
- :Stroke: Only paint over strokes.
- :Fill: Only paint over fill areas.
- :Stroke & Fill: Paint over strokes and fill areas.

**Cursor**
See the global brush settings for [Cursor](../../../../sculpt_paint/brush/cursor.md) settings.

Reference anchor: `grease-pencil-vertex-paint-brush-color`. ^rst-59a5d28c1bd2b371

## Color Picker

Section anchor. ^rst-878bedc2f79fec6c

The color of the brush. See [ui-color-picker](../../../../interface/controls/templates/color_picker.md#^rst-ad485eb3e51fe333).

**Note**
Note that Vertex Paint works in sRGB [space](../../../../glossary/index.md#^rst-cfa5ec2cb224adbe)
and the RGB representation of the same colors will be different between
the paint tools and the materials that are in linear space.

## Color Palette

Section anchor. ^rst-ca843f1fd9d21459

The active Color Palette. See [bpy.types.PaletteColor](../../../../interface/controls/templates/color_palette.md#^rst-c15a915e7e1d4381).

## Falloff

Section anchor. ^rst-e2fa6a455d53cbae

See the global brush settings for [Falloff](../../../../sculpt_paint/brush/falloff.md) settings.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/vertex_paint/tool_settings/brush.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modes/vertex_paint/tool_settings/brush.html)
