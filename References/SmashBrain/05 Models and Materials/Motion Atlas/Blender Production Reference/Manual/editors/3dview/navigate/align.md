---
title: "Align View"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/3dview/navigate/align.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/navigate/align.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/navigate/align.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Align View

Section anchor. ^rst-b70c549f340851c3

These options allow you to align and orient the viewport relative to objects,
the scene, or the camera.

## Align View to Active

Section anchor. ^rst-b5eb48296f6399a4

**UI reference**
:Menu:      **View → Align View → Align View to Active**
Aligns the view to a local axis of the active object, bone, or
(in Edit Mode) the normal of the active face. The view is also
switched to orthographic mode.

This can be useful when inspecting geometry relative to an object's
local orientation.

To return to a regular perspective view, press **Numpad3**
to align to the global X axis and then orbit the view with **MMB**.

Reference anchor: `bpy.ops.view3d.camera_to_view`. ^rst-c166bb8b06f25450

## Align Active Camera to View

Section anchor. ^rst-b8dab8d817a7dce2

**UI reference**
:Menu:      **View → Align View → Align Active Camera to View**
:Shortcut:  **Ctrl-Alt-Numpad0**
Moves and rotates the active camera so that it matches the current
viewport position and orientation.

This is commonly used after framing a composition in the viewport
to place the camera at that exact viewpoint.

Reference anchor: `bpy.ops.view3d.camera_to_view_selected`. ^rst-46456af3c82cbf1f

## Align Active Camera to Selected

Section anchor. ^rst-ec7e8da9bad58e4d

**UI reference**
:Menu:      **View → Align View → Align Active Camera to Selected**
Moves the active camera without changing its orientation so that
the selected objects are centered in the camera frame.

Reference anchor: `cursor-center-and-frame`. ^rst-2357de8c8b8c5c72

## Center Cursor and Frame All

Section anchor. ^rst-d769b2b8b0a3cd66

**UI reference**
:Menu:      **View → Align View → Center Cursor and Frame All**
:Shortcut:  **Shift-C**
Moves the [3D Cursor](../3d_cursor.md) to the world
origin and adjusts the view to frame the entire scene.

Reference anchor: `bpy.ops.view3d.view_center_cursor`. ^rst-4ee4ddf77296689f

## Center View to Cursor

Section anchor. ^rst-a89d8d8df106032f

**UI reference**
:Menu:      **View → Align View → Center View to Cursor**
Centers the viewport on the [3D Cursor](../3d_cursor.md).

Reference anchor: `bpy.ops.view3d.view_lock_to_active`. ^rst-0c06088d624cab2d

## View Lock to Active

Section anchor. ^rst-85fe0cc972676918

**UI reference**
:Menu:      **View → Align View → View Lock to Active**
Centers the view on the active object and sets it as the point of interest.

The viewport will continue orbiting around this object even when panning
to another location. If the object moves, the view will follow it.

Reference anchor: `bpy.ops.view3d.view_lock_clear`. ^rst-7307cafd6d82b742

## View Lock Clear

Section anchor. ^rst-8ef92a3cab582070

**UI reference**
:Menu:      **View → Align View → View Lock Clear**
Removes the active view lock and returns the viewport to normal navigation.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/navigate/align.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/3dview/navigate/align.html)
