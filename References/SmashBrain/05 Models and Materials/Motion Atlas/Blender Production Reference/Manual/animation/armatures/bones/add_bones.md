---
title: "Adding Bones"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/bones/add_bones.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/add_bones.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/add_bones.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Adding Bones

Section anchor. ^rst-b0537ef5c4c0014c

Bones can be added to an armature in Edit Mode.

Reference anchor: `bpy.ops.armature.bone_primitive_add`. ^rst-940f5c885939b6af

## Single Bone

Section anchor. ^rst-9901f8b625f772d4

**UI reference**
:Mode:      Edit Mode
:Menu:      **Add → Single Bone**
:Shortcut:  **Shift-A**
In the 3D Viewport, **Shift-A** to add a new bone to your armature.

By default this bone will be:

- One unit in length.
- Oriented towards the global Z axis.
- With its root placed at the 3D cursor position.
- Have no parent/child relationship with any other bone.
- Have its [bpy.types.Bone.use_deform](properties/deform.md#^rst-8df603687ef705e5) option enabled

It is also possible to edit the parameters of the bone in the [redo panel](../../../interface/undo_redo.md#^rst-aef268894086f8e8)
when creating it.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_add_bone_redo_panel.png).
Add Bone redo panel.

## Options

Section anchor. ^rst-574fa9b6f10f5212

**Name**
Name of the newly created bone.

**Space**
Coordinate system used when creating the new bone.

**:Object:**
Creates the bone using the armature object's local space.

**:World:**
Creates the bone using world space coordinates.

**Align**
Orientation used for the newly created bone.

- :Up: Aligns the bone so its main axis points upward along the positive Z axis of the selected space.
- :Axes: Aligns the bone axes to match the selected coordinate system.
:3D Cursor: Aligns the bone to the orientation of the 3D Cursor.
- :Viewport: Aligns the bone to the current viewport orientation.

**Length**
Length of the newly created bone.

This also scales the initial B-Bone and envelope display size proportionally to the bone length.

See [bpy.types.EditBone.length](properties/transform.md#^rst-f087d44671a09172).

**Deform**
Enables the bone to deform geometry.

Disable this when creating control bones that should not affect mesh deformation.

See [bpy.types.EditBone.use_deform](properties/deform.md#^rst-59714d7048da5a0f).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/add_bones.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/bones/add_bones.html)
