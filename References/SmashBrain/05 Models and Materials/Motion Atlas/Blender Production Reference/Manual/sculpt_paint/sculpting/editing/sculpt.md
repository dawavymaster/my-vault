---
title: "Sculpt"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/editing/sculpt.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/editing/sculpt.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/editing/sculpt.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Sculpt

Section anchor. ^rst-05f33af72566ac7f

This page details the general hotkey operators and menu operators in sculpt mode.

## Transform

Section anchor. ^rst-4fbce07d510a1464

**Move**
Change the position of the object.
**Rotate**
Change the orientation of the mesh.
**Scale**
Increase/decrease the size of the mesh.
**Sphere**
Morph the mesh to a spherical shape.

**See also**
[Transform Tools](../tools/transforms.md).
Reference anchor: `bpy.ops.paint.hide_show`. ^rst-50e1cd9af08af4f6

## Show & Hide

Section anchor. ^rst-3ed2b77e1fec0566

**UI reference**
:Mode:      Sculpt Mode
:Menu:      **Sculpt**
Some very common hotkey operators to control the visibility based on face sets.
These are not part of any menu and have to be used via the shortcuts.
More visibility operators can be found in the [Face Sets Menu](face_sets.md)
and the Pie Menu shortcut **Alt-W**. (Since visibility is often toggled via face sets.)

