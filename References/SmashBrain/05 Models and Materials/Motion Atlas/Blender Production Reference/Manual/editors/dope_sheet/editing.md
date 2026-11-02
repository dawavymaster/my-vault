---
title: "Editing Dopesheet Data"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/dope_sheet/editing.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/dope_sheet/editing.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/dope_sheet/editing.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Editing Dopesheet Data

Section anchor. ^rst-c137798867c785b2

Reference anchor: `dopesheet-select-menu`. ^rst-e68aba088f68bde1

Reference anchor: `bpy.ops.action.select`. ^rst-1c930e4ef5bc7c96

## Select Menu

Section anchor. ^rst-cc7e1006d9dd7ef2

**See also**
[Selecting](../../interface/selecting.md).
Reference anchor: `bpy.ops.action.select_all`. ^rst-1c2b1d6ace1af2dc

**All **A****
Selects all keyframes.
**None **Alt-A****
Deselects all keyframes.
**Invert **Ctrl-I****
Inverts the selection.

----------

**[Box Select](../../interface/selecting.md#^rst-a9dcca8b5079732f) **B****
Lets you drag a box and selects the keyframes inside it.
**Box Select (Axis Range) **Alt-B****
Lets you drag a box and selects the keyframes inside the corresponding time range,
even if they're above or below the box.
**[Circle Select](../../interface/selecting.md#^rst-620302cd33112670) **C****
Displays a circle around the cursor, which you can drag over keyframes to select them.
**[Lasso Select](../../interface/selecting.md#^rst-d71409a5838f4312) **Ctrl-RMB****
Lets you draw a freehand shape and selects the keyframes inside it.

----------

Reference anchor: `bpy.ops.action.select_more`. ^rst-118009a5378eca8e

Reference anchor: `bpy.ops.action.select_less`. ^rst-2a72ea09bd6c9acd

**More **Ctrl-NumpadPlus****
Expand the selection to include the neighbors (in time) of the currently selected keys.
**Less **Ctrl-NumpadMinus****
Deselect keyframes with fewer than two selected neighbors.

----------

Reference anchor: `bpy.ops.action.select_linked`. ^rst-797d942ff86c81e6

**Select Linked **L****
Select keys that are on the same channel as a key that's already selected.

Reference anchor: `bpy.ops.action.select_by_type`. ^rst-a490ad582a8a947d

**Select by Type**
Selects all keyframes that share the same [Keyframe Type](../../animation/keyframes/introduction.md#^rst-5e9050e08f13ade5)
as the currently selected keyframes.

This is useful for isolating or editing specific categories of keyframes,
such as breakdowns, extremes, or moving holds, across the current animation data.

----------

Reference anchor: `bpy.ops.action.select_column`. ^rst-e19abfa14675ff62

**Columns on Selected Keys **K****
Selects keys that are on the same frame as a key that's already selected.
**Column on Current Frame **Ctrl-K****
Selects all the keys that are on the current frame.
**Columns on Selected Markers **Shift-K****
Selects keys that are on the same frame as a selected marker.
**Between Selected Markers **Alt-K****
Selects keys that lie between the leftmost and rightmost selected markers.

----------

Reference anchor: `bpy.ops.action.select_leftright`. ^rst-57e1c2094a9396d7

**Before Current Frame **[****
Select the keys that lie before (or on) the current frame.
You can also click **Shift-Ctrl-LMB** anywhere to the left of the Playhead.
**After Current Frame **]****
Select the keys that lie after (or on) the current frame.
You can also click **Shift-Ctrl-LMB** anywhere to the right of the Playhead.

Reference anchor: `dopesheet-marker-menu`. ^rst-5b6e53c8ea40ea51

## Marker Menu

Section anchor. ^rst-51e568ce3cab4cd6

[Markers](../../animation/markers.md) are used to denote frames with key points or significant events
within an animation. Like with most animation editors, they're shown at the bottom.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_introduction_markers.png).
Markers in animation editor.

There are some options that are exclusive to the Dope Sheet editor:

**Sync Markers**
Whether to also move the selected markers when moving the selected keyframes.
**Show Pose Markers **Action Editor****
Instead of showing the global scene markers, show the local pose markers (which only exist inside the action).
While this option is active, the *Add Marker* menu item will also create pose markers instead of scene markers.
**Convert to Pose Markers **Action Editor****
Converts timeline markers into pose markers associated with the active Action.
The original timeline markers are removed during conversion.

See [Convert to Pose Markers](../../animation/markers.md#^rst-1b5b36a4d6460d45) for more information.

For information about the other marker tools, see [Editing Markers](../../animation/markers.md#^rst-21f37988cb6c613a).

## Channel Menu

Section anchor. ^rst-d00c1992e80d4661

See [Graph Editor Channels](../graph_editor/channels/editing.md).

Reference anchor: `dopesheet-key-menu`. ^rst-22969e7e4716bbe3

## Key Menu

Section anchor. ^rst-57bf73c1e8715e16

Most items in this menu are documented on the Graph Editor's [Editing F-Curves](../graph_editor/fcurves/editing.md) page.
One important difference is that scaling keyframes in the Dope Sheet Editor only moves them along the time axis
(with the Playhead serving as the pivot point); it doesn't change their values.

The Dope Sheet editor has the following additional menu items:

**Slide **Shift-T****
Lets you stretch one set of keyframes across time while compressing an adjacent set to compensate,
leaving the combined duration the same.

To use this operator, first select a range of three or more keyframes, then place the mouse cursor
somewhere in the middle and press **Shift-T**. The range will be temporarily split in two
at the location of the cursor, indicated by a dashed vertical line.
If you now move the mouse, the two halves of the range will change in length,
and the keyframes within them will move accordingly. Click **LMB** to confirm or **RMB** to cancel.

**Keyframe Type **R****
Sets the [type](../../animation/keyframes/introduction.md#^rst-5e9050e08f13ade5) of the selected keyframes.

## Snap

Section anchor. ^rst-835bc94293799923

The toggle button enables/disables automatic keyframe snapping.
The dropdown button shows a popover with the following options:

**Snap To**
Type of element to snap to.

- :Frame: Snap to full frames.
- :Second: Snap to seconds.
- :Nearest Marker: Snap to the nearest [Marker](../../animation/markers.md).

**Absolute Time Snap**
When disabled, keyframes will move in increments of *Snap To*.
For example, if you selected *Second* and have a keyframe that's currently on
0:06+5, dragging it to the right will snap it to 0:07+5. Its time
increases by a second, and its subsecond offset of 5 frames remains the same.

When enabled, keyframes will snap to multiples of *Snap To*.
Taking the above example, the keyframe would snap to 0:07+0,
removing the subsecond offset.

## Proportional Editing

Section anchor. ^rst-76fed24d3d67a0ce

See [Proportional Editing](../3dview/controls/proportional_editing.md).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/dope_sheet/editing.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/dope_sheet/editing.html)
