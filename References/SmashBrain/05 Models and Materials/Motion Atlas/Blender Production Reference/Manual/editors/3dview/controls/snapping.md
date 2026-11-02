---
title: "Snapping"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/3dview/controls/snapping.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/controls/snapping.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/controls/snapping.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ToolSettings.use_snap`. ^rst-191473408c8d5636

# Snapping

Section anchor. ^rst-e37758afdb82bf31

**UI reference**
:Mode:      Object, Edit, and Pose Mode
:Location:  **Header → Snapping**
:Shortcut:  **Shift-Tab**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_snapping_element-menu.png).
> Figure option: :align: right
Snap menu.

Snapping makes it easy to align objects and mesh elements to others.
It can be toggled by clicking [icon omitted: snap_off] (Snap Off) / [icon omitted: snap_on] (Snap On)
in the 3D Viewport's header, or more temporarily by holding **Ctrl**.

> Source layout/condition: `container lead`. Content below is preserved without Sphinx layout/conditional evaluation.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/controls/snapping.rst#L24).

**See also**
[Transform Modal Map](../../../modeling/transform/modal_map.md) for further
keyboard shortcuts.

Reference anchor: `bpy.types.ToolSettings.snap_target`. ^rst-d62cb7e3a6db2d7a

## Snap Base

Section anchor. ^rst-ff1a5ba4c99651a4

**UI reference**
:Mode:      Object, Edit, and Pose Mode
:Header:    **Snapping → Snap Base**
:Shortcut:  **Shift-Ctrl-Tab**
Determines which point in the geometry will snap to the target.

**:Closest:**
Snaps using the bounding box corner (in Object Mode) or vertex (in Edit Mode)
that's closest to the target.
**:Center:**
Snaps using the current transformation center, which is another word for the
[pivot point](pivot_point/index.md).
This option is especially useful in combination with the
[3D Cursor](../3d_cursor.md) for choosing the snapping
point completely manually.
**:Median:**
Snaps using the average position of the selected objects' origins (in Object Mode)
or vertices (in Edit Mode).
**:Active:**
Snaps using the origin (in Object Mode) or center (in Edit Mode) of the active element.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_snapping_target-closest.png).
Closest.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_snapping_target-median.png).
Median.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_snapping_target-active.png).
Active.

Reference anchor: `bpy.types.ToolSettings.snap_elements_base`. ^rst-ea926413c6eb1f8f

## Snap Target

Section anchor. ^rst-9b08437fe5e2ed50

**UI reference**
:Mode:      Object, Edit, and Pose Mode
:Header:    **Snapping → Snap Target**
:Shortcut:  **Shift-Ctrl-Tab**
Determines the target which the selection will be snapped to.

**:Increment:**
Snaps to an imaginary grid that starts at the selection's original location and has the same
resolution as the viewport grid. In other words, it allows moving the selection in "increments"
of the grid cell size.
**:Grid:**
Snaps to the grid that's displayed in the viewport.
**:Origin:**
Snaps to the object's [Origin](../../../scene_layout/object/origin.md).
**:Vertex:**
Snaps to the vertex that's closest to the mouse cursor.
**:Edge:**
Snaps to the edge that's closest to the mouse cursor.
**:Face:**
Snaps to the surface of the face under the mouse cursor.
This is useful for [retopologizing](../../../modeling/meshes/retopology.md#^rst-a1a97ddaef07c99d).
**:Volume:**
Snaps the selection to a depth that's centered *inside* the object under the cursor.
This is useful for positioning an [Armature](../../../animation/armatures/introduction.md)
bone so it's centered inside a character's arm, for example; the other snapping options
would place it on the arm's surface instead.

While Blender also has [Volume objects](../../../modeling/volumes/introduction.md), this option
is not related to those.
**:Edge Center:**
Snaps to the centerpoint of the edge that's closest to the mouse cursor.
**:Edge Perpendicular:**
Snaps to a specific point on the edge so that the line from the selection's original location
(indicated by a white cross) to its new location is perpendicular to that edge.
**:Face Center:**
Snaps to the centerpoint of the face under the mouse cursor.

**Tip**
Multiple snapping modes can be enabled at once using **Shift-LMB**.

Reference anchor: `bpy.types.ToolSettings.snap_elements_individual`. ^rst-495ff7621508b699

## Snap Target for Individual Elements

Section anchor. ^rst-fd4f38113ed71c6e

**UI reference**
:Mode:      Object, Edit, and Pose Mode
:Header:    **Snapping → Snap Target for Individual Elements**
:Shortcut:  **Shift-Ctrl-Tab**
**:Face Project:**
Individually snaps each object (in Object Mode) or vertex (in Edit Mode) to the face found by
projecting from the current viewing depth along the current viewing direction. This can be used for
bending a flat sheet so it snugly fits against a curved surface, for example.
**:Face Nearest:**
Individually snaps each object or vertex to the face that's closest to its new location.
Contrary to *Face Project*, this allows snapping to occluded geometry.

**See also**
Shrinkwrap
[constraint](../../../animation/constraints/relationship/shrinkwrap.md) /
[modifier](../../../modeling/modifiers/deform/shrinkwrap.md).

## Target Selection

Section anchor. ^rst-4c95c7f50359ac07

Sets more detailed snapping options. The available options depend on the mode
(Object/Edit) as well as the [Snap Target](snapping.md#^rst-ea926413c6eb1f8f).

Reference anchor: `bpy.types.ToolSettings.use_snap_align_rotation`. ^rst-7f9c300345c844aa

**Align Rotation to Target**
Rotate the selection so that its Z axis gets aligned to the normal of the target.

Reference anchor: `bpy.types.ToolSettings.use_snap_backface_culling`. ^rst-bbca8b000a64e376

**Backface Culling**
Exclude back-facing geometry from snapping.

Reference anchor: `bpy.types.ToolSettings.use_snap_self`. ^rst-b89249c93372e836

**Include Active **Edit Mode****
Snap to other mesh elements of the active object.

This option is ignored if
[Proportional Editing](proportional_editing.md)
is enabled.

Reference anchor: `bpy.types.ToolSettings.use_snap_edit`. ^rst-47f9534c9f588391

**Include Edited **Edit Mode****
Snap to other objects that are also in Edit Mode.

Reference anchor: `bpy.types.ToolSettings.use_snap_nonedit`. ^rst-a8eefa38c0939da3

**Include Non-Edited **Edit Mode****
Snap to other objects that are not in Edit Mode.

Reference anchor: `bpy.types.ToolSettings.use_snap_selectable`. ^rst-f3cc4a099a2c87b4

**Exclude Non-Selectable**
Snap only to objects that are [selectable](../../outliner/interface.md#^rst-771404c79775151b).

Reference anchor: `bpy.types.ToolSettings.use_snap_grid_absolute`. ^rst-da829b52c513cf6d

**Absolute Increment Snap **Increment****
Snap to the viewport grid (instead of moving by increments of the grid cell size).
This is similar to setting the *Snap Target* to *Grid*, except that the latter moves the selection to the
grid point closest to the mouse cursor.

Reference anchor: `bpy.types.ToolSettings.use_snap_peel_object`. ^rst-150154b9a966c6ab

**Snap Peel Object **Volume****
If the target object is composed of several disconnected mesh islands that
intersect each other, *Snap To Volume* will normally snap to the island under the
mouse cursor, ignoring the others. Enabling *Snap Peel Object* instead
treats the target object as one connected whole, looking only at the "peel"
(outer surface) while ignoring inner/enclosed faces.

Reference anchor: `bpy.types.ToolSettings.use_snap_to_same_target`. ^rst-3415db495997be17

**Snap to Same Target **Face Nearest****
Snap only to the object which the selection was nearest to before starting
the transformation.

Reference anchor: `bpy.types.ToolSettings.snap_face_nearest_steps`. ^rst-18b49ce0f8fe22d8

**Face Nearest Steps **Face Nearest** **Edit Mode****
Breaks the overall transformation into multiple steps, performing a snap each time.
This can give better results in certain cases.

Reference anchor: `bpy.types.ToolSettings.use_snap_translate`. ^rst-728a0ce3e50ff748

Reference anchor: `bpy.types.ToolSettings.use_snap_rotate`. ^rst-6ce4ac1eda9ce9f9

Reference anchor: `bpy.types.ToolSettings.use_snap_scale`. ^rst-1d42955e28206ef7

## Affect

Section anchor. ^rst-ade25b0ec70c70c7

Specifies which transformations are affected by snapping.
By default, snapping only happens while moving something,
but it can also be enabled for rotating and scaling.

Reference anchor: `bpy.types.ToolSettings.snap_angle_increment_3d`. ^rst-0f1a292b450e338e

Reference anchor: `bpy.types.ToolSettings.snap_angle_increment_3d_precision`. ^rst-11706191e5b085f6

## Rotation Increment

Section anchor. ^rst-e89cb4f94dff16b1

Angle used in incremental snapping for the rotation operator.
The second value is the *Rotation Precision Increment*, used for finer transformations
and activated by default with the **Shift** key.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/controls/snapping.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/3dview/controls/snapping.html)
