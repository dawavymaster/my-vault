---
title: "Color Palette"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/controls/templates/color_palette.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/templates/color_palette.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/templates/color_palette.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.ops.palette`. ^rst-9468d6e7f3aae3d0

Reference anchor: `bpy.types.PaletteColor`. ^rst-c15a915e7e1d4381

# Color Palette

Section anchor. ^rst-138b8346d97ad58a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_templates_color-palette_ui.png).
> Figure option: :align: right
Color Palette.

Color Palettes are a way of storing a brush's color so that it can be used at a later time.
This is useful when working with several colors at once.

**Palette**
A [ui-data-block](data_block.md#^rst-00f0f25bd9d2ab5a) to select a palette.

**[icon omitted: add] (New Palette Color)**
Adds the current brush's primary *Color* to the palette.

**[icon omitted: remove] (Delete Palette Color)**
Removes the currently selected color from the palette.

**[icon omitted: tria_up]/[icon omitted: tria_down] (Move Palette Color)**
Moves the selected color up/down one position.

**[icon omitted: sortsize] (Sort By)**
Sort Colors by Hue, Saturation, Value, Luminance.

Reference anchor: `bpy.types.PaletteColor.color`. ^rst-05b6934e1879f9ea

**Color List**
Each color that belongs to the palette is presented in a list.
Clicking on a color will change the brush's primary *Color* to that color.

## Shortcuts

Section anchor. ^rst-9e06809f1f2b5aca

- **Ctrl-LMB** open the color picker to change color. See [ui-color-picker](color_picker.md#^rst-ad485eb3e51fe333).
- **Backspace** reset the value.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/templates/color_palette.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/controls/templates/color_palette.html)
