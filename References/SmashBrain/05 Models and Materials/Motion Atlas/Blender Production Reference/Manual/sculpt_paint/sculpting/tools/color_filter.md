---
title: "Color Filter"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/tools/color_filter.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/tools/color_filter.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/tools/color_filter.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Color Filter

Section anchor. ^rst-94c41cd8ae4b9a24

**UI reference**
:Mode:      Sculpt Mode
:Tool:      **Toolbar → Color Filter**
Apply color corrections or effects on the active color attribute
on all vertices in the mesh at the same time.

For the *Fill* filter type, the color is taken from the active brush
or the unified paint color, depending on the current settings.

## Usage

Section anchor. ^rst-2a9908a8c72a97a0

- **LMB**: Applies a fill using the current color and tool strength.
- **LMB**-drag: Adjusts the effect strength interactively (drag left/right).
- **Ctrl-LMB**: Uses the secondary color for filling.
- **Ctrl-X**: Applies a full-strength fill using the current color.

### Tool Settings

Section anchor. ^rst-7ae37a5a7d9812b4

**Filter Type**
- :Fill: Fills in a single color.
- :Hue: Shifts the Hue of each color.
- :Saturation: Increases or decreases the saturation.
- :Value: Increases or decreases the values.
- :Brightness: Increases or decreases the brightness.
- :Contrast: Increases or decreases the contrast.
- :Smooth: Blurs or sharpens the colors.
- :Red: Increases or decreases the red channel.
- :Green: Increases or decreases the green channel.
- :Blue: Increases or decreases the blue channel.

**Fill Color**
Set a color that will be used for the fill filter type.

**Strength**
The amount of effect the filter has on the color attribute.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/tools/color_filter.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/tools/color_filter.html)
