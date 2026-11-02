---
title: "Selecting Tracks"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: movie_clip/tracking/clip/selecting.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/selecting.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/selecting.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Selecting Tracks

Section anchor. ^rst-a2959894db4af187

Reference anchor: `bpy.ops.clip.select_all`. ^rst-236e467f4aba4990

**All **A****
Selects all items.

**None **Alt-A****
Deselects all items.

**Inverse **Ctrl-I****
Selects non-selected items and deselects existing selection.

Reference anchor: `bpy.ops.clip.select_box`. ^rst-a42c54fd40944b14

## Box Select

Section anchor. ^rst-26aa1ca103173c13

**UI reference**
:Mode:      All modes
:Menu:      **Select → Box Select**
:Shortcut:  **B**
See [tool-select-box](../../../interface/selecting.md#^rst-f42d4cf6d347da01).

Reference anchor: `bpy.ops.clip.select_circle`. ^rst-d77fab1cc0ca07d1

## Circle Select

Section anchor. ^rst-594a9efeff0c9d28

**UI reference**
:Mode:      All modes
:Menu:      **Select → Circle Select**
:Shortcut:  **C**
See [tool-select-circle](../../../interface/selecting.md#^rst-d9e1d5be3d69e6f7).

Reference anchor: `bpy.ops.clip.select_lasso`. ^rst-083796815c861f87

## Lasso Select

Section anchor. ^rst-0cee3b75c6077f70

**UI reference**
:Mode:      All modes
:Menu:      **Select → Lasso Select**
:Shortcut:  **Ctrl-Alt-RMB**
See [tool-select-lasso](../../../interface/selecting.md#^rst-068bcebe14fcaa6f).

Reference anchor: `bpy.ops.clip.select_grouped`. ^rst-0661c6dda9205c23

## Select Grouped

Section anchor. ^rst-f271003d36f412ec

**UI reference**
:Mode:      All modes
:Menu:      **Select → Select Grouped**
:Shortcut:  **Shift-G**
Select all tracks from specified group.

**Action**
The group of tracks to select.

- :Keyframed Tracks: Select all keyframed tracks.
- :Estimated Tracks: Select all estimated tracks.
- :Tracked Tracks: Select all tracked tracks.
- :Locked Tracks: Select all locked tracks.
- :Disabled Tracks: Select all disabled tracks.
- :Track with Same Color: Select all tracks with same color as active track.
- :Failed Tracks: Select all tracks which failed to be reconstructed.

Reference anchor: `bpy.ops.clip.stabilize_2d_select`. ^rst-a28baf07fa47b4e6

## Select Stabilization Tracks

Section anchor. ^rst-6fbb6927b1076452

**UI reference**
:Mode:      Tracking mode
:Menu:      **Select → Select Stabilization Tracks**
Select tracks which are used for translation stabilization.

Reference anchor: `bpy.ops.clip.stabilize_2d_rotation_select`. ^rst-729cd640864d8e1a

## Select Stabilization Rotation Tracks

Section anchor. ^rst-a1a4b46fb775392c

**UI reference**
:Mode:      Tracking mode
:Menu:      **Select → Select Stabilization Rotation Tracks**
Select tracks which are used for rotation stabilization.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/selecting.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/movie_clip/tracking/clip/selecting.html)
