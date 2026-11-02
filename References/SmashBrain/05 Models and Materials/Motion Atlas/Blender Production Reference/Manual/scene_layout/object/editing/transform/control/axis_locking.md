---
title: "Axis Locking"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/editing/transform/control/axis_locking.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/transform/control/axis_locking.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/transform/control/axis_locking.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

# Axis Locking

Section anchor. ^rst-ad2f99fde755ed00

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/scene-layout_object_editing_transform_control_axis-locking_z-axis.png).
> Figure option: :width: 200px
> Figure option: :align: right
Axis locking.

This option limits the transformation to the specified axis.

[Transformations (translation/scale/rotation)](../introduction.md)
in *Object Mode* and *Edit Mode* (as well as extrusions in *Edit Mode*)
can be locked to a particular axis relative to
the current [transform orientation](../../../../../editors/3dview/controls/orientation.md).
By locking a transformation to a particular axis you are restricting transformations to a single dimension.

## Usage

Section anchor. ^rst-684a4c521ac0752b

A locked axis will display in a brighter color than an unlocked axis. For example in the image to the right,
the Z axis is shown in light blue as movement is constrained to this axis. This example, can be achieved in two ways:

### Hotkey

Section anchor. ^rst-6b9d635683b48598

The axis of movement can be changed at any time during transformation by typing **X**, **Y**, **Z**.

### Pointing

Section anchor. ^rst-05f920d3881001af

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/scene-layout_object_editing_transform_control_axis-locking_scale-mmb.png).
Axis constraint in action.

Holding **MMB** after starting a transformation lets you select an axis to constrain to.
A visual option to constrain the translation will be available,
showing the three axes in the 3D Viewport space. A dotted white line is used as a pointer.
The axis of choice to confirm the operation
will depend on the highlighted axis about which the **MMB** is released.

When you already moved the mouse in the desired direction,
pressing **MMB** will lock to the axis which was pointed at.

## Axis Locking Types

Section anchor. ^rst-ab2ef652db8d4c6e

### Axis Locking

Section anchor. ^rst-5d073c6d459625b2

**UI reference**
:Mode:      Object and Edit Modes (move, rotate, scale, extrude)
:Shortcut:  **X**, **Y**, **Z** or **MMB** after moving the mouse in the desired direction.
Axis locking limits the transformation to a single axis (or forbids transformations along two axes).
An object, face, vertex or other selectable item will only be able to move,
scale or rotate in a single dimension.

Reference anchor: `view3d-transform-plane-lock`. ^rst-bad83e55bced5e4b

### Plane Locking

Section anchor. ^rst-878acff11cb14f12

**UI reference**
:Mode:      Object and Edit Modes (move, scale)
:Shortcut:  **Shift-X**, **Shift-Y**, **Shift-Z** or **Shift-MMB**
after moving the mouse in the desired direction.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/scene-layout_object_editing_transform_control_axis-locking_plane-locking.png).
> Figure option: :width: 200px
> Figure option: :align: right
Plane locking.

Plane locking locks the transformation to *two* axes
(or forbids transformations along one axis),
thus creating a plane in which the element can be moved or scaled freely.
Plane locking only affects translation and scaling.

Note that for rotation, both axis and plane locking have the same effect because a rotation is
always constrained around one axis.
*Trackball* type rotations **R R** cannot be locked at all.

### Axis Locking Modes

Section anchor. ^rst-86212466ad19721e

A single key press constrains movement to the current transform orientation selection.
A second key press of the *same* key constrains movement to the corresponding *Global* axis
(except if the transform orientation is set to *Global*, in which case the *Local* orientation is used).
A third key press of the same key removes constraints.

The orientation can be set
in the [Transform Orientation](../../../../../editors/3dview/controls/orientation.md)
selector of the 3D Viewport header.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/transform/control/axis_locking.rst#L106).

For example, if the current transform orientation is set to *Normal*,
pressing **G** to start translation, followed by **Z** will lock translation
in the Z direction relative to the *Normal* orientation, pressing **Z**
again will lock translation to the Z axis relative to the *Global* orientation.
Pressing **Z** again will remove all constraints.
The current mode will be displayed in the left-hand side of the 3D Viewport header.

**Table: Axis locking modes. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/scene-layout_object_editing_transform_control_axis-locking_modes-1.png).
> Figure option: :width: 320px
Z axis locking in Global orientation.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/scene-layout_object_editing_transform_control_axis-locking_modes-2.png).
> Figure option: :width: 320px
Z axis locking in Local orientation.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/scene-layout_object_editing_transform_control_axis-locking_modes-3.png).
> Figure option: :width: 320px
Z axis locking in Global orientation with vertex selection.

**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/scene-layout_object_editing_transform_control_axis-locking_modes-4.png).
> Figure option: :width: 320px
Z axis locking in Normal orientation with vertex selection.

As can be seen in the *Axis locking modes* image,
the direction of the transform also takes into account the selection.

Note that using a locked axis does not prevent you from using the keyboard to enter
[numeric transformation](numeric_input.md) values.

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/transform/control/axis_locking.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/editing/transform/control/axis_locking.html)
