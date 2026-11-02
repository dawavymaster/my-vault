---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/clip/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/clip/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/clip/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

**Source index terms:** Editors; Movie Clip Editor
# Introduction

Section anchor. ^rst-c6786ff71aeb56f1

The Movie Clip Editor is used for [tracking and masking](../../movie_clip/index.md) movies.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_clip_introduction_example.png).
Movie Clip Editor interface.

## Header

Section anchor. ^rst-bec8473147eed3dd

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/movie-clip_masking_introduction_header.png).
The Movie Clip Editor header in Mask mode.

### Mode

Section anchor. ^rst-a202e7e47a948aa8

**[Tracking](../../movie_clip/tracking/index.md)**
For placing markers in a video and tracking their movement.

**[Mask](../../movie_clip/masking/index.md)**
For creating and animating masks.

### View Type

Section anchor. ^rst-e354a845be7803a6

**[Clip](../../movie_clip/tracking/clip/index.md)**
The default view, for placing and tracking markers.
**[Graph](../../movie_clip/tracking/graph.md)**
Plots the movement speed of the markers on a graph.
**[Dope Sheet](../../movie_clip/tracking/dope_sheet.md)**
Shows an overview of marker keyframes on a timeline.

### View Menu

Section anchor. ^rst-332c34096574171f

**Toolbar **T****
Show or hide the tab panel on the left for creating and manipulating markers and masks.
**Sidebar **N****
Show or hide the [Sidebar](../../interface/window_system/regions.md#^rst-c22970fcbe61abc1).
**[Adjust Last Operation](../../interface/undo_redo.md#^rst-aef268894086f8e8)**
Display a pop-up panel to alter the properties of the last
completed operation.

----------

**Show Metadata**
Displays metadata encoded in the video, if available.

----------

**Frame All **Home****
Zooms and pans the view so that the whole video is visible.
**Frame Selected **NumpadPeriod****
Zooms and pans the view to focus on the selected items.
**Center View to Cursor **Mask Mode****
Pans the view so that the [2D Cursor](sidebar.md#^rst-91ff1522b0e72b0f) is in the center.
**Zoom**
Menu with convenient zoom levels and operations.
The zoom levels are calculated based on the images resolution compared to the screen resolution.

  - 12.5% (1:8) **Numpad8** zoom out to a factor of 12.5%.
  - 25% (1:4) **Numpad4** zoom out to a factor of 25%.
  - 50% (1:2) **Numpad2** zoom out to a factor of 50%.
  - 100% (1:1) **Numpad1** resets the zoom to 100%.
  - 200% (2:1) **Ctrl-Numpad2** zoom in to a factor of 200%.
  - 400% (4:1) **Ctrl-Numpad4** zoom in to a factor of 400%.
  - 800% (8:1) **Ctrl-Numpad8** zoom in to a factor of 800%.

**Zoom In/Out **Wheel****
Zooms the view in or out.
**Zoom to Fit **F****
Like *Frame All*, but uses as much space in the editor as possible.

----------

**Area**
Area controls. See the [user interface](../../interface/window_system/areas.md)
documentation for more information.

### Select Menu

Section anchor. ^rst-c46cb56b48274458

Menu for selecting [markers](../../movie_clip/tracking/clip/selecting.md)
and [masks](../../movie_clip/masking/selecting.md).

### Clip Menu

Section anchor. ^rst-8f33fd4f66e0b687

Menu for [loading movie clips and creating proxies](../../movie_clip/tracking/clip/editing/clip.md).

### Track Menu

Section anchor. ^rst-9ca2f60eb2a04459

Menu for performing [tracking](../../movie_clip/tracking/clip/editing/track.md) operations.

### Reconstruction Menu

Section anchor. ^rst-5342904ada8e4a2e

Menu for setting up the [reconstruction](../../movie_clip/tracking/clip/editing/reconstruction.md)
of 3D information from the tracked points in the 2D video.

### Add Menu

Section anchor. ^rst-b25ca8b72240610b

Use to add primitive mask shapes.

**Circle**
Adds a circle-shaped mask.
**Square**
Adds a square-shaped mask.

### Mask Menu

Section anchor. ^rst-3c2386800623b1db

Menu for operators used to [Edit](../../movie_clip/masking/editing.md) masks.

### Other

Section anchor. ^rst-8165d9d2463ab9b0

**Clip**
A [data-block menu](../../interface/controls/templates/data_block.md#^rst-00f0f25bd9d2ab5a) used for loading and selecting movies.
Both video files and image sequences can be used.
When a movie clip is loaded into the Clip editor, extra panels are displayed in the interface.

**Pivot Point**
See [Pivot Points](../3dview/controls/pivot_point/index.md).

**Proportional Editing **Mask Mode****
See [Proportional Editing](../3dview/controls/proportional_editing.md).

**Mask **Mask Mode****
A [data-block menu](../../interface/controls/templates/data_block.md#^rst-00f0f25bd9d2ab5a) for creating and selecting masks.

**Mask Display **Mask Mode****
See [Mask Display](display/mask_display.md).

Reference anchor: `bpy.types.SpaceClipEditor.lock_selection`. ^rst-193ff60ac08911d1

Reference anchor: `bpy.ops.clip.lock_selection_toggle`. ^rst-43f712b51a26967a

**Toggle Lock Selection **L****
Automatically pans the view to follow the selected markers,
so that they remain in the same location on screen during tracking and playback.

This option "locks the view onto the selection" and is not to be confused with the
[Lock](../../movie_clip/tracking/clip/sidebar/track/track.md#^rst-1d3255b2932d9e96) option in the Sidebar,
which instead prevents you from changing the active marker.

**Clip Display**
See [Clip Display](display/clip_display.md).

**Gizmos**
See [Viewport Gizmos](display/gizmo.md).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/clip/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/clip/introduction.html)
