---
title: "Drawing Plane"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modes/draw/drawing_planes.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/drawing_planes.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/drawing_planes.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.GPencilSculptSettings.lock_axis`. ^rst-39f41471d3cd9935

# Drawing Plane

Section anchor. ^rst-7b318144a13b9903

**UI reference**
:Mode:      Draw Mode and Sculpt Mode
:Header:    **Drawing Plane**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_drawing-planes_selector.png).
> Figure option: :align: right
Drawing Planes pop-over.

The Drawing Planes selector helps to select the plane in which strokes are drawn.

To see which plane you are using when drawing strokes,
you can enable *Canvas* in [Viewport Overlays](../../../editors/3dview/display/overlays.md#^rst-f8d5785b7cabf5f1).
See [Viewport Display](../../../interface/controls/templates/curve.md) to know more about Canvas settings.

**Note**
The Drawing Plane only affects new strokes and does not affect existing strokes.

- :View: Strokes are drawn with the current 3D Viewport orientation.
- :Front (X-Z): Strokes are drawn on the plane determined by the XZ axes (front view).
- :Side (Y-Z): Strokes are drawn on the plane determined by the YZ axes (side view).
- :Top (X-Y): Strokes are drawn on the plane determined by the XY axes (top view).
- :Cursor: Strokes are drawn with the current 3D cursor orientation.

**Table: Stroke using different Drawing Planes with Canvas overlay activated. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_drawing-planes_front.png).
> Figure option: :width: 200px
Front.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_drawing-planes_side.png).
> Figure option: :width: 200px
Side.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_drawing-planes_top.png).
> Figure option: :width: 200px
Top.

**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_drawing-planes_view.png).
> Figure option: :width: 200px
View.

**Column 5:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_drawing-planes_cursor.png).
> Figure option: :width: 200px
Cursor.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/drawing_planes.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modes/draw/drawing_planes.html)
