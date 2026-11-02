---
title: "Rotate"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/editing/transform/rotate.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/transform/rotate.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/transform/rotate.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.transform.rotate`. ^rst-a9102deda7ca4949

# Rotate

Section anchor. ^rst-5c4f19f4aa52cba8

**UI reference**
:Mode:      Object and Edit Modes
:Menu:      **Object/Mesh/Curve/Surface → Transform → Rotate**
:Shortcut:  **R**
Rotation changes the orientation of the selected elements (vertices, edges,
faces, objects, etc.) around the current
[Pivot Point](../../../../editors/3dview/controls/pivot_point/index.md).
Depending on the selected pivot point, elements rotate around their own origins,
the median point of the selection, the active element, the 3D Cursor, or another
reference point.

The angle of rotation is displayed in the header of the 3D Viewport while the
operation is active.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/scene-layout_object_editing_transform_rotate_display-values.png).
Rotation values.

During the operation, you can constrain the rotation to an axis by pressing
**X**, **Y**, or **Z**, or constrain it to an axis of the current
[Transform Orientation](../../../../editors/3dview/controls/orientation.md) by pressing
the same key a second time.

Rotation can also be entered numerically by typing an angle. Positive values
rotate counterclockwise around the chosen axis, while negative values rotate clockwise.

**See also**
Using a combination of shortcuts gives you more control over transformations.
See [Transform Control](control/index.md).

### Options
**Angle**
The angle to rotate the selected elements.

**Axis**
Constrains the rotation to one or more axes.

**Orientation**
Specifies the transform orientation used for axis constraints.
See [Transform Orientations](../../../../editors/3dview/controls/orientation.md) for more information.

**Proportional Editing**
Rotates nearby geometry with a falloff based on the proportional editing settings.
See [Proportional Editing](../../../../editors/3dview/controls/proportional_editing.md) for more information.

Reference anchor: `bpy.ops.transform.trackball`. ^rst-3d18a49cabbd59be

## Trackball Rotation

Section anchor. ^rst-df9e2132532376e2

**UI reference**
:Mode:      Object and Edit Modes
:Shortcut:  **R R**
*Trackball Rotation* rotates the selection freely around the viewport's
horizontal and vertical axes, similar to rolling a virtual trackball. This
allows multiple axes to be rotated simultaneously without first choosing a
rotation axis.

Moving the mouse horizontally rotates around the viewport's vertical axis,
while moving it vertically rotates around the viewport's horizontal axis. The
combined movement determines the final rotation.

Like the standard Rotate operator, Trackball Rotation supports numeric input,
axis constraints, and proportional editing.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/transform/rotate.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/editing/transform/rotate.html)
