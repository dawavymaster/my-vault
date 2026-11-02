---
title: "Eyedropper"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modes/draw/tools/eyedropper.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/tools/eyedropper.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/tools/eyedropper.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `tool-grease-pencil-draw-eyedropper`. ^rst-750423da33cdc46e

# Eyedropper

Section anchor. ^rst-f633361d0a4be0dc

**UI reference**
:Mode:      Draw Mode
:Tool:      **Toolbar → Eyedropper**
The Eyedropper tool is used to create materials or palette color based on sampled colors in the 3D Viewport.

## Tool Settings

Section anchor. ^rst-c629453816c1ead8

Reference anchor: `bpy.ops.ui.eyedropper_grease_pencil_color`. ^rst-cd902482fbfb36cb

**:Material:**
Create a new material with the Stroke Base Color to be the sampled color.

**Material Mode**
The color transformation will be applied on the stroke and/or the fill color.

- :Stroke: Only paint over strokes.
- :Fill: Only paint over fill areas.
- :Both: Paint over strokes and fill areas
- :Palette: Add a new color to the color palette based on the sampled color.
- :Brush: Sets the brush color to the sampled color.

## Usage

Section anchor. ^rst-1c480889bbca7bf8

- **LMB** Create a stroke material.
- **Shift-LMB** Create a fill material.
- **Shift-Ctrl-LMB** Create both a stroke and fill material.
- Holding **LMB** and dragging accumulates the average color under the mouse cursor.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/tools/eyedropper.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modes/draw/tools/eyedropper.html)
