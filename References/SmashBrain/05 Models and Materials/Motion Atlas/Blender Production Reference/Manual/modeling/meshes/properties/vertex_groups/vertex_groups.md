---
title: "Vertex Groups Panel"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/properties/vertex_groups/vertex_groups.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/properties/vertex_groups/vertex_groups.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/properties/vertex_groups/vertex_groups.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Vertex Groups Panel

Section anchor. ^rst-d072ebd649fdd85d

**UI reference**
:Mode:      All Modes
:Panel:     **Object Data tab → Vertex Groups**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_properties_vertex-groups_introduction_panel.png).
> Figure option: :align: right
The Vertex Group panel.

Vertex groups are maintained within the *Object Data* Properties, in the *Vertex Groups* panel.

Reference anchor: `bpy.ops.object.vertex_group_add`. ^rst-c5aaa475eece7883

Reference anchor: `bpy.ops.object.vertex_group_sort`. ^rst-595ea18a30aa03d4

Reference anchor: `bpy.ops.object.vertex_group_copy`. ^rst-9c1a85a61554f3b3

Reference anchor: `bpy.ops.object.vertex_group_copy_to_selected`. ^rst-32ecc789c0aaa2f5

Reference anchor: `bpy.ops.object.vertex_group_remove`. ^rst-b5604dba91889f2d

Reference anchor: `bpy.ops.object.vertex_group_move`. ^rst-84e9363dcf6e2ac5

Reference anchor: `bpy.types.VertexGroups.active_index`. ^rst-3d5c1840c78348ba

**Active Vertex Group**
A [List view](../../../../interface/controls/templates/list_view.md#^rst-30b0b2b861105e66).

**Lock**
Locks the group from being editable. You can only rename or delete the group.

**[icon omitted: add] Add Vertex Group**
Create an empty vertex group.
**[icon omitted: remove] Remove Vertex Group**
Deletes the active vertex group.

**[icon omitted: downarrow_hlt] Vertex Group Specials**
**Sort by Name**
Sorts vertex groups alphabetically.
**Sort by Bone Hierarchy**
**Todo: Add this information.**
**Duplicate Vertex Group**
Add a copy of the active vertex group as a new group.
The new group will be named like the original group with "_copy" appended at the end of its name.
And it will contain associations to exactly the same vertices
with the exact same weights as in the source vertex group.
**Copy Vertex Group to Selected**
Copy all vertex groups to other selected objects provided they have matching indices
(typically this is true for copies of the mesh which are only deformed and not otherwise edited).

**Mirror Vertex Group**
Mirrors weights and/or flips group names.
See [Mirror Vertex Group](../../../../sculpt_paint/weight_paint/editing.md#^rst-6cd61998cd809987) for more information.
**Mirror Vertex Group (Topology)**
Performs the *Mirror Vertex Group* with [bpy.types.Mesh.use_mirror_topology](../../tools/tool_settings.md#^rst-7e87f9a7ee58dfcd) enabled.

**Remove from All Groups**
Unassigns the selected vertices from all (even locked) groups.
After this operation has been performed, the vertices will no longer be contained in any vertex group.
(Not available for locked groups.)
**Clear Active Group**
Remove all assigned vertices from the active group. The group is made empty.
Note that the vertices may still be assigned to other vertex groups of the object.
(Not available for locked groups.)
**Delete All Unlocked Groups**
Remove all vertex groups from the object that are *not* locked.
**Delete All Groups**
Remove all vertex groups from the object.

**Lock All**
Lock all groups.
**Unlock All**
Unlock all groups.
**Lock Invert All**
Invert group locks.

## Editing Vertex Groups

Section anchor. ^rst-7b4f32375b8935cd

**UI reference**
:Mode:      Edit Mode
:Panel:     **Object Data tab → Vertex Groups**
:Menu:      **Vertex → Vertex Groups**
:Shortcut:  **Ctrl-G**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_properties_vertex-groups_vertex-groups_panel-edit.png).
> Figure option: :align: right
Vertex Group panel in Edit or Weight Paint Mode.

When you switch either to Edit Mode or to Weight Paint Mode, vertex weights can be edited.
The same operations are available in the 3D Viewport's
**Vertex → Vertex Groups** menu or **Ctrl-G**.

Reference anchor: `bpy.ops.object.vertex_group_assign`. ^rst-45753b71aca21400

**Assign**
To assign the selected vertices to the active group with the weight as defined in the *Weight* (see below).

Reference anchor: `bpy.ops.object.vertex_group_remove_from`. ^rst-3e50e7e415423110

**Remove**
To remove the selected vertices from the active group (and thus also delete their weight values).
**Select**
To select all vertices contained in the group.
**Deselect**
To deselect all vertices contained in the group.

Reference anchor: `bpy.types.ToolSettings.vertex_group_weight`. ^rst-a8077759f87b4e10

**Weight**
The weight value that gets assigned to the selected vertices.

**Auto Normalize**
Ensure all bone-deforming vertex groups add up to 1.0 while weight painting or assigning to vertices.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/properties/vertex_groups/vertex_groups.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/properties/vertex_groups/vertex_groups.html)
