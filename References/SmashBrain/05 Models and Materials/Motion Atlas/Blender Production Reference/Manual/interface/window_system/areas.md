---
title: "Areas"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/window_system/areas.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/window_system/areas.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/window_system/areas.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.Area`. ^rst-2d59cfa43567b064

Reference anchor: `bpy.types.AreaSpaces`. ^rst-888b6aeb7849d78f

Reference anchor: `bpy.ops.screen.actionzone`. ^rst-8afc17620f566ca3

# Areas

Section anchor. ^rst-2cadac59e827cf27

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_window-system_areas_borders.png).
> Figure option: :align: right
> Figure option: :width: 250px
> Figure option: :figwidth: 250px
Area boundaries are indicated by rounded corners (yellow highlights).

The Blender window is divided into a number of rectangles called Areas.
Areas reserve screen space for [Editors](../../editors/index.md), such as the
[3D Viewport](../../editors/3dview/introduction.md) or the
[Outliner](../../editors/outliner/introduction.md).
Each editor offers a specific piece of functionality.

Areas are grouped into [Workspaces](workspaces.md),
which are geared towards particular tasks (modeling, animating and so on).

**Note**
While some keyboard shortcuts in Blender are global (such as **Ctrl-S** for saving),
many depend on which editor the mouse cursor is hovering over.

As an example, say you just selected two objects in the Outliner and want to join them.
If you pressed the shortcut for this (**Ctrl-J**)
while the cursor is still in the Outliner, nothing would happen as the shortcut isn't valid there;
you first need to move your cursor to the 3D Viewport.

**Tip**
- The size of the border around areas can be adjusted in the
user preferences with [Border Width](../../editors/preferences/interface.md#^rst-62bf920ee9d3d238).
- Handles can be enabled to always remain visible, which can help with area management on touch-enabled
devices. See [bpy.types.PreferencesView.show_area_handle](../../editors/preferences/interface.md#^rst-5681bdefb7d060a4).

Reference anchor: `bpy.ops.screen.area_move`. ^rst-739fd066c61d434a

## Resizing

Section anchor. ^rst-86b7f2b525d26367

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_window-system_areas_resize.png).
> Figure option: :align: right
> Figure option: :width: 250px
> Figure option: :figwidth: 250px
Areas can be resized by dragging their borders with **LMB**.
Move the cursor over the border between two areas so that the cursor changes to
a double-headed arrow, then click and drag.

- Hold **Ctrl** to snap the size of areas to convenient sizes.
- Hold **Shift** to move nearby aligned borders together while resizing.

## Docking

Section anchor. ^rst-e8297014a9ac3010

Docking describes several ways a user can interactively manipulate the
size and location of areas along with splitting an area into new areas.

To start the interactive process, placing the mouse cursor
in an area corner will change the cursor to a cross (+).
Once the cursor is a cross, press and hold **LMB** to perform any of the following actions:

If you press **Esc** or **RMB** before releasing the mouse, the operation will be canceled.

Reference anchor: `bpy.ops.screen.area_join`. ^rst-c2f8d279d2aef8e9

### Joining

Section anchor. ^rst-1ed64a4595f3fa0a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_window-system_areas_join.png).
> Figure option: :align: right
> Figure option: :width: 250px
> Figure option: :figwidth: 250px
Properties is being joined to the Outliner.

Dragging from an area corner into the space of a second area will *join* two areas.
The areas that will be joined will be displayed brighter.

Reference anchor: `bpy.ops.screen.area_split`. ^rst-6374ec2d2e16ab5d

### Splitting

Section anchor. ^rst-b1ab9679b458a4ae

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_window-system_areas_split.png).
> Figure option: :align: right
> Figure option: :width: 250px
> Figure option: :figwidth: 250px
Splitting an area will create a new area.
Dragging from an area corner left/right will split the area vertically,
to split the area horizontally drag up/down.

You can split and join areas at once by dragging a split operation into a separate area.

Dragging an area into the middle of a second area will replace the second area with the first area.

Reference anchor: `bpy.ops.screen.area_options`. ^rst-8d3af4862afdaf5b

## Area Options

Section anchor. ^rst-eac3b05aac3350f5

**RMB** on the border opens the *Area Options*.

**Vertical/Horizontal Split**
Shows an indicator line that lets you select the area and position where to split.
**Tab** switches between vertical/horizontal.
**Join Up/Down/Left/Right**
Shows the join direction overlay.
**Swap Areas**
Swaps this area with the adjacent one.

Reference anchor: `bpy.ops.screen.area_swap`. ^rst-d859d9b247c2c1d1

## Swapping Contents

Section anchor. ^rst-27ef9c885c855e99

You can swap the contents of two areas by pressing **Ctrl-LMB**
on one of the corners of the initial area, dragging towards the target area,
and releasing the mouse there. The two areas do not need to be side-by-side,
though they must be inside the same window.

Reference anchor: `bpy.ops.screen.screen_full_area`. ^rst-41e713ec19c1e5e6

## Maximize Area

Section anchor. ^rst-dcbfc194bcfde17a

**UI reference**
:Menu:      **View → Area → Toggle Maximize Area**
:Shortcut:  **Ctrl-Spacebar**
Expands the editor area so it fills the whole window, keeping only the editor's menu bar and status bar visible.
This is useful for focusing on a single editor (e.g. 3D Viewport, Shader Editor) without changing your workspace
layout.

Unlike [Focus Mode](areas.md#^rst-ae764376a793bbd8), the editor's menu bar and
status bar remain visible.

To return to normal size, use the shortcut again or click the *Back to Previous* button in the Topbar.

Reference anchor: `bpy.ops.screen.back_to_previous`. ^rst-53f2c2676598f5c1

## Restore Area

Section anchor. ^rst-8e20fba77fcac8db

**UI reference**
:Menu:      **View → Area → Restore Area**
:Shortcut:  **Ctrl-Spacebar**
Returns the maximized area back to its original size and restores the previous screen layout.

Reference anchor: `focus-mode`. ^rst-ae764376a793bbd8

## Focus Mode

Section anchor. ^rst-b0873caa30ba599f

**UI reference**
:Menu:      **View → Area → Focus Mode**
:Shortcut:  **Ctrl-Alt-Spacebar**
Expands the editor area so it fills the entire window, hiding:

- The Topbar
- The Status Bar
- Secondary [regions](regions.md) (such as toolbars, sidebars, headers, etc.) of the
editor itself.

This mode gives the maximum possible screen space for the active editor.

To return to normal size, use the shortcut again or click the [icon omitted: fullscreen_exit]
icon in the top-right corner of the editor (visible only when hovering over the area).

Reference anchor: `bpy.ops.screen.area_dupli`. ^rst-937e71fae21cee4c

## Duplicate Area into New Window

Section anchor. ^rst-b7c6034178ab5fa7

**UI reference**
:Menu:      **View → Area → Duplicate Area into New Window**
Creates a new floating window containing a duplicate of the current editor area.
The new window is fully functional and part of the same Blender instance.

This is especially useful when working with multiple monitors.

**Tip**
You can also create a new window by holding **Shift-LMB** on an area corner
and dragging outward slightly.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/window_system/areas.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/window_system/areas.html)
