---
title: "Transform Orientation"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/3dview/controls/orientation.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/controls/orientation.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/controls/orientation.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.TransformOrientation`. ^rst-43fe3ff6a818d97c

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/controls/orientation.rst#L2).

# Transform Orientation

Section anchor. ^rst-78844cd8e16d1e7c

**UI reference**
:Mode:      Object and Edit Modes
:Panel:     **Header → Transform Orientation**
:Shortcut:  **Comma**
The *Transform Orientation* determines the orientation of the
[Object Gizmo](../display/gizmo.md).
Changing this orientation can make it easier to perform
transformations in the direction you want.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_orientation_demo.png).
> Figure option: :align: center
With the default Global transform orientation (left) it's tricky to
move the plane in the direction it's facing, but with Local (right)
it's easy.

The Transform Orientation can be changed using a
selector in the 3D Viewport's header:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_orientation_menu.png).
Transform Orientation selector.

The orientation can also be changed temporarily while performing
a hotkey-based transformation with
[axis locking](../../../scene_layout/object/editing/transform/control/axis_locking.md).
For example, if you first press **G** to start moving an object,
then **X** to lock to the orientation's X axis, and finally **X** a second time,
you'll get a lock to an alternative orientation:
the Local orientation if it was Global previously, and the Global orientation
otherwise.

In addition to the builtin orientations,
you can also define your own (see [Custom Orientations](orientation.md#^rst-b04424793131e28b) below).

Reference anchor: `bpy.types.TransformOrientationSlot.type`. ^rst-54fba7c470fa955d

## Orientations

Section anchor. ^rst-bff2b938a50cf46d

**Global**
Align the transformation axes to world space.
The world axes are shown by the [Navigation Gizmo](../navigate/introduction.md#^rst-ebbf9430503b87e9)
in the top right corner of the viewport, as well as the *Grid Floor*.

**Local**
Align the transformation axes to the active object's orientation.

**Normal**
In Edit Mode, orient the transformation axes so that the Z axis of the gizmo
matches the average [Normal](../../../modeling/meshes/editing/mesh/normals.md)
of the selected elements.

In Object Mode, this is equivalent to *Local* orientation.

**Gimbal**
Orient the transformation axes to visualize the workings of the object's
[Rotation Mode](../../../scene_layout/object/properties/transforms.md#^rst-92466205fa6b7428).
This is specifically useful for the Euler modes,
where the object is rotated one axis at a time: the rotation axes don't
stay perpendicular to each other and might even overlap, a phenomenon
known as [Gimbal Lock](../../../glossary/index.md#^rst-adba3123d0268ca5) that complicates animation.

**View**
Align the transformation axes to the view (meaning they change as you orbit around):

  - X: Left/Right
  - Y: Up/Down
  - Z: Towards/Away from the screen

**Cursor**
Align the transformation axes to the [3D Cursor](../3d_cursor.md).

**Parent**
Align the transformation axes to the [Parent](../../../scene_layout/object/editing/parent.md).

### Examples

Section anchor. ^rst-9f67386281554802

**Table: Cube with the rotation gizmo active in multiple transform orientations. — structured rows**
Table option: :widths: 1 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_orientation_manipulator-global-1.png).
Default cube with Global transform orientation selected.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_orientation_manipulator-global-2.png).
Rotated cube with Global orientation, gizmo has not changed.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_orientation_manipulator-local.png).
Local orientation, gizmo matches the object's rotation.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_orientation_manipulator-normal.png).
Normal orientation, in Edit Mode.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_orientation_manipulator-gimbal.png).
Gimbal transform orientation.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_orientation_manipulator-view.png).
View transform orientation.
**Row 3**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_orientation_manipulator-parent.png).
Parent transform orientation. Cube parented to rotated empty.

**Column 2:**
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/controls/orientation.rst#L123).

**Column 3:**
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/controls/orientation.rst#L125).

Reference anchor: `bpy.types.TransformOrientation.name`. ^rst-a7b47d6e6bc6a4de

Reference anchor: `bpy.ops.transform.delete_orientation`. ^rst-2e51c49d1d8e7c8e

### Custom Orientations

Section anchor. ^rst-b04424793131e28b

**UI reference**
:Mode:      Object and Edit Modes
:Panel:     **Header → Transform Orientation**
You can define custom transform orientations using objects or mesh elements.
Custom orientations defined from an object use the *Local* orientation of that object,
whereas those defined from mesh elements (vertices, edges, faces)
use the average *Normal* orientation of those elements.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_orientation_custom.png).
Transform Orientation panel.

The *Transform Orientation* panel, found in the header of the 3D Viewport,
can be used to select, add, remove, and rename transform orientations.

The default name for these orientations is derived from the selection.
If it's an object it will take that object's name,
if it's an edge it will be titled "Edge", and so on.

Reference anchor: `bpy.ops.transform.create_orientation`. ^rst-a58524baae278ee3

#### Create Orientation

Section anchor. ^rst-9bc069053573571d

To create a custom orientation, select an object or mesh element(s) and
click the "+" button in the *Transform Orientation* panel.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_orientation_custom-name.png).
Create Orientation [bpy.ops.screen.redo_last](../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel.

Right after creating the orientation,
the *Create Orientation* [bpy.ops.screen.redo_last](../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel gives a few options:

**Name**
Text field for naming the new orientation.
**Use View**
The new orientation will be aligned to the view space.
**Use After Creation**
The new orientation stays selected.
**Overwrite Previous**
If the new orientation is given an existing name, a suffix will be added
to its name to avoid overwriting the existing orientation,
unless *Overwrite Previous* is checked, in which case it will be overwritten.

#### Delete Orientation

Section anchor. ^rst-61e00838c1c08542

To delete a custom orientation, simply select it and click the × button.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/controls/orientation.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/3dview/controls/orientation.html)
