---
title: "Pen"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modes/edit/tools/pen.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/edit/tools/pen.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/edit/tools/pen.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `tool-grease-pencil-edit-pen`. ^rst-2d0f4620c606d8bf

# Pen

Section anchor. ^rst-7cb544828a1236d2

**UI reference**
:Mode:      Edit Mode
:Tool:      **Toolbar → Pen**
The Pen tool allows you to construct and edit Bézier curves.

## Usage

Section anchor. ^rst-d71dca37f3213340

**Extrude Point**
**LMB** click to add a new point connected to the currently selected point.
The new point will have [handle type](../../../../modeling/curves/structure.md#^rst-30ae0bc003289a6b) of *Vector*.
**Shift-LMB** click will add point as type *Auto*.
However, the handle type switches to *Align* when handles are moved (See *Move Point*).

**Delete Point**
**Ctrl-LMB** click on an existing point to delete it.

**Insert Point**
**Ctrl-LMB** click on a [Curve Segment](../../../../glossary/index.md#^rst-bc61be38e186230c) to insert a new control point between the two
adjacent control points. **Ctrl-LMB** click and drag to control the handles of the inserted points.

**Move Segment**
**LMB** drag on a segment in between two control points to adjust the handles, changing the shape of the
curve without affecting the location of any control points.

**Select Point**
**LMB** click to select a single point or handle at a time.

**Move Point**
**LMB** drag to move existing points or handles. With an endpoint of a stroke selected,
click and drag on empty space to *Extrude Point* and move the handle at the same time.

**Close Stroke**
Make the stroke [Cyclic](../../../../glossary/index.md#^rst-f37cddd4ad70bbaf) by clicking the endpoints.

**Cycle Handle Type**
Double **LMB** click on the control point to cycle through all handle types.

## Hotkeys

Section anchor. ^rst-345758522bbe7004

**Free-Align Toggle**
Hold **LeftCtrl** while dragging a handle to switch between `Free` and `Align` handle types.
Can be used to create sharp corners along the curve.

**Move Entire Point**
Hold **LeftAlt** while dragging a handle to move the entire point.

**Snap Handle Angle**
Hold **LeftShift** while dragging a handle to limit the movement of the handle to multiples 45 degrees,
so the handle can only be vertical, horizontal or diagonal.

## Tool Settings

Section anchor. ^rst-0777ad48a5f2db93

**Size**
Control the diameter of newly added strokes.
**Stroke Placement**
The [Stroke Placement](../../draw/stroke_placement.md) of newly added points.
**Drawing Plane**
The [Drawing Planes](../../draw/drawing_planes.md) of newly added points.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/edit/tools/pen.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modes/edit/tools/pen.html)
