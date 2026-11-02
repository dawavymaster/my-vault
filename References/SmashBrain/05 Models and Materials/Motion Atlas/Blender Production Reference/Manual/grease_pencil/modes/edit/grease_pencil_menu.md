---
title: "Grease Pencil Menu"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modes/edit/grease_pencil_menu.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/edit/grease_pencil_menu.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/edit/grease_pencil_menu.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Grease Pencil Menu

Section anchor. ^rst-fadba1c5e591c71e

## Transform

Section anchor. ^rst-7a81dcd47494668d

Strokes can be edited by transforming the locations of points.

### Move, Rotate & Scale

Section anchor. ^rst-4923e424ffc1829b

**UI reference**
:Mode:      Edit Mode
:Tool:      **Toolbar → Move, Rotate, Scale**
:Menu:      **Grease Pencil → Transform → Move, Rotate, Scale**
:Shortcut:  **G**, **R**, **S**
Like other elements in Blender, points and strokes can be
moved **G**, rotated **R** or scaled **S** as described in
the [Basic Transformations](../../../scene_layout/object/editing/transform/introduction.md) section.
When in *Edit Mode*,
[Proportional Editing](../../../editors/3dview/controls/proportional_editing.md)
is also available for the transformation actions.

### Transform Snapping

Section anchor. ^rst-9f7cdafbafe55542

Basic move, rotate and scale transformations for selected points/strokes.
See [Move, Rotate, Scale Basics](../../../modeling/meshes/editing/mesh/transform/basic.md) for more information.

### Tools

Section anchor. ^rst-eb4d838c564afac8

**UI reference**
:Mode:      Edit Mode
:Menu:      **Grease Pencil → Transform**
:Tool:      **Toolbar → Bend/Shear**
The *Bend*, *Shear*, *To Sphere*, *Extrude* and *Shrink Fatten* transform tools are described
in the [Editing tools](tools/index.md) section.

## Mirror

Section anchor. ^rst-c5b075f02e81f98f

**UI reference**
:Mode:      Edit Mode
:Menu:      **Grease Pencil → Mirror**
:Shortcut:  **Ctrl-M**
The *Mirror* tool is also available, behaving exactly the same as with
[mesh vertices](../../../modeling/meshes/editing/mesh/mirror.md).

Reference anchor: `bpy.ops.grease_pencil.snap_to_grid`. ^rst-65560302acd33b43

Reference anchor: `bpy.ops.grease_pencil.snap_to_cursor`. ^rst-b9a05be79dbde8ad

Reference anchor: `bpy.ops.grease_pencil.snap_cursor_to_selected`. ^rst-355a1686eb10b1c3

## Snap

Section anchor. ^rst-72da96d1a26e0371

**UI reference**
:Mode:      Edit Mode
:Menu:      **Grease Pencil → Snap**
:Shortcut:  **Shift-S**
[Mesh snapping](../../../editors/3dview/controls/snapping.md)
also works with Grease Pencil components.

## Active Layer

Section anchor. ^rst-6b310cf28e925830

**UI reference**
:Mode:      Edit Mode, Draw Mode
:Menu:      **Grease Pencil → Active Layer**
:Shortcut:  **Y**
Select the active layer.

## Animation

Section anchor. ^rst-ad387b9c4f385bb1

**UI reference**
:Mode:      Edit Mode
:Menu:      **Grease Pencil → Animation**
:Shortcut:  **I**
The stroke animation operations are described in the [Animation](../../animation/tools.md) section.

## Interpolate Sequence

Section anchor. ^rst-2bafd6b8443bf560

