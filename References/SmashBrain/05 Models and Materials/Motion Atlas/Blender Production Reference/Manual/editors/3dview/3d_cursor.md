---
title: "3D Cursor"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/3dview/3d_cursor.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/3d_cursor.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/3d_cursor.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.View3DCursor`. ^rst-dbf17d6e82d963ac

Reference anchor: `editors-3dview-3d_cursor`. ^rst-e589de44ed7fb782

# 3D Cursor

Section anchor. ^rst-c3e865ba28e327b4

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_3d-cursor.png).
> Figure option: :align: right
> Figure option: :width: 250px
The 3D Cursor.

The *3D Cursor* is a point in 3D space that has both a location and a rotation.
It serves as a reference for many operations in Blender.

By default, newly added objects appear at the Cursor location.
The Cursor can also define the pivot for transformations,
control the orientation of tools, and act as a target for snapping
and placement operations.

Some modeling and transformation tools, such as
[Bend](../../modeling/meshes/editing/mesh/transform/bend.md),
use the Cursor as their center of influence.

The Cursor's position and orientation can also be used as the
[Pivot Point](controls/pivot_point/index.md)
or as a [Transform Orientation](controls/orientation.md).

## Placement

Section anchor. ^rst-ec309eb49e61693f

There are several ways to position the 3D Cursor depending on the level
of precision required.

Reference anchor: `bpy.ops.view3d.cursor3d`. ^rst-af887be590bd18bc

### Direct Placement with the Mouse

Section anchor. ^rst-aebd61ee63a50df6

**UI reference**
:Mode:      Object, Edit, and Pose Mode
:Tool:      Cursor
:Shortcut:  **Shift-RMB**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_3d-cursor_two-view-positioning.png).
> Figure option: :align: center
Positioning the 3D Cursor with two orthogonal views.

The *Cursor* tool provides the most flexible way to place the Cursor.
Select the tool in the Toolbar and click a location in the scene
with **LMB** to position the Cursor.

The tool settings allow controlling how the Cursor is oriented:

- *View* -- The Cursor aligns with the current view orientation.
- *Surface* -- The Cursor aligns with the surface normal of the geometry
under the mouse pointer.
- *Transform Orientation* -- The Cursor uses the currently selected
[transform orientation](controls/orientation.md).

Alternatively, press **Shift-RMB** while any tool is active to place
the Cursor quickly. In this case, the Cursor always aligns with the
view orientation.

For precise placement it is often helpful to use two perpendicular
orthographic views, such as a combination of:

- Top **Numpad7**
- Front **Numpad1**
- Right **Numpad3**

This allows controlling the Cursor position on two axes in one view
while adjusting depth in the other.

By default, the Cursor is projected onto the surface under the mouse.
This behavior can be disabled using the *Cursor Surface Project* option
in the [Preferences](../preferences/editing.md).

### Sidebar

Section anchor. ^rst-ea044fa091c849fd

**UI reference**
:Mode:      All Modes
:Panel:     **Sidebar region → View → 3D Cursor**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_3d-cursor_panel.png).
> Figure option: :align: right
The 3D Cursor panel in the Sidebar.

The Cursor position and rotation can be edited numerically in the Sidebar.
This allows precise placement by entering coordinates directly.

Both the *Location* and *Rotation* values can be adjusted,
making it possible to orient tools or transformations relative to the Cursor.

> Source layout/condition: `container lead`. Content below is preserved without Sphinx layout/conditional evaluation.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/3d_cursor.rst#L106).

### Snapping

Section anchor. ^rst-a6b31ea314a792a3

Another way to position the 3D Cursor is through snapping options.

Several operators are available for aligning the Cursor with
different elements in the scene, such as:

- [bpy.ops.view3d.snap_cursor_to_selected](../../scene_layout/object/editing/snap.md#^rst-27c0288ab8599f9b) -- moves the Cursor to the selected objects.
- [bpy.ops.view3d.snap_cursor_to_center](../../scene_layout/object/editing/snap.md#^rst-018738d6c9811105) -- moves the Cursor to the world origin.
- [bpy.ops.view3d.snap_cursor_to_grid](../../scene_layout/object/editing/snap.md#^rst-942b95b1dd0a9fe8) -- moves the Cursor to the nearest grid overlay point.
- [bpy.ops.view3d.snap_cursor_to_active](../../scene_layout/object/editing/snap.md#^rst-e5313e6a33e61bda) -- moves the Cursor at the origin of the active object.

These snapping operations are useful for precisely aligning the Cursor
with existing geometry or scene elements.

## Usage

Section anchor. ^rst-65c8b0574b29e286

The 3D Cursor serves as a flexible reference point within the scene.
Unlike most scene elements, it stores both a position and an orientation,
allowing it to act as a temporary coordinate system for many operations.

Because of this, the Cursor is frequently used as a placement guide,
a transformation reference, or a target location for tools and operators.

### Object Placement

Section anchor. ^rst-17ea3d0740faf49a

By default, newly created objects are placed at the location of the 3D Cursor.
This makes it useful for precisely positioning new geometry, lights, cameras,
or other scene elements before they are created.

Artists commonly move the Cursor first, then add objects so they appear
exactly where needed.

### Transform Reference

Section anchor. ^rst-e26bd37e16a2a034

The Cursor can also serve as a pivot or orientation reference for transformations.
When the [Transform Pivot Point](controls/pivot_point/index.md) is set to *3D Cursor*,
transform operations such as rotate or scale occur relative to the Cursor's location.

Similarly, the Cursor's rotation can be used to define
[Transform Orientation](controls/orientation.md) for transformations,
allowing objects to align to custom directions.

### Modeling Workflows

Section anchor. ^rst-d174b287071f6538

Many modeling operations use the Cursor as a center or reference point.
For example, it can define the center of spin, mirror, or other tools that rely on
a user-defined origin.

The Cursor is also commonly used together with snapping tools to precisely place
geometry or align objects relative to existing scene elements.

### Viewport Navigation

Section anchor. ^rst-232f44fbda9e7069

The Cursor can also influence viewport behavior:

- [bpy.ops.view3d.view_center_cursor](navigate/align.md#^rst-4ee4ddf77296689f) centers the viewport on the Cursor.
- [bpy.types.SpaceView3D.lock_cursor](sidebar.md#^rst-cfa678f3890a21c2) locks viewport navigation to the Cursor
instead of the active selection.

This allows the Cursor to act as a navigation anchor when exploring the scene.

### Cursor-Based Operators

Section anchor. ^rst-ddd0202b10f10c45

Several operators use the Cursor as a target location:

- [bpy.ops.view3d.snap_selected_to_cursor](../../scene_layout/object/editing/snap.md#^rst-74259a70db01c5bc)
Moves selected objects to the Cursor's position and orientation.

- [cursor-center-and-frame](navigate/align.md#^rst-2357de8c8b8c5c72)
Moves the Cursor to the world origin and frames the entire scene.

Because the Cursor is lightweight and easy to reposition,
it acts as a convenient temporary reference for many tasks throughout Blender.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/3d_cursor.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/3dview/3d_cursor.html)
