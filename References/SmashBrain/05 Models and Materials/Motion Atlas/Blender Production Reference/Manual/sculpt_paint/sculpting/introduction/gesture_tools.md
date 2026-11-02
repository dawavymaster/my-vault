---
title: "Gesture Tools"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/introduction/gesture_tools.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/introduction/gesture_tools.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/introduction/gesture_tools.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Gesture Tools

Section anchor. ^rst-8036ccb871a0da53

Separate from brushes and filters, Sculpt mode also has a set of tools that perform actions to a drawn
selection area. These tools are similar to the selection tools (e.g. [box selection](../../../interface/selecting.md#^rst-f42d4cf6d347da01)
and [lasso selection](../../../interface/selecting.md#^rst-068bcebe14fcaa6f) in other areas of Blender).

These tools do not provide a selection of elements that are then modified, they directly modify the underlying
mesh.

Reference anchor: `gesture-tool-box`. ^rst-6cc32754e5a6837d

## Box Gestures

Section anchor. ^rst-de9b88eb5a1dd680

Dragging creates a rectangular area defined by where **LMB** was pressed and where **LMB** is released.

### Controls

Section anchor. ^rst-bf3dd129891b277d

**Move **Spacebar****
Hold to reposition the selection area.

Reference anchor: `gesture-tool-lasso`. ^rst-37b4bdc4d24a6844

## Lasso Gestures

Section anchor. ^rst-6cedb2b79bc8fb49

Dragging creates a freeform area that follows the cursor defined by where **LMB** was pressed and where **LMB**
is released.

### Controls

Section anchor. ^rst-f0b060ee7b859350

**Move **Spacebar****
Hold to reposition the selection area.

### Tool Settings

Section anchor. ^rst-eb76ee6146f3eece

**Stabilize Stroke**
Helps to reduce jitter of the strokes while drawing by delaying and correcting the location of points.

**Radius**
Minimum distance from the last point before the stroke continues.
**Factor**
A smooth factor, where higher values result in smoother strokes
but the drawing sensation feels as if you were pulling the stroke.

Reference anchor: `gesture-tool-line`. ^rst-4559df84ae8ee654

## Line Gestures

Section anchor. ^rst-bcc93af7b7b556b7

Dragging creates a line. The resulting action acts upon everything on the highlighted side of the line. The area acted
upon is extended in both directions of the viewport.

### Controls

Section anchor. ^rst-e2a3cfbc9bde9a04

**Flip **F****
Toggles the side of the line that the tool affects.
**Snap **Ctrl****
Hold to constrain the rotation of the line to user-specified intervals. Defaults to 5 degree increments,
customizable via the Snapping menu indicated by the magnet icon in the header.
**Move **Spacebar****
Hold to reposition the line.

### Tool Settings

Section anchor. ^rst-28ab23a0ff5592ee

**Limit to Segment**
The affected area will not extend the length of the drawn line.
This helps defining a smaller area instead of extending the line infinitely long.

Reference anchor: `gesture-tool-polyline`. ^rst-4599857eed675784

## Polyline Gestures

Section anchor. ^rst-95fc455635a37c8f

Clicking places a point in the viewport. Each time **LMB** is pressed, a new point of the polygon is created.
Pressing **LMB** on the starting point, pressing **LMB** twice,
or pressing **Return** closes the selection area.

### Controls

Section anchor. ^rst-6f3d4df62526f4c6

**Move **Spacebar****
Hold to reposition the selection area.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/introduction/gesture_tools.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/introduction/gesture_tools.html)