**UI reference**
:Mode:      Edit Mode
:Menu:      **Grease Pencil → Interpolate Sequence**
See [bpy.ops.grease_pencil.interpolate_sequence](../../animation/tools.md#^rst-e86b689cb5ee042d).

Reference anchor: `bpy.ops.grease_pencil.duplicate_move`. ^rst-10232a5c3a06fcbf

## Duplicate

Section anchor. ^rst-c8feb6ae866d7812

**UI reference**
:Mode:      Edit Mode
:Menu:      **Grease Pencil → Duplicate**
:Shortcut:  **Shift-D**
Duplicates the selected elements, without creating any connections
with the rest of the strokes (unlike *Extrude*, for example),
and places the duplicate at the location of the original elements.

Reference anchor: `bpy.ops.grease_pencil.stroke_split`. ^rst-3ba5e24373fa7603

## Split

Section anchor. ^rst-ed110f1a1726967d

**UI reference**
:Mode:      Edit Mode
:Menu:      **Grease Pencil → Split**
:Shortcut:  **V**
The *Split* operator separates the selected portion of a curve from the rest,
creating a new, independent curve segment.
This curve can then be moved or altered without affecting the other curve.

- If a segment of the curve is selected, it will be split off
as a new curve that can be moved or edited independently.
- If only a single control point is selected, it will be duplicated as a loose control point,
while the original remains attached to the rest of the curve.

Reference anchor: `bpy.ops.grease_pencil.copy`. ^rst-bda22b677fbca452

## Copy

Section anchor. ^rst-815b8f487ed61e98

**UI reference**
:Mode:      Edit Mode
:Menu:      **Grease Pencil → Copy**
:Shortcut:  **Ctrl-C**
Copy the selected points/strokes to the clipboard.

Reference anchor: `bpy.ops.grease_pencil.paste`. ^rst-3d4427d4cf9a7462

## Paste

Section anchor. ^rst-749b923ead6370cc

**UI reference**
:Mode:      Edit Mode
:Menu:      **Grease Pencil → Paste**
:Shortcut:  **Ctrl-V**
Paste Grease Pencil points or strokes from the internal clipboard to the active layer.

**Paste on Back **Shift-Ctrl-V****
Add pasted strokes behind all strokes.
**Keep World Transform**
Keep the world transform of strokes from the clipboard unchanged.

## Show/Hide

Section anchor. ^rst-b260281c2c13c2c5

Contains operators to adjust the visibility of points and strokes in the viewport.

### Show All Layers

Section anchor. ^rst-0e55a94b2bfdb8c0

**UI reference**
:Mode:      Edit Mode
:Menu:      **Grease Pencil → Show/Hide → Show All Layers**
:Shortcut:  **Alt-H**
Shows all Grease Pencil [layers](../../properties/layers.md).

Reference anchor: `bpy.ops.grease_pencil.layer_hide`. ^rst-c4aa191a1946d840

### Hide Active Layer

Section anchor. ^rst-fb02e81bf9098750

**UI reference**
:Mode:      Edit Mode
:Menu:      **Grease Pencil → Show/Hide → Hide Active Layer**
:Shortcut:  **H**
Hides the active Grease Pencil [layers](../../properties/layers.md).

### Hide Inactive Layers

Section anchor. ^rst-b33e973f2feac088

**UI reference**
:Mode:      Edit Mode
:Menu:      **Grease Pencil → Show/Hide → Hide Active Layer**
:Shortcut:  **Shift-H**
Hides all Grease Pencil [layers](../../properties/layers.md) except the active layer.

Reference anchor: `bpy.ops.grease_pencil.separate`. ^rst-6e0e8ec6583ed7cc

## Separate

Section anchor. ^rst-5827208f31c6c24a

**UI reference**
:Mode:      Edit Mode
:Menu:      **Grease Pencil → Separate**
:Shortcut:  **P**
Separate different elements into new Grease Pencil objects based on specific criteria.

**Selection**
Separates the selected points or strokes into a new object.
**By Material**
Separates the geometry by creating a new object for each material.
**By Layer**
Separates the geometry by creating a new object for each layer.
See [2D Layers](../../properties/layers.md) for more information.

## Clean Up

Section anchor. ^rst-dd54b7419546d939

These tools help to cleanup degenerate geometry on the strokes.

Reference anchor: `bpy.ops.grease_pencil.clean_loose`. ^rst-a01f4b9a5461aab2

### Clean Loose Points

Section anchor. ^rst-782a63df11b1178a

**UI reference**
:Mode:      Edit Mode
:Menu:      **Grease Pencil → Clean Up → Delete Loose Points**
Removes strokes with only a few points.

**Limit**
The number of points to consider a stroke as loose.

Reference anchor: `bpy.ops.grease_pencil.frame_clean_duplicate`. ^rst-b8f666b9fbf41ac5

### Delete Duplicate Frames

Section anchor. ^rst-2fbaa7c5c15b9d49

**UI reference**
:Mode:      Edit Mode
:Menu:      **Grease Pencil → Clean Up → Delete Duplicate Frames**
Removes any duplicate keyframes.

Reference anchor: `bpy.ops.grease_pencil.stroke_merge_by_distance`. ^rst-0f87057d8c5725f2

### Merge by Distance

Section anchor. ^rst-e2a04c92a6a0f0fe

**UI reference**
:Mode:      Edit Mode
:Menu:      **Grease Pencil → Clean Up → Merge by Distance**
Simplifies a stroke by merging the selected points that are closer than a specified distance to each other.
Note, unless using *Unselected*, selected points must be contiguous, else they will not be merged.

**Merge Distance**
Sets the distance threshold for merging points.
**Unselected**
Allows points in selection to be merged with unselected points.
When disabled, selected points will only be merged with other selected ones.

Reference anchor: `bpy.ops.grease_pencil.reproject`. ^rst-ee131396ecd2d84b

### Reproject Strokes

Section anchor. ^rst-924cf687e08c7db9

**UI reference**
:Mode:      Edit Mode
:Menu:      **Grease Pencil → Clean Up → Reproject**
Sometimes you may have drawn strokes unintentionally in different locations in the 3D space
but they look right from a certain plane or from the camera view.
You can use Reproject to flatten all the selected strokes from a certain viewpoint.

**Reprojected Type**
- :Front: Reproject selected strokes onto the front plane (XZ).
- :Side: Reproject selected strokes onto the side plane (YZ).
- :Top: Reproject selected strokes onto the top plane (XY).
- :View: Reproject selected strokes onto the current view.
- :Surface: Reproject selected strokes onto the mesh surfaces.

**Surface Offset**
When Surface Mode is activated controls the stroke offset from the object.
- :Cursor: Reproject selected strokes onto 3D cursor rotation.

**Keep Original**
Maintains the original strokes after applying the tool.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_edit_grease-pencil-menu_reproject-strokes-1.png).
> Figure option: :width: 200px
Original drawing from the front view.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_edit_grease-pencil-menu_reproject-strokes-2.png).
> Figure option: :width: 200px
Original drawing in the 3D Viewport.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_edit_grease-pencil-menu_reproject-strokes-3.png).
> Figure option: :width: 200px
Strokes reprojected onto the front plane to fix strokes misalignment.

