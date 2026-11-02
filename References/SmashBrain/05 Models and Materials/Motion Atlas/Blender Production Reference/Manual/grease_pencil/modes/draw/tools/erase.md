---
title: "Erase Tool"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modes/draw/tools/erase.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/tools/erase.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/tools/erase.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `tool-grease-pencil-draw-erase`. ^rst-d3fad02a29f53f7b

# Erase Tool

Section anchor. ^rst-fea2e147a98e26aa

**UI reference**
:Mode:      Draw Mode
:Tool:      **Toolbar → Brush**
The Erase tool erases already drawn strokes.

The Erase tool uses any of the Grease Pencil *Erase* draw mode brushes.
Activating a brush from an asset shelf or brush selector will also activate this tool for convenience.

## Tool Settings

Section anchor. ^rst-43feb1087c09a116

### Brush Asset

Section anchor. ^rst-3c1e328513eae779

The asset selector can be used to open a pop-up asset browser to select the active brush asset for the tool.

See [brush-management-utility-operators](../../../../sculpt_paint/brush/brush_management.md#^rst-358d734c4489d0f8) for more information.

### Brush Settings

Section anchor. ^rst-83ccadf8e34c4d3e

**Size**
The diameter of the brush in pixels.

**F** allows you to change the brush size interactively by dragging the pointer or
by typing a number then confirm.

**[icon omitted: stylus_pressure] (Size Pressure)**
Adjusts the brush size based on the stylus pressure when using a [Graphics Tablet](../../../../getting_started/configuration/hardware.md#^rst-a2c3c080c225cce7).

**Strength**
Control how much effect the eraser has on the stroke transparency (alpha).

You can change the brush strength interactively by pressing **Shift-F**
in the 3D Viewport and then moving the pointer and then **LMB**.
You can also enter the size numerically.

**[icon omitted: stylus_pressure] (Strength Pressure)**
Adjusts the strength based on the stylus pressure when using a [Graphics Tablet](../../../../getting_started/configuration/hardware.md#^rst-a2c3c080c225cce7).

Reference anchor: `bpy.types.BrushGpencilSettings.eraser_mode`. ^rst-634eb8dcbbe9b960

**Mode**
Determines how the erase tool behaves.

**:Dissolve:**
To simulate a raster type eraser, this eraser type
affects the strength and thickness of the strokes before actually delete a point.
- :Point: Delete one point at a time.
- :Stroke: Delete an entire stroke.

#### Cursor

Section anchor. ^rst-3d792cdfbc5790bf

The cursor can be disabled by toggling the checkbox in the *Cursor* pop-over menu.

## Usage

Section anchor. ^rst-0633576e5bfcd613

### Selecting a Brush

Section anchor. ^rst-06062f9ab87807f8

In the Tool Settings select the brush to use with the tool.
The Erase tool uses [Erase Brush](../brushes/index.md#^rst-ccc747f3c03a06c6) types (soft, point and stroke).

### Dissolve Erasing

Section anchor. ^rst-1091f54abef8606f

- Select an erase brush of type Soft/Hard.
- Adjust brush settings.
- Click and hold **LMB** or use the **Pen** tip to delete strokes on the viewport.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_erase_soft-01.png).
> Figure option: :width: 200px
Original drawing.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_erase_soft-02.png).
> Figure option: :width: 200px
The eraser affect the transparency of the strokes.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_erase_soft-03.png).
> Figure option: :width: 200px
Final result.

### Point Erasing

Section anchor. ^rst-7f104828b9b92fec

- Select an erase brush of type Point.
- Adjust brush settings.
- Click and hold **LMB** or use the **Pen** tip to delete strokes on the viewport.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_erase_point-01.png).
> Figure option: :width: 200px
Original drawing.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_erase_point-02.png).
> Figure option: :width: 200px
The eraser delete one point at a time.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_erase_point-03.png).
> Figure option: :width: 200px
Final result.

### Stroke Erasing

Section anchor. ^rst-46234795ff4b0db2

- Select an erase brush of type Stroke.
- Adjust brush settings.
- Click and hold **LMB** or use the **Pen** tip to delete strokes on the viewport.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_erase_stroke-01.png).
> Figure option: :width: 200px
Original drawing.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_erase_stroke-02.png).
> Figure option: :width: 200px
The eraser delete one stroke at a time.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_erase_stroke-03.png).
> Figure option: :width: 200px
Final result.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/tools/erase.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modes/draw/tools/erase.html)