**Box Hide**
Draw a box to hide faces of a mesh.
**Box Show**
Draw a box to reveal hidden faces.
This works similar to the [Box Select](../../../interface/selecting.md#^rst-f42d4cf6d347da01) tool.

Reference anchor: `bpy.ops.sculpt.face_set_change_visibility`. ^rst-be9c39fca6c8267e

**Toggle Visibility **Shift-H****
Hide all face sets except the active one (under the cursor).
If face sets are already hidden, then this operator will show everything.

**Hide Active Face Set **H****
Hide the face set under the cursor. Press **Shift-H** afterwards to show everything.

Reference anchor: `bpy.ops.paint.hide_show_all`. ^rst-a94120b856e84cb4

**Show All **W**, **Alt-H****
Reveal all hidden geometry.

Reference anchor: `bpy.ops.paint.visibility_invert`. ^rst-e8e6ee2f6e842c2d

**Invert Visible**
Hides all visible geometry and makes all hidden geometry visible.

Reference anchor: `bpy.ops.paint.hide_show_masked`. ^rst-ce340c74ea95319e

**Hide Masked**
Hides all masked vertices.

Reference anchor: `bpy.ops.paint.visibility_filter`. ^rst-ef0dbc64e6752360

**Grow/Shrink Visibility **PageUp**, **PageDown****
Grows or shrinks the visible area of the mesh along its surface.

**See also**
For a more general introduction see
[Visibility, Masking & Face Sets](../introduction/visibility_masking_face_sets.md).

## Fairing

Section anchor. ^rst-d756f0ba25c8dd13

These operators smooths geometry patches based of a [Face set](face_sets.md).

**See also**
[Edit Face Set Tool](../tools/edit_face_set.md)
**Fair Positions**
Creates a perfectly flat and smooth geometry patch from the face set.
This is the ideal way to trim parts of your mesh
if the vertex count is too high for other operations,
or the vertex IDs must not be altered
(Like when using [Multires](../../../modeling/modifiers/generate/multiresolution.md) sculpting).

**Fair Tangency**
Creates a smooth as possible geometry patch from the face set
by minimizing changes in vertex [tangents](../../../glossary/index.md#^rst-4a0aaf1ad530670d).
This is ideal for creating smooth curved surfaces on complex topology,
where just using the smooth brush will not lead to desired results

## Trimming

Section anchor. ^rst-8f2f3e3e8152332e

The trimming operators add or remove geometry from the mesh based on a gesture input.
These operators are especially useful for sketching an early base mesh for further
sculpting with the [voxel remesher](../tool_settings/remesh.md).

Reference anchor: `bpy.ops.sculpt.project_line_gesture`. ^rst-bfbba2bd36d19c0e

**[Line Project](../tools/line_project.md)**
Flattens the geometry along a plane determined by the camera view and a drawn line.
The region of the mesh being flattened is visualized by the side of the line that is shaded.

Reference anchor: `bpy.ops.sculpt.trim_box_gesture`. ^rst-82d39a2a2326c47f

**[tool-box-trim](../tools/trim_tools.md#^rst-1e40a9da2a2c3aa6)**
Removes geometry based on a [box selection](../../../interface/selecting.md#^rst-f42d4cf6d347da01).

Reference anchor: `bpy.ops.sculpt.trim_lasso_gesture`. ^rst-67cf3373a2f62c79

**[tool-lasso-trim](../tools/trim_tools.md#^rst-fef23f2a2942fe25)**
Removes geometry based on a [lasso selection](../../../interface/selecting.md#^rst-068bcebe14fcaa6f).

**[Box Add](../tools/trim_tools.md#^rst-1e40a9da2a2c3aa6)**
Adds geometry based on a [box selection](../../../interface/selecting.md#^rst-f42d4cf6d347da01).

**[Lasso Add](../tools/trim_tools.md#^rst-fef23f2a2942fe25)**
Adds geometry based on a [lasso selection](../../../interface/selecting.md#^rst-068bcebe14fcaa6f).

Reference anchor: `bpy.ops.sculpt.mesh_filter`. ^rst-0800548f4d966a84

## Mesh Filters

Section anchor. ^rst-3c23b719f292b160

Applies a deformation to all vertices in the mesh at the same time.
Masking, auto-masking and visibility will be taken into account.

To use these operators, click and drag away from left to right
or from right to left for a negative effect.

**See also**
[Mesh Filter Tool](../tools/mesh_filter.md)
**Smooth**
Smooths the positions of the vertices to either polish surfaces or remove volume from larger shapes.
Especially useful to fix most of the artifacts of the voxel remesher.
This filter works similar to the [Smooth](../brushes/smooth.md) brush.
**Surface Smooth**
Eliminates irregularities of the mesh by making the positions
of the vertices more uniform while preserving the volume of the object.
This filter works similar to the *Surface* deformation type of the
[Smooth](../brushes/smooth.md) brush.
**Inflate**
Displaces vertices uniformly along their normal.
This filter works similar to the [Inflate](../brushes/inflate.md) brush.
**Relax Topology**
Tries to create an even distribution of quads without deforming the volume of the mesh.
This filter works the same as holding **Shift** with the
[Slide Relax](../brushes/slide_relax.md) brush.
**Relax Face Sets**
This will remove the jagged lines visible after drawing or creating a face set.
This filter works the same as holding **Shift** with the
[Draw Face Set](../brushes/draw_facesets.md) brush.
**Sharpen**
Sharpens and smooths the mesh based on its curvature,
resulting in pinching hard edges and polishing flat surfaces.
Especially useful when sculpting hard surfaces and stylized models
with creasing and flattening brushes.
**Enhance Details**
Increases the high frequency surface details of the mesh
by intensifying the difference between creases and valleys.
This filter works similar to the inverted direction of the
[Smooth](../brushes/smooth.md) brush.
**Erase Multires Displacement**
Deletes displacement information of
the [Multires Modifier](../../../modeling/modifiers/generate/multiresolution.md),
resetting the mesh to a regular subdivision surface result.
This can be used to reset parts of the sculpt or to fix reprojection artifacts
after applying a [Shrinkwrap Modifier](../../../modeling/modifiers/deform/shrinkwrap.md).

Negative strokes will intensify the displacement details,
this method works similar to *Enhance Details* and can give better results in some circumstances.
**Randomize**
Randomly moves vertices along the vertex normal.
This filter works similar to the [Randomize Transform](../../../scene_layout/object/editing/transform/randomize.md#^rst-7f821b9cb76b919f).

Reference anchor: `bpy.ops.sculpt.set_vertex_colors`. ^rst-e597ec294e90f4af

## Set Vertex Colors

Section anchor. ^rst-4e48f04768eac67d

**UI reference**
:Mode:      Sculpt Mode
:Menu:      **Sculpt → Set Vertex Colors**
:Shortcut:  **Ctrl-X**
Applies a fill to the active color attribute across the entire mesh using the
current primary color from the brush or unified paint settings.

## Sample Color

Section anchor. ^rst-e97b4c72105bbdee

**UI reference**
:Mode:      Sculpt Mode
:Menu:      **Sculpt → Sample Color**
:Shortcut:  **Shift-X**, **Shift-Ctrl-X**
Samples a color from the viewport and assigns it to the active
[Paint](../brushes/paint.md) brush.

When invoking the operator from a menu (instead of using a shortcut),
you can click and drag across multiple colors to sample their average.

This allows quickly matching the brush color to existing painted details
directly on the model.

- Press **Shift-X** to sample a color at the mouse cursor position.
- Press **Shift-Ctrl-X** to sample the **merged viewport color**,
including lighting, shading, and all visible layers.

The sampled color becomes the primary color of the active Paint brush.

Reference anchor: `bpy.ops.sculpt.set_pivot_position`. ^rst-6d429114eeca1a21

## Set Pivot

Section anchor. ^rst-cddb1317c523e736

**UI reference**
:Mode:      Sculpt Mode
:Menu:      **Sculpt → Set Pivot**
Sets the [Pivot Point](../../../glossary/index.md#^rst-9406642518b2615a) used by the
[Move, Rotate, and Scale](../tools/transforms.md) operators
in Sculpt Mode.

Unlike the pivot point in Object and Edit Modes, the sculpt pivot is independent
of the transform orientation and can be positioned manually or automatically.
It moves together with the mesh when applying sculpt transformations.

**Origin**
Sets the pivot to the object's origin.
**Unmasked**
Sets the pivot to the average position of all unmasked vertices.
**Mask Border**
Sets the pivot to the average position of vertices along the mask boundary.
This is also performed automatically when using the [Expand](expand.md#^rst-f15e772ad955a391) operator.
**Active Vertex**
Sets the pivot to the position of the active vertex.
**Surface **Shift-RMB****
Sets the pivot to the position on the mesh surface under the cursor.

**Tip**
Use **Shift-RMB** to quickly reposition the sculpt pivot on the mesh surface.

**See also**
[Transforming](../introduction/transforming.md)
for more information about transformations in Sculpt Mode.

Reference anchor: `bpy.ops.sculpt.optimize`. ^rst-cc2d3a9cb411d1ab

## Rebuild BVH

Section anchor. ^rst-b31d674e47e92279

**UI reference**
:Mode:      Sculpt Mode
:Menu:      **Sculpt → Rebuild BVH**
Recalculates the [BVH](../../../glossary/index.md#^rst-5b0309494530a34d) used by [Dyntopo](../tool_settings/dyntopo.md)
to improve performance, which might degrade over time while using Dyntopo.

**See also**
For a more general introduction see [Adaptive Resolution](../introduction/adaptive.md).

## Dynamic Topology Toggle

Section anchor. ^rst-d56e4efee8fbe262

Toggles [Dyntopo](../tool_settings/dyntopo.md).

## Transfer Sculpt Mode

Section anchor. ^rst-72ee1dc6d5a46da0

**UI reference**
:Mode:      Sculpt Mode
:Menu:      **Sculpt → Transfer Sculpt Mode**
:Shortcut:  **Alt-Q**
Switches Sculpt Mode from the [Active](../../../glossary/index.md#^rst-ba5d4c21c3e5957a) object to the object under the mouse.
See [bpy.ops.object.transfer_mode](../../../editors/3dview/modes.md#^rst-bb3b5337fb00e0f5) for more information.

**See also**
For a more general introduction see
[Working with Multiple Objects](../introduction/multiple_objects.md).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/editing/sculpt.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/editing/sculpt.html)
