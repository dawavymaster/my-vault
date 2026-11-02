---
title: "Stroke Placement"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modes/draw/stroke_placement.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/stroke_placement.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/stroke_placement.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ToolSettings.gpencil_stroke_placement_view3d`. ^rst-8a034f78715a5748

# Stroke Placement

Section anchor. ^rst-8b2b4909f28f9ebd

**UI reference**
:Mode:      Draw Mode
:Header:    **Stroke Placement**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_stroke-placement_selector.png).
> Figure option: :align: right
Stroke Placement pop-over.

The Stroke Placement selector helps to select the location in which strokes are drawn.

**Note**
The Stroke Placement selection only affects new strokes and does not affect the existing ones.

- :Origin: Strokes are placed at Grease Pencil object origin.
:3D Cursor: Strokes are placed at 3D cursor.
- :Surface: Strokes will stick on mesh surfaces.

Reference anchor: `bpy.types.ToolSettings.gpencil_surface_offset`. ^rst-495626d08a1d943d

**Offset**
Distance from the mesh surface to place the new strokes.

Reference anchor: `bpy.types.ToolSettings.use_gpencil_project_only_selected`. ^rst-c4dda545444b9f9b

**Project Onto Selected**
Only project the strokes onto selected objects.

**:Stroke:**
Strokes will stick on other strokes.

Reference anchor: `bpy.types.ToolSettings.gpencil_stroke_snap_mode`. ^rst-09f94163f5d23421

**Target**
**:All Points:**
All the points of the new stroke sticks to other strokes.
**:End Points:**
Only the start and end points of the new stroke sticks to other strokes.
**:First Point:**
Only the start point of the new stroke sticks to other strokes.

**Table: Stroke using different Stroke Placements. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_stroke-placement_origin.png).
> Figure option: :width: 200px
Origin.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_stroke-placement_3D-cursor.png).
> Figure option: :width: 200px
3D Cursor.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_stroke-placement_surface.png).
> Figure option: :width: 200px
Surface.

**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_stroke-placement_stroke.png).
> Figure option: :width: 200px
Stroke.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/stroke_placement.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modes/draw/stroke_placement.html)