**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_edit_grease-pencil-menu_reproject-strokes-1.png).
> Figure option: :width: 200px
Drawing after reprojection operation from the front view.

Reference anchor: `bpy.ops.grease_pencil.outline`. ^rst-09e92071986979d2

## Outline

Section anchor. ^rst-b4c7d9251f80e3b4

**UI reference**
:Mode:      Edit Mode
:Menu:      **Grease Pencil → Outline**
The *Outline* operator converts selected Grease Pencil strokes into closed perimeter shapes.
It creates new strokes around the outer boundary of the original stroke,
effectively generating a filled outline with adjustable thickness.

**View**
Defines the projection method used to generate the outline:

- :View: Use the current viewport perspective as the projection plane.
- :Front: Use the X-Z axes as the projection plane (front view).
- :Side: Use the Y-Z axes as the projection plane (side view).
- :Top: Use the X-Y axes as the projection plane (top view).
- :Camera: Use the active camera's perspective as the projection plane.
**Radius**
Sets the thickness of the outline on both sides of the original stroke.
Higher values result in a wider perimeter.
**Offset Factor**
Scales the stroke outline inward or outward.
  - Positive values push the perimeter outward.
  - Negative values pull it inward.
  - A value of 0 centers the perimeter on the original stroke.
**Corner Subdivisions**
Number of subdivisions used to smooth corners at stroke endpoints and joints.
Higher values result in smoother corners but increase stroke complexity.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_edit_stroke-menu_outline-1.png).
> Figure option: :width: 320px
Original stroke.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_edit_stroke-menu_outline-2.png).
> Figure option: :width: 320px
Stroke after applying the *Outline* operator.

## Delete

Section anchor. ^rst-0566834585478b86

**UI reference**
:Mode:      Edit Mode
:Menu:      **Grease Pencil → Delete**
:Shortcut:  **X**, **Delete**
Opens a pop-up menu with operators to remove geometry from the Grease Pencil object.

Reference anchor: `bpy.ops.grease_pencil.delete`. ^rst-cd3663a2fc4d231f

### Strokes

Section anchor. ^rst-f64bd9cf1ecd1fd2

**UI reference**
:Mode:      Edit Mode
:Menu:      **Grease Pencil → Delete → Strokes**
Deletes the selected points.

If deleting points leaves only a single point in a stroke,
the stroke will no longer be visible.
If all points of a stroke are removed, the entire stroke is deleted.

### Only Strokes

Section anchor. ^rst-346d99a2506dcf22

**UI reference**
:Mode:      Edit Mode
:Menu:      **Grease Pencil → Delete → Only Strokes**
Deletes only the stroke (outline) component of the selected curves,
preserving any associated fill geometry.

### Only Fills

Section anchor. ^rst-766313aa9aa8d73c

**UI reference**
:Mode:      Edit Mode
:Menu:      **Grease Pencil → Delete → Only Fills**
Deletes only the fill component of the selected curves,
leaving the stroke (outline) intact.

Reference anchor: `bpy.ops.grease_pencil.dissolve`. ^rst-27f8ae1065418740

### Dissolve

Section anchor. ^rst-387981c2bf139f87

**UI reference**
:Mode:      Edit Mode
:Menu:      **Grease Pencil → Delete → Dissolve**
:Shortcut:  **Ctrl-X**
Dissolving removes points between other points and connect the remaining points.

**Ctrl-X** Opens a pop-up to choose the dissolve type.

**Dissolve**
Deletes the selected points without splitting the stroke.
The remaining points in the strokes stay connected.
**Dissolve Between**
Deletes all the points between the selected points without splitting the stroke.
The remaining points in the strokes stay connected.
**Dissolve Unselect**
Deletes all the points that are not selected in the stroke without splitting the stroke.
The remaining points in the strokes stay connected.

### Delete Active Keyframe (Active Layer)

Section anchor. ^rst-813c04e6c5fc704e

**UI reference**
:Mode:      Edit Mode
:Menu:      **Grease Pencil → Delete → Delete Active Keyframe (Active Layer)**
Deletes all the strokes at the current frame in the active layer.

### Delete Active Keyframes (All Layers)

Section anchor. ^rst-2443076ce31b217f

**UI reference**
:Mode:      Edit Mode
:Menu:      **Grease Pencil → Delete → Delete Active Keyframes (All Layers)**
:Shortcut:  **Shift-Delete**
Deletes all the strokes at the current frame in all layer.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/edit/grease_pencil_menu.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modes/edit/grease_pencil_menu.html)
