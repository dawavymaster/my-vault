---
title: "Cursor"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/brush/cursor.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/brush/cursor.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/brush/cursor.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `sculpt-paint-brush-display`. ^rst-ea8a2cf62482fa2f

Reference anchor: `bpy.types.Paint.show_brush`. ^rst-63b4cc6aba4e81b6

# Cursor

Section anchor. ^rst-a64ec04105b9965b

**UI reference**
:Mode:      All Paint Modes
:Header:    **Tool Settings → Brush Settings → Cursor**
:Panel:     **Sidebar → Tool → Brush Settings → Cursor**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_brush_cursor_panel.png).
> Figure option: :align: right
> Figure option: :width: 400px
Cursor options.

While painting or sculpting a special cursor is shown to display information about the active brush.
The cursor is shown as a circle in the 3D Viewport, the radius of the circle matches the size of the brush.

The cursor can be disabled by toggling the checkbox in the panel's header.

Reference anchor: `bpy.types.Brush.cursor_color_add`. ^rst-082c058e7c3aaa42

**Cursor Color**
Set the color of the brush ring while performing an add/positive stroke.

Reference anchor: `bpy.types.Brush.cursor_color_subtract`. ^rst-01cab69113f31a70

**Inverse Color**
In some paint/sculpt modes the brush can be negative and subtract information from the paint target;
these brushes can be given a separate color.

Reference anchor: `bpy.types.Brush.cursor_overlay_alpha`. ^rst-7364f3d9ab956f9f

Reference anchor: `bpy.types.Brush.use_cursor_overlay`. ^rst-34a44c321e297ea0

Reference anchor: `bpy.types.Brush.texture_overlay_alpha`. ^rst-d7994c590cca5c1f

Reference anchor: `bpy.types.Brush.use_primary_overlay`. ^rst-99f28d40bb94378e

**Opacity Options**
Depending on the paint or sculpt mode different overlays are shown within the cursor
to give information on how the brush is textured.
This is most commonly used to show the brush falloff with a gradient from the circle center to the perimeter.

**Alpha**
You can change the amount of transparency used
when showing the texture using the slider.
**[icon omitted: brush_data] Override Overlay**
Allows you to turn off the viewport overlay during strokes.
**[icon omitted: hide_on] / [icon omitted: hide_off] Use Cursor Overlay**
Toggles whether to show or hide the given brush texture overlay.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/brush/cursor.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/brush/cursor.html)
