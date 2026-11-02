---
title: "Assigning a Vertex Group"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/properties/vertex_groups/assigning_vertex_group.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/properties/vertex_groups/assigning_vertex_group.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/properties/vertex_groups/assigning_vertex_group.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Assigning a Vertex Group

Section anchor. ^rst-ad8818aaf4437175

## Creating Vertex Groups

Section anchor. ^rst-c01b0384dd08918a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_properties_vertex-groups_assigning-vertex-group_empty.png).
> Figure option: :align: right
Empty Vertex Groups panel.

Vertex groups are maintained within the *Object Data* tab (1) in the Properties.
As long as no vertex groups are defined (the default for new mesh objects),
the panel is empty (2).

You create a vertex group by **LMB** on the [icon omitted: add] button on the right panel border (3).
Initially the group is named "Group" (or "Group.nnn" when the name already exists) and
gets displayed in the panel (2) (see next image).

> Source layout/condition: `container lead`. Content below is preserved without Sphinx layout/conditional evaluation.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/properties/vertex_groups/assigning_vertex_group.rst#L24).

### Vertex Groups Panel Controls

Section anchor. ^rst-3407bbbb8535e93d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_properties_vertex-groups_vertex-groups_panel-edit.png).
> Figure option: :align: right
One vertex group.

Once a new vertex group has been added, the new group appears
in the Vertex Groups panel. There you find three clickable elements:

**Group Name**
The group name can be changed by double-clicking **LMB** on the name itself.
Then you can edit the name as you like.

**Filter (arrow icon)**
When the little arrow icon in the left lower corner is clicked, a new row opens up
where you can enter a search term. This becomes handy when the number of
vertex groups gets big.

**Drag Handle**
If you have a large number of vertex groups and you want to see more
than a few groups, you can **LMB** on the small drag handle to make
the vertex groups list larger or smaller.

**Active Group**
When a vertex group is created,
then it is also automatically marked as the *Active Group*.
This is indicated by setting the background of the panel entry
to a light gray color. If you have two or more groups in the list,
then you can change the active group by **LMB** on
the corresponding entry in the Vertex Groups panel.

## Deleting Vertex Groups

Section anchor. ^rst-50eade0d39f5a1d8

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_properties_vertex-groups_assigning-vertex-group_delete.png).
> Figure option: :align: right
Delete a vertex group.

You delete a vertex group by first making it the active group
(select it in the panel) and then **LMB**
the [icon omitted: remove] button at the right panel border.

Deleting a vertex group only deletes the vertex assignments to the group.
The vertices themselves are not deleted.

## Locking Vertex Groups

Section anchor. ^rst-840cb51822a2134a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_properties_vertex-groups_assigning-vertex-group_lock.png).
> Figure option: :align: right
Lock a vertex group.

Right after creation of a vertex group,
an open padlock icon shows up on the right side of the list entry.
This icon indicates that the vertex group can be edited.
You can add vertex assignments to the group or remove assignments from the group.
And you can change it with the weight paint brushes, etc.

When you click on the icon,
it changes to a closed padlock icon and all vertex group modifications get disabled.
You can only rename or delete the group, and unlock it again.
No other operations are allowed on locked vertex groups,
thus all corresponding buttons become disabled for locked vertex groups.

## Working with Content of Vertex Groups

Section anchor. ^rst-4924f2478ca6df06

### Assigning Vertices to a Group

Section anchor. ^rst-e183ba2edfc06d01

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_properties_vertex-groups_assigning-vertex-group_assign.png).
> Figure option: :align: right
Assign weights to active group.

You add vertices to a group as follows:

- Select the group from the group list, thus making it the active group (1).
- From the 3D Viewport select **Shift-LMB** all vertices that you want to add to the group.
- Set the weight value that shall be assigned to all selected vertices (2).
- **LMB** the *Assign* button to assign the selected vertices to the active group using the given weight (3).

Note that weight assignment is not available for locked vertex groups.
The *Assign* button is grayed out in that case.

**Note: Assign is additive**
The *Assign* button only adds the currently
selected vertices to the active group. Vertices already
assigned to the group are not removed from the group.

Also keep in mind that a vertex can be assigned to multiple groups.

### Checking Assignments

Section anchor. ^rst-f56afb290ade38a0

To be sure the selected vertices are in the desired vertex group,
you can try press the deselect button.
If the vertices remain selected then they are not yet in the current vertex group.

At this point you may assign them, but take care since all selected vertices
will have their weight set to the value in the *Weight* field.

### Removing Assignments from a Group

Section anchor. ^rst-086320fe086f4984

You remove vertices from a group as follows:

- Select the group from the group list (make it the active group).
- Select all vertices that you want to remove from the group.
- **LMB** click the *Remove* button.

Note that removing weight assignments is not available for locked vertex groups.
The *Remove* button is grayed out in that case.

### Using Groups for Selecting/Deselecting

Section anchor. ^rst-2ac07e90b49a3618

You can quickly select all assigned vertices of a group:

- (Optionally) press **Alt-A** to deselect all vertices.
- Select the group from the group list (make it the active group).
- When you now **LMB** click the *Select* button,
then the vertices assigned to the active group will be selected and highlighted in the 3D Viewport.
- When you **LMB** click the *Deselect* button instead,
then the vertices assigned to the active group will be deselected in the 3D Viewport.

**Note: Selecting/Deselecting is additive**
If you already have vertices selected in the 3D Viewport,
then selecting the vertices of a group will add the vertices
but also keep the already selected vertices selected.
Vice versa, deselecting the vertices of a vertex group
will only deselect the vertices assigned to the group
and keep all other vertices selected.

### Finding Ungrouped Vertices

Section anchor. ^rst-8862c17fb170ddd7

You can find ungrouped vertices as follows:

- Press **Alt-A** to deselect all vertices.
- In the header of the 3D Viewport, navigate to
**Select → Select All by Trait → Ungrouped Vertices**.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/properties/vertex_groups/assigning_vertex_group.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/properties/vertex_groups/assigning_vertex_group.html)
