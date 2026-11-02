---
title: "Parenting"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/bones/editing/parenting.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/editing/parenting.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/editing/parenting.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.armature.parent_set`. ^rst-52ef6cc5f11e2b44

Reference anchor: `bpy.ops.armature.parent_clear`. ^rst-b218da3b4fd9fe4e

# Parenting

Section anchor. ^rst-0402ec6898b04cea

**UI reference**
:Mode:      Edit Mode
:Menu:      **Armature → Parent**
:Panel:     **Properties → Bones → Relations**
:Shortcut:  **Ctrl-P**, **Alt-P**
You can edit the relationships between bones (and hence create/modify the chains of bones)
both from the 3D Viewport and the Properties. Whatever method you prefer,
it's always a matter of deciding, for each bone, if it has to be parented to another one,
and if so, if it should be connected to it.

To parent and/or connect bones, you can:

In the *3D Viewport*, select the bone and *then* its future parent, and press **Ctrl-P**
(or **Armature → Parent → Make Parent...**).
In the small *Make Parent* menu that pops up, choose *Connected*
if you want the child to be connected to its parent, else click on *Keep Offset*.
If you have selected more than two bones, they will all be parented to the last selected one.
If you only select one already-parented bone, or all selected bones are already parented to the last selected one,
your only choice is to connect them, if not already done.
If you select only one non-parented bone, you will get the *Need selected bone(s)* error message...

**Note**
With this method, the newly-children bones will not be scaled nor rotated --
they will just be moved if you choose to connect them to their parent's tip.

In the *Properties*, Bones tab, for each selected bone,
you can select its parent in the *Parent* data ID to the upper right corner of its Relations panel.
If you want them to be connected, just enable the checkbox to the right of the list.

**Note**
With this method, the tip of the child bone will never be moved --
so if *Connected* is enabled, the child bone will be completely transformed by the operation.

**Table: Parenting example. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_editing_parenting_start.png).
The starting armature, with Bone.005 parented and connected to Bone.004.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_editing_parenting_unconnected.png).
Bone.005 re-parented to Bone.002, but not connected to it
(same result, using either **Ctrl-P 2** in 3D Viewport, or the Bones tab settings).

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_editing_parenting_connected.png).
Bone.005 parented and connected to Bone.002, using **Ctrl-P 1** in 3D Viewport.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_editing_parenting_data-id.png).
Bone.005 parented and connected to Bone.002.

Using the Parent data ID of Bone.005 Relations panel.

To disconnect and/or free bones, you can:

- In a 3D Viewport, select the desired bones, and press **Alt-P**
(or **Armature → Parent → Clear Parent...**).
In the small *Clear Parent* menu that pops up, choose *Clear Parent* to completely free all selected bones,
or *Disconnect Bone* if you just want to break their connections.
- In the Properties, *Bones* tab, for each selected bone, you can select no parent
in the *Parent* data ID of its Relations panel, to free it completely.
If you just want to disconnect it from its parent, disable the *Connected* checkbox.

Note that relationships with non-selected children are never modified.

Reference anchor: `bpy.ops.armature.assign_to_collection`. ^rst-6e0f219fad2860c4

## Bone Collections

Section anchor. ^rst-d80e136d63e94975

**UI reference**
:Mode:      Edit Mode, Pose Mode
:Menu:      **Armature → Bone Collections**, **Pose → Bone Collections**
Manages the [bpy.types.BoneCollection](../../properties/bone_collections.md#^rst-1b8560ee3cc908c4) the bone is assigned to.

**Move to Collection **M****
Move bones to a collection.

**Assign to Collection **Shift-M****
Assign all selected bones to a collection, or unassign them,
depending on whether the active bone is already assigned or not.

----------

Reference anchor: `bpy.ops.armature.collection_show_all`. ^rst-d6900b02e700f4a2

**Show All **Ctrl-AccentGrave****
Unhides any hidden bone collections.

Reference anchor: `bpy.ops.armature.collection_create_and_assign`. ^rst-363efb8396725ab6

**Assign to new Collection**
Assigns the selected bones to a new collection named "New Collection".
This collection can be renamed in the [bpy.types.BoneCollection](../../properties/bone_collections.md#^rst-1b8560ee3cc908c4) panel of the Armature properties.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/editing/parenting.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/bones/editing/parenting.html)
