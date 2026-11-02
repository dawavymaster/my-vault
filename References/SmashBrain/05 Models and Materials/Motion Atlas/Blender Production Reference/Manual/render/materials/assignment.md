---
title: "Assignment"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/materials/assignment.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/assignment.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/assignment.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Assignment

Section anchor. ^rst-3758efdbc15626c6

**UI reference**
:Panel:     **Material → Material Slots**
Materials are data-blocks that can be created and then assigned to one or more objects.
An object can also have multiple materials assigned in different material slots,
which correspond to different parts of an object. If a smooth transition between
materials is desired, then mixing shader nodes with a [Mix shader](../shader_nodes/shader/mix.md)
is a better solution.

Reference anchor: `bpy.types.MaterialSlot`. ^rst-4e7d3faf2c55032c

## Material Slots

Section anchor. ^rst-1acd770d5b9d7cee

Material slots link materials to objects and meshes.
By default objects only have a single material slot, which assigns a material to the entire object.
If different parts of the mesh need different materials, multiple material slots can be created.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_materials_assignment_panel-object-mode.png).
Material slots panel.

### Slot List

Section anchor. ^rst-3a295c26b84229ff

The object's material slots and active material displayed in a [List View](../../interface/controls/templates/list_view.md#^rst-30b0b2b861105e66).

Reference anchor: `bpy.ops.object.material_slot_add`. ^rst-8a99e7df64afe542

**[icon omitted: add] (Add Material Slot)**
Add a new material slot on the object.

Reference anchor: `bpy.ops.object.material_slot_remove`. ^rst-fbae13803e1e536e

**[icon omitted: remove] (Remove Material Slot)**
Remove a material slot from the object.

Reference anchor: `bpy.ops.material.copy`. ^rst-6f131ca28e84f84c

**[icon omitted: downarrow_hlt] (Material Specials)**
**Copy Material**
Copy material shader nodes and settings to clipboard.

Reference anchor: `bpy.ops.material.paste`. ^rst-c89ad9d0ee41c599

**Paste Material**
Paste material shader nodes and settings from clipboard.

**Copy Material to Selected**
Copy the same material assignment from the active to other selected objects.

**Remove Unused Slots**
Removes all material slots not assigned to the object.

Reference anchor: `bpy.ops.object.material_slot_remove_all`. ^rst-1a24e8dc0402ba2c

**Remove All Materials**
Clears all material slots from the active object.
The material data-blocks remain available in the blend file but are no longer assigned.

### Data-Block

Section anchor. ^rst-f4d97fcd3af0e33b

Reference anchor: `bpy.ops.material.new`. ^rst-79ab2609515a6400

**Material**
The Material [Data-Block Menu](../../interface/controls/templates/data_block.md#^rst-00f0f25bd9d2ab5a) for the selected material slot.
Here new materials can be created, or existing materials can to the material slot.

Reference anchor: `bpy.types.MaterialSlot.link`. ^rst-eb704a630ebfe658

**Link**
Specifies whether the material is to be linked to the object or to the object data.

The Link selector has two choices, Data and Object.
These two menu choices determine whether the material is linked to the object or to the data
(e.g. a mesh or curve). The Data menu item determines that this material will be linked to the mesh's
data-block which is linked to the object's data-block.
The Object menu item determines that the material will be linked to the object's data-block directly.

This has consequences of course. For example, different objects may share the same mesh data-block.
Since this data-block defines the shape of the object any change in Edit Mode
will be reflected on all of those objects.
Moreover, anything linked to that mesh data-block will be shared by every object that shares that mesh.
So, if the material is linked to the mesh, every object will share it.

On the other hand, if the material is linked directly to the object data-block, the objects can have
different materials and still share the same mesh.

Short explanation: If connected to the object, you can have several instances of the same Object Data using
different materials. If linked to mesh data, you cannot.
See [Data System](../../files/introduction.md) for more information.

### Edit Mode

Section anchor. ^rst-6211210be8ac8da4

To assign materials to different parts of a mesh, enter Edit Mode on the mesh.
Additional buttons will then appear in the material slots panel.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_materials_assignment_panel-edit-mode.png).
Material slots panel in Edit Mode.

Reference anchor: `bpy.ops.object.material_slot_assign`. ^rst-ca88fb5e37817037

**Assign**
Assign active material slot and material to the selected faces in the mesh,
strokes in a Grease Pencil, and similar for other object types.

Reference anchor: `bpy.ops.object.material_slot_select`. ^rst-0a2fd6af4430793e

**Select**
Select faces assigned to the active material slot.

Reference anchor: `bpy.ops.object.material_slot_deselect`. ^rst-77b055689308a9f8

**Deselect**
Deselect faces assigned to the active material slot.

## Reusing Existing Materials

Section anchor. ^rst-7f6c39d550b7173d

Blender is built to allow you to reuse *anything*, including material settings,
between many objects. Instead of creating duplicate materials,
you can simply reuse an existing material.
There are several ways to do this using the Material's data-block menu:

*Single Object* -- With the object selected, click the sphere located to the left of the Material name.
A pop-up appears showing all the materials available in the current blend-file.
To use one, just click on it.

**Tip: Searching for Materials**
The search field at the bottom of the material list allows you to search the names in the list.
For example, by entering "wood" all existent materials are filtered so that
only materials containing "wood" are displayed in the list.

*Multiple Objects* -- In the 3D Viewport, with **Ctrl-L**
you can quickly link all selected objects to the material (and other aspects)
of the [active object](../../scene_layout/object/selecting.md#^rst-962a2335bc64a6e2).
Very useful if you need to set a large number of objects to the same material;
just select all of them,
then the object that has the desired material, and **Ctrl-L** links them to that "parent".

## Deleting a Material

Section anchor. ^rst-c1432b7446b99b12

To delete a material, select the material and click X in the Available Materials List entry.

Although the material will seem to disappear immediately,
the Delete action can depend on how the material is used elsewhere.

If the material is linked to the object and there are other objects which use this material,
then the material will be removed from that object (but remain on all its other objects).

If the "Fake User" button has been lit in the Available Materials list,
then the material will be retained when the file is saved, even if it has no users.

Only if it has 0 "real" users, and no "Fake" user, will the material be permanently deleted.
Note that it will still remain in the Materials list until the blend-file is saved,
but will have disappeared when the file is reloaded.

Reference anchor: `bi-multiple-materials`. ^rst-b689ea0f1a868cf4

## Multiple Materials

Section anchor. ^rst-e4312eca93575ff4

Normally, different colors or patterns on an object are achieved by adding textures to your materials.
However, in some applications you can obtain multiple colors on an object by assigning
different materials to the individual faces of the object.

To apply several materials to different faces of the same object,
you use the Material Slots options in the Materials header panel.

The workflow for applying a second material to some faces of an object covered by
a base material is as follows:

1. In Object Mode, create a base material.
1. Go into Edit Mode and Face Select (a new list will appear below
    the Active Material list with *Assign*, *Select*, *Deselect* buttons).
1. Select the faces to be colored with the second material.
1. In the Object Material Slots list, [create a new slot](assignment.md#^rst-79ab2609515a6400) or select an existing material.
1. Click the *Assign* button, and the material will appear on the selected object faces.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/assignment.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/materials/assignment.html)
