---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modes/draw/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Introduction

Section anchor. ^rst-f9f3ac60d58e51b9

Draw Mode is the mode in Grease Pencil that allows you to draw in the 3D Viewport.
This mode is actually the only one in which new strokes can be created.

Already made strokes can not be selected in Draw Mode, for editing strokes you must use
the [Edit Mode](../edit/introduction.md) or
[Sculpt Mode](../sculpting/introduction.md).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_introduction_mode-selector.png).
3D Viewport Mode selector: Draw Mode.

Draw Mode is selected with the *Mode* menu in the 3D Viewport header.
Once Draw Mode is activated, the Toolbar of the 3D Viewport will change to Draw Mode specific panels.
Also a circle with the same color as the active material will appear and
follow the location of the cursor in the 3D Viewport.

To create new strokes you have to select one of the drawing tools in the Toolbar.
The most common one is the [Draw tool](tools.md)
for free-hand drawings but there are many other tools for drawing, filling areas and erasing strokes.
There are also some tools to create primitives shapes like lines, arcs, curves, boxes and circles.

See [Toolbar](tools.md) for more details.

## Strokes Location & Orientation Controls

Section anchor. ^rst-fb3a208c70dabbe9

Drawing in a 3D space is not the same as drawing on a flat canvas.
When drawing with Grease Pencil you have to define
the location and orientation of the new strokes in the 3D space.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_introduction_header-stroke-controls.png).
3D Viewport header Controls for strokes.

### Stroke Placement

Section anchor. ^rst-db649cdf98d33d23

The Stroke Placement selector defines the new strokes location in 3D space.

See [Stroke Placement](stroke_placement.md) for more information.

### Drawing Planes

Section anchor. ^rst-56e70af9f30ae97e

The Drawing Planes selector defines the plane (orientation) to which the new strokes will be restricted.

See [Drawing Planes](drawing_planes.md) for more information.

## Drawing Options

Section anchor. ^rst-b294259a20cc23dc

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_introduction_drawing-options.png).
General drawing options.

**Multiframe**
Allows to draw on several frames at the same time.

See [Multiframe](../../multiframe.md) for more information.

Reference anchor: `bpy.types.ToolSettings.use_gpencil_draw_additive`. ^rst-3e90de624c4ecb30

**Additive Drawing**
When creating new frames adding strokes with drawing tools,
the strokes from the previous/active frame are include as a basis for the new one.
When erasing existing strokes using Additive Drawing a new keyframe will be added.

Reference anchor: `bpy.types.ToolSettings.use_gpencil_automerge_strokes`. ^rst-1c984d641cfaa1d8

**AutoMerge**
Joins new strokes with the beginning or end of previously drawn strokes in the active layer.

Reference anchor: `bpy.types.ToolSettings.use_gpencil_weight_data_add`. ^rst-ec92ba5046a4ed0d

**Add Weight Data**
When enabled, weight data is added to new strokes according to the current vertex group and weight.
If there is no vertex group selected, no weight data is added.

Useful for example in cut-out animation for adding new drawing
on the same vertex group without the need to creating it afterwards.

See [Weight Paint Mode](../weight_paint/introduction.md) for more information.

Reference anchor: `bpy.types.ToolSettings.use_gpencil_draw_onback`. ^rst-90f3a5fb1bc12ee7

**Draw on Back**
When enabled, new strokes are drawn below all strokes in the layer.
For example when you want to paint with a fill material below line strokes on a character and
they are on the same layer.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modes/draw/introduction.html)
