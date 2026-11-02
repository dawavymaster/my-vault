---
title: "Snap"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/editing/snap.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/snap.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/snap.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.ops.view3d.snap`. ^rst-8af830e2302713ba

# Snap

Section anchor. ^rst-10ddf694b0ee3a3a

**UI reference**
:Mode:      Object, Edit, and Pose Mode
:Menu:      **Object/Object type → Snap**
:Shortcut:  **Shift-S**
The *Snap* menu provides tools for moving the selection or the
[3D Cursor](../../../editors/3dview/3d_cursor.md) to precise positions.

These operations are commonly used to align objects, place the cursor
for transformations, or position elements relative to the grid or other objects.

Reference anchor: `bpy.ops.view3d.snap_selected_to_grid`. ^rst-694a148d059897b9

## Selection to Grid

Section anchor. ^rst-2ece81f455e34aa9

**UI reference**
:Mode:      Object, Edit, and Pose Mode
:Menu:      **Object/Object type → Snap → Selection to Grid**
Snaps the selected elements to the nearest grid point.

In *Object Mode*, each selected object origin is moved to the closest grid
intersection. In *Edit Mode*, the selected vertices, edges, or faces are moved
to the nearest grid location.

This is useful for quickly aligning objects or geometry to the grid.

Reference anchor: `bpy.ops.view3d.snap_selected_to_cursor`. ^rst-74259a70db01c5bc

## Selection to Cursor

Section anchor. ^rst-938ea95845912d80

**UI reference**
:Menu:      **Object/Object type → Snap → Selection to Cursor**
Moves the selected elements to the location of the [3D Cursor](../../../editors/3dview/3d_cursor.md).

Optionally, the selection can also be rotated to match the cursor's
orientation.

## Selection to Cursor (Offset)

Section anchor. ^rst-da40ac2dbe22fa39

**UI reference**
:Menu:      **Object/Object type → Snap → Selection to Cursor (Offset)**
Moves the selection so that its center aligns with the 3D Cursor,
while preserving the relative positions between selected elements.

Unlike *Selection to Cursor*, the selected objects are not stacked
directly on the cursor. Instead, the entire selection is offset so that
its center is placed at the cursor location.

Reference anchor: `bpy.ops.view3d.snap_selected_to_active`. ^rst-e02fd9fa1c3a6552

## Selection to Active

Section anchor. ^rst-a3ef14fe470cfcba

**UI reference**
:Menu:      **Object/Object type → Snap → Selection to Active**
Moves the selected elements to the origin of the [Active](../../../glossary/index.md#^rst-ba5d4c21c3e5957a) object.

The active object itself is not moved. All other selected objects
are aligned to its origin.

Reference anchor: `bpy.ops.view3d.snap_cursor_to_selected`. ^rst-27c0288ab8599f9b

## Cursor to Selected

Section anchor. ^rst-c9c8a14f278e3879

**UI reference**
:Menu:      **Object/Object type → Snap → Cursor to Selected**
Places the [3D Cursor](../../../editors/3dview/3d_cursor.md) at the center of the current selection.

The exact location depends on the current [pivot-point-index](../../../editors/3dview/controls/pivot_point/index.md#^rst-981522aa023baf12).

For example:

- With the *Bounding Box Center* pivot point active,
*Cursor to Selected* places the cursor at the center of the
bounding box surrounding the selected objects' origins.

- With the *Median Point* pivot point active,
*Cursor to Selected* places the cursor at the
[median](../../../editors/3dview/controls/pivot_point/median_point.md)
of the selected object origins.

Reference anchor: `bpy.ops.view3d.snap_cursor_to_center`. ^rst-018738d6c9811105

## Cursor to World Origin

Section anchor. ^rst-2ee02329e52ca44b

**UI reference**
:Menu:      **Object/Object type → Snap → Cursor to World Origin**
Moves the 3D Cursor to the world origin at coordinates [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/snap.rst).

**See also**
[cursor-center-and-frame](../../../editors/3dview/navigate/align.md#^rst-2357de8c8b8c5c72) which moves the 3D Cursor to the world origin and reframes the 3D Viewport.
Reference anchor: `bpy.ops.view3d.snap_cursor_to_grid`. ^rst-942b95b1dd0a9fe8

## Cursor to Grid

Section anchor. ^rst-df64e8d36283daee

**UI reference**
:Menu:      **Object/Object type → Snap → Cursor to Grid**
Moves the 3D Cursor to the nearest grid overlay point.

Reference anchor: `bpy.ops.view3d.snap_cursor_to_active`. ^rst-e5313e6a33e61bda

## Cursor to Active

Section anchor. ^rst-1fb77dc6fa5946fd

**UI reference**
:Menu:      **Object/Object type → Snap → Cursor to Active**
Places the 3D Cursor at the origin of the [Active](../../../glossary/index.md#^rst-ba5d4c21c3e5957a) object`
(the last selected object).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/snap.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/editing/snap.html)
