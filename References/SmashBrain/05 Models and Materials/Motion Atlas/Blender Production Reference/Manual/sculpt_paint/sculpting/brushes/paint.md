---
title: "Paint"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/brushes/paint.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/paint.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/paint.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Paint

Section anchor. ^rst-53fea7e9dad14148

**UI reference**
:Mode:      Sculpt Mode
:Brush:     **Sidebar → Tool → Brush Settings → Advanced → Brush Type**
Paints on the active color attribute.
Hold **Shift** to blur painted colors instead.

Color attribute's can be managed in the palette pop-over in the middle of the header.

**Note**
More information in the
[Painting Introduction](../introduction/painting.md).

## Brush Settings

Section anchor. ^rst-4ea22437e032d1d3

### General

Section anchor. ^rst-14dc71b369a021f0

**Strength**
This settings has a different effect on this brush.
Instead of defining the strength of each individual step in the stroke,
it determines the overall Opacity of the applied color.

Use the *Flow* setting instead for faster increasing of strength.

**Note**
More info at [sculpt-tool-settings-brush-settings-general](../../brush/brush_settings.md#^rst-f0f8d6600579aa33) brush settings
and on [sculpt-tool-settings-brush-settings-advanced](../../brush/brush_settings.md#^rst-31bebe4473bf7f9f) brush settings.

### Unique

Section anchor. ^rst-ec43180fb4846dab

Reference anchor: `bpy.types.Brush.flow`. ^rst-983dcb18d1669772

**Flow**
Amount of paint that is applied per stroke sample.
Used to create fast/slow accumulation effect.

Reference anchor: `bpy.types.Brush.wet_mix`. ^rst-1b15b63b938f1abf

**Wet Mix**
Amount of paint that is picked from the surface into the brush color.
Can achieve the effect of a wet canvas.

Reference anchor: `bpy.types.Brush.wet_persistence`. ^rst-68db4168845b6ff3

**Wet Persistence**
Amount of wet paint that stays in the brush after applying paint to the surface.

Reference anchor: `bpy.types.Brush.wet_paint_radius_factor`. ^rst-3e863c265ed90ac8

**Wet Paint Radius**
Ratio between the brush radius and the radius that is going to be used to sample the color to blend in wet paint.

Reference anchor: `bpy.types.Brush.density`. ^rst-40840fcec9a87e09

**Density**
Amount of random elements that are going to be affected by this brush.
Use this for a more detailed airbrush effect.
This works best on a high resolution.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/paint.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/brushes/paint.html)
