---
title: "Editing Masks"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: movie_clip/masking/editing.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/masking/editing.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/masking/editing.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Editing Masks

Section anchor. ^rst-666bbba1f10cc288

The tools and panels available to edit masks are the same in both editors.
Editing of mask splines happens in a way similar to editing Bézier curves or paths in GIMP or other curve editors.

**Tip**
To get interactive feedback on the resulting mask,
a Mask node can be connected directly to a Viewer node in the Compositor,
which will then keep updating the compositing result while editing.

## Transform

Section anchor. ^rst-18c5e3f03d93df53

**UI reference**
:Mode:      Mask Mode
:Menu:      **Mask → Transform**
**[Move](../../scene_layout/object/editing/transform/move.md) **G****
Change the location of control points. Control points can also be moved with **LMB**.
The whole spline can be moved by dragging the center dot with **LMB**.
**[Rotate](../../scene_layout/object/editing/transform/rotate.md) **R****
Change the location of control points by rotating about a pivot point.
**[Scale](../../scene_layout/object/editing/transform/scale.md) **S****
Change the location of control points by expanding the distance between points.

**[To Sphere](../../modeling/meshes/editing/mesh/transform/to_sphere.md) **Shift-Alt-S****
Morphs the control points to the shape of a circle.
**[Shear](../../modeling/meshes/editing/mesh/transform/shear.md) **Shift-Ctrl-Alt-S****
Shifts control points along a defined axis so parallel control points move past one another.
**[Push/Pull](../../modeling/meshes/editing/mesh/transform/push_pull.md)**
Moves the control points closer together (Push) or further apart (Pull).

**Scale Feather **Alt-S****
Will scale the feather size.

Reference anchor: `bpy.ops.mask.feather_weight_clear`. ^rst-4857d6be4504f57c

## Clear Feather Weight

Section anchor. ^rst-f4c3be229edd1df2

**UI reference**
:Mode:      Mask Mode
:Menu:      **Mask → Clear Feather Weight**
Resets the feather weight to zero.

Reference anchor: `bpy.ops.mask.cyclic_toggle`. ^rst-1ad207b68a93cbf4

## Toggle Cyclic

Section anchor. ^rst-81ea189ef1d4702f

**UI reference**
:Mode:      Mask Mode
:Menu:      **Mask → Toggle Cyclic**
:Shortcut:  **Alt-C**
Toggle to create a closed curve or open it again.
Close the mask by joining the last control point to the first.

Reference anchor: `bpy.ops.mask.handle_type_set`. ^rst-7d26b177902a15f0

## Set Handle Type

Section anchor. ^rst-22f440084747bf3c

**UI reference**
:Mode:      Mask Mode
:Menu:      **Mask → Set Handle Type**
:Shortcut:  **V**
Set handle type for selected spline points.

Reference anchor: `bpy.ops.mask.normals_make_consistent`. ^rst-5bb6d1e1d73fa40b

## Recalculate Handles

Section anchor. ^rst-c68960caa9817870

**UI reference**
:Mode:      Mask Mode
:Menu:      **Mask → Recalculate Handles**
:Shortcut:  **Shift-N**
Make normals (handle directions) consistent.

Reference anchor: `bpy.ops.mask.switch_direction`. ^rst-04dc077ddb315cce

## Switch Direction

Section anchor. ^rst-d1f4cd8f8d8f5eb5

**UI reference**
:Mode:      Mask Mode
:Menu:      **Mask → Switch Direction**
Switch Direction handle directions in/out.

Reference anchor: `bpy.ops.mask.copy_splines`. ^rst-aedb849d54b395a0

Reference anchor: `bpy.ops.mask.paste_splines`. ^rst-51ff845084e8ebb3

## Copy Paste

Section anchor. ^rst-897f6084380a30d2

**Todo: Add this information.**
Reference anchor: `bpy.ops.mask.parent_clear`. ^rst-91596c9f5282365d

## Clear Parent

Section anchor. ^rst-7dbf63864c095a84

**UI reference**
:Mode:      Mask Mode
:Menu:      **Mask → Clear Parent**
:Shortcut:  **Alt-P**
Clears any parenting relationship for the selected spline points.

Reference anchor: `bpy.ops.mask.parent_set`. ^rst-850629ec8d17dc2a

## Make Parent

Section anchor. ^rst-fe8b8a41c651b1e5

**UI reference**
:Mode:      Mask Mode
:Menu:      **Mask → Make Parent**
:Shortcut:  **Ctrl-P**
Parents one or more selected spline points to the active motion tracker.

Reference anchor: `bpy.ops.mask.shape_key_clear`. ^rst-1a7dcf8a1c8c5b3c

Reference anchor: `bpy.ops.mask.shape_key_insert`. ^rst-47698092ebfc4526

## Animation

Section anchor. ^rst-4b901f507754c9a8

**UI reference**
:Mode:      Mask Mode
:Menu:      **Mask → Animation**
Masks can be animated with the shape keying system.
This can be useful when there are not enough good feature points to track in the footage,
or the mask is not based on footage.
Mask animation timing can be edited from the *Dope Sheet's* [Mask Mode](../../editors/dope_sheet/modes/mask.md#^rst-0009bb6a1c587910).

**Insert Shape Key **I****
Will insert a shape key for the active mask layer at the current frame.
This works on the level of mask layers,
so inserting a shape key will keyframe all the splines and points contained in it.
**Clear Shape Key **Alt-I****
Will clear the shape key for the active mask layer at the current frame.
**Feather Reset Animation**
Resets the feather offset across all animated frames.
**Re-Key Points of Selected Shapes**
Re-interpolate selected points on across the range of keys selected in the *Dope Sheet*.

Reference anchor: `bpy.ops.mask.hide_view_clear`. ^rst-76884ada5e0e1dc8

Reference anchor: `bpy.ops.mask.hide_view_set`. ^rst-4c74a8c2e8f5c601

## Show/Hide

Section anchor. ^rst-9dbfd3aa7e20753f

**UI reference**
:Mode:      Mask Mode
:Menu:      **Mask → Show/Hide**
- Hide Selected **H**
- Hide Unselected **Shift-H**
- Clear Restricted View **Alt-H**

Reference anchor: `bpy.ops.mask.delete`. ^rst-eccd2e62f14bcb5f

## Delete

Section anchor. ^rst-c5685014d62b803b

**UI reference**
:Mode:      Mask Mode
:Menu:      **Mask → Delete**
:Shortcut:  **X**
Removes control points.

Reference anchor: `bpy.ops.mask.slide_spline_curvature`. ^rst-dce4be6436078d19

Reference anchor: `bpy.ops.mask.add_vertex_slide`. ^rst-115b5a37a99ba095

Reference anchor: `bpy.ops.mask.add_feather_vertex_slide`. ^rst-389be9955c8489a8

## Miscellaneous

Section anchor. ^rst-c5cd0bbd9e33d5b8

**Slide Spline Curvature **LMB****
Moves the curve and/or control points by clicking on them and dragging.

**Add Vertex and Slide **Ctrl-LMB****
Inserts new control points and defines handle orientations by a continued mouse drag.
If the last point was selected, double-click will also close the curve.

**Add Feather Vertex and Slide **Shift-Ctrl-LMB****
Inserts new feather control points that can be transformed independently of the main spline curve.
If no feather mask is in use this will create a basic feather mask to the curve.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/masking/editing.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/movie_clip/masking/editing.html)
