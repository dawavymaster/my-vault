---
title: "Bone Collections"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/properties/bone_collections.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/properties/bone_collections.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/properties/bone_collections.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.BoneCollection`. ^rst-1b8560ee3cc908c4

# Bone Collections

Section anchor. ^rst-8d3ab34c2a4fe766

**Note**
Bone Collections were introduced in Blender 4.0 as replacement of Armature
Layers and Bone Groups. [Bone colors](../bones/properties/display.md#^rst-39ab28306eec9e50) are now
managed directly on the bone.

**UI reference**
:Mode:      Object, Pose, and Edit Modes
:Panel:     **Properties → Armature → Bone Collections**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_properties_bonecollections_panel.png).
The Bone Collections panel in the Armature properties.

This panel contains a [ui-tree-view](../../../interface/controls/templates/tree_view.md#^rst-b663a8f3cd5bcbb1) to manage
[Bone Collection](../bones/bone_collections.md)
From this panel, Bone Collections can be created, deleted, re-arranged, and more.

Collections can be renamed by double clicking on the name, or right clicking and selecting *Rename*.
To nest a collection inside an existing collection, click and drag the name onto another collection's name.
Child collection can also be made by **RMB** and selecting "Add Child Collection".

To the right of the name gives a few controls of the collection:

Reference anchor: `bpy.types.BoneCollection.is_visible`. ^rst-f242938286975f2d

**Visible (Eye)**
Bones in this collection will be visible in the 3D Viewport.

Reference anchor: `bpy.types.BoneCollection.is_solo`. ^rst-958eaff1336eb171

**Solo (Star)**
Show only this bone collection, and others also marked as "solo".

Further more, collection that are not empty will have a dot to indicate the collection has bones assigned to it.

**Tip**
The Bone Properties panel gives a slightly different view on the bone's collections. See
[Bone Relations](../bones/properties/relations.md).

## Specials

Section anchor. ^rst-c84c0a9875520adb

**Show All**
Unhides any hidden bone collections.

Reference anchor: `bpy.ops.armature.collection_unsolo_all`. ^rst-fafba7b9d04d9d75

**Un-Solo All**
Clear the 'solo' setting on all bone collections

Reference anchor: `bpy.ops.armature.collection_remove_unused`. ^rst-34ea09308ab8e06f

**Remove Unused**
Remove all bone collections that have neither bones nor children.
This is done recursively, so bone collections that only have unused children are also removed.

## Assign & Select

Section anchor. ^rst-c991d3660a23aaa7

**UI reference**
:Mode:      Pose, and Edit Modes
:Panel:     **Properties → Armature → Bone Collections**
:Menu:      **Pose → Bone Collections → ...**
Reference anchor: `bpy.ops.armature.collection_assign`. ^rst-43168632f7fe26b8

**Assign**
Assigns the selected bones to the active bone collection.

Reference anchor: `bpy.ops.armature.collection_unassign`. ^rst-1b5e199f4c28a119

**Remove**
Removes the selected bones from the active bone collection.

Reference anchor: `bpy.ops.armature.collection_select`. ^rst-8b135bdbda800fc5

**Select**
Selects the bones in the active bone collection.

Reference anchor: `bpy.ops.armature.collection_deselect`. ^rst-0a95c2e036052b8d

**Deselect**
Deselects the bones in the active bone collection.

**Note**
Individual bones can also be unassigned from their collections via the
[Bone Relations panel](../bones/properties/relations.md#^rst-80eb9f9f39906daf).

**Tip**
For setting up custom selection sets of bones, take a look at the *Selection
Sets* add-on. It is bundled with Blender.

Reference anchor: `moving_bones_between_collections`. ^rst-179bebc8b640bf30

## Moving Bones between Collections

Section anchor. ^rst-a17313a1836e1447

Blender should be in *Edit Mode* or *Pose Mode* to move bones between collections.
Note that as with objects, bones can be assigned to in several collections at once.

Reference anchor: `bpy.ops.armature.move_to_collection`. ^rst-ee157767ee77b2a0

**Move to Bone Collection**
Shows a list of the Armature's *editable* bone collections. Choosing a bone
collection unassign the selected bones from all other bone collections, then
assigns them to the chosen one.

Available as **Pose → Move to Collection** (*Pose Mode*)
**Armature → Move to Collection** (*Edit Mode*), and **M** (either mode).

**Bone Collections**
Shows a list of the Armature's *editable* bone collections. The collections
that the active bone is assigned to are prefixed with a `-`, and choosing
those will unassign all selected bones from that collection. Similarly,
choosing a bone collection prefixed with a `+` will assign all selected bones
to that collection.

Available as **Pose → Bone Collections** (*Pose Mode*)
**Armature → Bone Collections** (*Edit Mode*), and **Shift-M** (either mode).

**Note**
The above operators will only show the *editable* bone collections. When the
Armature is linked, its bone collections will be *read-only*. New bone
collections can still be added via library overrides; only those will be
editable.

See [Library Overrides of Bone Collections](../bones/bone_collections.md#^rst-4be0c36813bbee78).

## Custom Properties

Section anchor. ^rst-639c8e1281cf8d46

Create and manage your own properties to store data in the Bone Collection's data-block.
See the [Custom Properties](../../../files/custom_properties.md#^rst-180c031bb6ccd1fb) page for more information.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/properties/bone_collections.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/properties/bone_collections.html)
