---
title: "Surface"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/surfaces/editing/surface.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/surfaces/editing/surface.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/surfaces/editing/surface.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Surface

Section anchor. ^rst-43dde113f236a55c

## Transform

Section anchor. ^rst-7a81dcd47494668d

**UI reference**
:Mode:      Edit Mode
:Menu:      **Surface → Transform**
Tools for moving control points.

**Move, Rotate, Scale**
See [Basic Transformations](../../../scene_layout/object/editing/transform/introduction.md).
**To Sphere, Shear, Bend, Push/Pull, Warp, Randomize**
See [Mesh Transformations](../../meshes/editing/mesh/transform/index.md).

## Mirror

Section anchor. ^rst-6974c2471894371d

**UI reference**
:Mode:      Edit Mode
:Menu:      **Surface → Mirror**
:Shortcut:  **Ctrl-M**
See [Mirror](../../meshes/editing/mesh/mirror.md).

## Snap

Section anchor. ^rst-b3158169ecc12c71

**UI reference**
:Mode:      Edit Mode
:Menu:      **Surface → Snap**
:Shortcut:  **Shift-S**
See the [Snap](../../../scene_layout/object/editing/snap.md) menu,
as well as the [snapping options](../../../editors/3dview/controls/snapping.md).

Reference anchor: `bpy.ops.curve.spin`. ^rst-591c3627ca7325a7

## Spin

Section anchor. ^rst-ad706220519e388a

**UI reference**
:Mode:      Edit Mode
:Menu:      **Surface → Spin**
Similar to its [mesh counterpart](../../meshes/tools/spin.md), this operator
extrudes the selected control points several times along a circle that's centered on
the [3D Cursor](../../../editors/3dview/3d_cursor.md) and parallel to the viewing plane.
The [weights](../structure.md#^rst-6d3c7fa38ba40227) of the new control points are set up
to produce a circle, and the surface is marked as *Cyclic*, *Bézier*, and *Endpoint*
in the extrusion direction (see [Active Spline](../properties/active_spline.md)).

Reference anchor: `modeling_surface_editing_duplicating`. ^rst-d1aa7db7ccd87e7c

## Add Duplicate

Section anchor. ^rst-1acabf0f8b665b7a

**UI reference**
:Mode:      Edit Mode
:Menu:      **Surface → Add Duplicate**
:Shortcut:  **Shift-D**
Duplicates the selected control points and creates a new surface based on them.
The new control points are placed in the *Move* mode: move the mouse to bring
them to the desired position, then click **LMB** to confirm. Alternatively,
press **RMB** or **Esc** to keep them at their original position.

Note that the selected control points must form a single, valid sub grid.
If this is not the case, the duplication will fail with an error.

## Split

Section anchor. ^rst-70bfe2c4257168d4

**UI reference**
:Mode:      Edit Mode
:Menu:      **Surface → Split**
:Shortcut:  **Y**
Disconnects the selected sub grid from the rest of the surface, keeping it within
the same Surface object. The control points at the border are duplicated so that both
the original surface and the disconnected surface have them.

The sub grid must consist of one or more complete rows or columns of the surface grid.

## Separate

Section anchor. ^rst-47b652aba74c1576

**UI reference**
:Mode:      Edit Mode
:Menu:      **Surface → Separate**
:Shortcut:  **P**
Disconnects the selected sub grid from the rest of the surface and moves it into
a new Surface object. The control points at the border are duplicated so that both
the original surface and the disconnected surface have them.

The sub grid must consist of one or more complete rows or columns of the surface grid.

## Toggle Cyclic

Section anchor. ^rst-e1a8fe24d61fa0bf

**UI reference**
:Mode:      Edit Mode
:Menu:      **Surface → Toggle Cyclic**
:Shortcut:  **Alt-C**
Opens a popover menu with the options *Cyclic U* and *Cyclic V*. The surface is made
cyclic (closed) or non-cyclic (open) in the corresponding direction.

If a surface is cyclic, the last row or column of its control point grid is connected
back to the first. A cylinder is cyclic along either the U or V direction, while
a sphere is cyclic along both.

**See also**
The *Cyclic* settings are also in the [Active Spline](../properties/active_spline.md)
panel in the Sidebar.

## Set Spline Type

Section anchor. ^rst-4122c1973b1f2aa8

**UI reference**
:Mode:      Edit Mode
:Menu:      **Surface → Set Spline Type**
This feature only works for [Curves](../../curves/index.md).

## Show/Hide

Section anchor. ^rst-8fab9cf4cc2a6c34

**UI reference**
:Mode:      Edit Mode
:Menu:      **Surface → Show/Hide**
:Shortcut:  **H**, **Shift-H**, **Alt-H**
Hides the selected or unselected control points, or unhides all hidden
control points.

By default, unhiding control points adds them to the selection.
To prevent this, uncheck the *Select* option in the [bpy.ops.screen.redo_last](../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel.

## Cleanup

Section anchor. ^rst-f000da29287b3a10

**UI reference**
:Mode:      Edit Mode
:Menu:      **Surface → Clean Up**
This feature only works for [Curves](../../curves/index.md).

## Delete

Section anchor. ^rst-cc849f057fe88d92

**UI reference**
:Mode:      Edit Mode
:Menu:      **Surface → Delete**
:Shortcut:  **X**, **Delete**
Removes the selected *Vertices* (control points) or *Segments* (lines) from the surface. In both cases,
the selection must consist of one or more complete rows or columns of the surface grid.

**Vertices**
Deletes the selected control points. The resulting gap is bridged with new grid lines so that the surface
stays contiguous.

**Segments**
Deletes the lines and control points that lie between the outermost selected control points.
The resulting gap is not bridged.

**Dissolve Vertices**
This feature only works for [Curves](../../curves/index.md).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_surfaces_editing_surface_deleting.png).
Before and after deleting a row of control points.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/surfaces/editing/surface.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/surfaces/editing/surface.html)
