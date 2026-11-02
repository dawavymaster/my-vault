---
title: "Navigating"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/image/navigating.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/image/navigating.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/image/navigating.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Navigating

Section anchor. ^rst-30254eb63e3699c9

Panning can be done by dragging with **MMB**.

Zooming can be done using **Wheel** or **NumpadPlus**/**NumpadMinus**.

Reference anchor: `editors-image-navigate-gizmos`. ^rst-18b316064d99fc56

## Gizmos

Section anchor. ^rst-aacd32b9a1c9f4a5

At the top of the Image Editor, next to the Sidebar region, navigation gizmos are available.
These provide on-screen controls for panning and zooming the view, which can be useful when
a mouse wheel is not available or when working on touch-based or pen-based devices.

The pan gizmo allows dragging the view in any direction, while the zoom gizmo adjusts the
view scale interactively.

When using the zoom gizmo, the current zoom level is displayed as a percentage, providing
immediate feedback about the scale of the image.

Holding **Shift** while dragging the zoom gizmo enables more precise control.
Holding **Ctrl** snaps the zoom level to 10% increments, allowing consistent and
predictable adjustments.

## View Menu

Section anchor. ^rst-04d832798db52cdc

Reference anchor: `bpy.types.SpaceImageEditor.show_region`. ^rst-220b740da884b014

**Toolbar **T****
Show or hide the [Toolbar](../../interface/tool_system.md#^rst-355662d27dcee9e0).
**Sidebar **N****
Show or hide the [Sidebar](../../interface/window_system/regions.md#^rst-c22970fcbe61abc1).
**Tool Settings**
Show or hide the settings for the currently selected tool.
**Asset Shelf**
Toggle the visibility of the [ui-region-asset_shelf](../../interface/window_system/regions.md#^rst-4ae633f2a64f9d9e).
**Adjust Last Operation**
Displays a pop-up panel to alter properties of the last
completed operation. See [bpy.ops.screen.redo_last](../../interface/undo_redo.md#^rst-aef268894086f8e8).

**Update Automatically**
Instantly update any other editors that are affected by changes in this Image Editor.
When disabled, the other editors may display outdated information until they're manually refreshed
(e.g. by orbiting for the 3D Viewport).
**Show Metadata**
Displays metadata about the selected Render Result. See the Output tab's
[Metadata](../../render/output/properties/metadata.md) panel to change what metadata to include.

Reference anchor: `bpy.ops.image.view_zoom_ratio`. ^rst-88cbdcf093866be9

**Zoom**
Menu with convenient zoom levels and operations.
The zoom levels are calculated based on the images resolution compared to the screen resolution.

  - 12.5% (1:8) **Numpad8** zoom out to a factor of 12.5%.
  - 25% (1:4) **Numpad4** zoom out to a factor of 25%.
  - 50% (1:2) **Numpad2** zoom out to a factor of 50%.
  - 100% (1:1) **Numpad1** resets the zoom to 100%.
(**Ctrl-Numpad1** and **Shift-Numpad1** also reset to 100%.)
  - 200% (2:1) **Ctrl-Numpad2** zoom in to a factor of 200%.
  - 400% (4:1) **Ctrl-Numpad4** zoom in to a factor of 400%.
  - 800% (8:1) **Ctrl-Numpad8** zoom in to a factor of 800%.

**Zoom In/Out **Wheel****
Zooms the view in or out.
**Zoom to Fit **Shift-Home****
Like *Frame All*, but uses as much space in the editor as possible.
**Zoom Region **Shift-B****
Zoom in the view to the nearest item contained in the border.
**Frame All **Home****
Pans and zooms the view so that the image is centered and fully visible.
**Center View to Cursor**
Pan the view so that the 2D cursor is at the center of the editor.
**Render Region **Ctrl-B****
Only available when viewing the Render Result.
See [Render Region](../3dview/navigate/regions.md#^rst-a2de2ac5f8bb6b54).
**Clear Render Region **Ctrl-Alt-B****
Only available when viewing the Render Result.
See [Render Region](../3dview/navigate/regions.md#^rst-a2de2ac5f8bb6b54).
**Render Slot Cycle Next/Previous **J**/**Alt-J****
Switch to the next/previous render slot (that contains a render).
**Area**
Adjust the [area](../../interface/window_system/areas.md) the Image Editor is in.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/image/navigating.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/image/navigating.html)
