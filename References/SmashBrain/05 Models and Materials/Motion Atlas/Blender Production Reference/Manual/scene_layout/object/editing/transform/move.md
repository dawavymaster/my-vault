---
title: "Move"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/editing/transform/move.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/transform/move.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/transform/move.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.transform.translate`. ^rst-9c5228ff1b25c4a1

# Move

Section anchor. ^rst-883ea003edc6916b

**UI reference**
:Mode:      Object Mode, Edit Mode, and Pose Mode
:Menu:      **Object/Mesh/Curve/Surface → Transform → Move**
:Shortcut:  **G**
In Object Mode, the move option lets you move objects.
Translation means changing location of objects. It also lets you move any elements
that make up the object within the 3D space of the active 3D Viewport.

Pressing **G** activates "Move" transformation mode. The selected object
or element then moves freely according to the mouse pointer's location and camera.
To confirm the action, press **LMB**.
While moving items, the amount of change along the X, Y, and Z axis is displayed in the header of the 3D Viewport.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/scene-layout_object_editing_transform_move_display-values.png).
Translation Display.

**Tip**
Moving an object in Object Mode changes the object's origin.
Moving the object's vertices/edges/faces in Edit Mode does not change the object's origin.

**See also**
Using a combination of shortcuts gives you more control over your transformation.
See [Transform Control](control/index.md).

### Options
**Move X, Y, Z**
The amount to move the selection on the respective axis.

**Orientation**
Aligns the transformation axes to a specified orientation constraint.
See [Transform Orientations](../../../../editors/3dview/controls/orientation.md) for more information.

**Proportional Editing**
The extruded face will affect nearby geometry.
See [Proportional Editing](../../../../editors/3dview/controls/proportional_editing.md) for a full reference.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/transform/move.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/editing/transform/move.html)
