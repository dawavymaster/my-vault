---
title: "Brush Tool"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modes/draw/tools/brush.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/tools/brush.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/tools/brush.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Brush Tool

Section anchor. ^rst-506f24e752d906f5

**UI reference**
:Mode:      Draw Mode
:Tool:      **Toolbar → Brush**
Tool to free form draw Grease Pencil strokes using any of the *Draw* type brushes.

**Tip**
Activating a brush asset from an asset shelf or brush selector will also activate this tool for convenience.

## Tool Settings

Section anchor. ^rst-e2dad2dd8a7b6aed

### Brush Asset

Section anchor. ^rst-ced88ba85ac73db0

Picks the brush asset used by the tool.

See [Brush Asset](../tool_settings/brushes.md) for more information.

See [Draw Brushes](../brushes/draw.md) for a detailed list of all draw brushes and their options.

### Brush Settings

Section anchor. ^rst-b40e42e1efea977b

Parameters to control to look of the stroke.

See [Draw Brushes](../brushes/draw.md) for details.

### Eraser

Section anchor. ^rst-8a5d53b2473e5f31

Reference anchor: `bpy.types.Paint.eraser_brush`. ^rst-5ab8d453023ba721

**Default Eraser Brush**
Select a brush to use as eraser for quickly alternating with the main brush using
**Ctrl-LMB**.

### Color

Section anchor. ^rst-572bd6b45f491100

Settings to determine the color of strokes.

See [Color](../tool_settings/color.md)

## Usage

Section anchor. ^rst-25c9832b1db68ebf

### Selecting a Brush and Material

Section anchor. ^rst-18371c5955982ffb

In the Tool Settings select the brush, material and color type to use with the tool.
The Draw tool uses *Draw Brush* types.
See [grease-pencil-draw-common-options](../brushes/draw.md#^rst-1305a35d4fff29ef) for more information.

### Free-hand Drawing

Section anchor. ^rst-5724de1550031103

Click and hold **LMB** or use the pen tip to make free-hand drawing on the viewport.

**Table: Drawing free-hand strokes. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_draw_free-hand-01.png).
> Figure option: :width: 200px
**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_draw_free-hand-02.png).
> Figure option: :width: 200px
**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_draw_free-hand-03.png).
> Figure option: :width: 200px
### Stabilize Stroke

Section anchor. ^rst-a2c80dba45e486b5

**Shift-LMB** toggle the use of [Stabilize Stroke](../brushes/draw.md#^rst-b457b8db5aa7e400)
on the brush to have more control while drawing and get smoother lines.

**Table: Drawing strokes using *Stabilize Stroke*. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_draw_stabilizer-01.png).
**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_draw_stabilizer-02.png).
**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_draw_stabilizer-03.png).
### Straight Lines

Section anchor. ^rst-c4a8c5f238a06c93

**Alt-LMB** Constrains the drawing of the strokes to horizontal or vertical straight lines.

### Switching to the Erase Tool

Section anchor. ^rst-4e2b578ffba83a8f

**Ctrl-LMB** changes temporally to the active Erase tool.
See [Erase Tool](erase.md) for more information.

You can also use **B** to delete all the points in the selected drawing area.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/tools/brush.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modes/draw/tools/brush.html)
