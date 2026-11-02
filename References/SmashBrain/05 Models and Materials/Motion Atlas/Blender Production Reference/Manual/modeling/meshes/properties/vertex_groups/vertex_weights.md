---
title: "Vertex Weights"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/properties/vertex_groups/vertex_weights.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/properties/vertex_groups/vertex_weights.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/properties/vertex_groups/vertex_weights.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Vertex Weights

Section anchor. ^rst-bb161c23312e4c57

**UI reference**
:Mode:      Edit and Weight Paint Modes
:Panel:     **Sidebar region → Vertex Weights**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_properties_vertex-groups_vertex-weights_panel-overview.png).
> Figure option: :width: 260px
Vertex Weights panel.

A [vertex group](index.md) assigns a weight
(a number between 0 and 1) to each vertex it contains. A group can have multiple vertices,
and each vertex can be part of multiple groups.

The *Vertex Weights* panel in the 3D Viewport's Sidebar shows the vertex groups for
the active vertex, and lets you see and edit the associated weights.
It's available in Edit Mode, as well as in Weight Paint Mode when Vertex Selection
is enabled in the header.

Reference anchor: `bpy.types.ToolSettings.vertex_group_subset`. ^rst-032967023457db16

## Vertex Group Categories

Section anchor. ^rst-37405321d9bdc9bb

While all vertex groups are technically the same, we can still divide them into two types
depending on how they're used:

**Deform Groups**
Also sometimes called "weight group" or "weight map," this type of vertex group determines
which vertices are affected by a certain bone in the
[Armature](../../../../animation/armatures/introduction.md). In other words, it defines which part
of the mesh deforms when the bone moves around.

**Other Groups**
The remaining vertex groups are used with shape keys, modifiers, and other areas.

The deform vertex groups are related to each other: the deformation weights of every vertex
typically need to add up to 1. For this reason, you can use the filter buttons at the top
of the panel to show only these vertex groups (or to exclude them).

## Weight Table

Section anchor. ^rst-22432e38d7883117

The Weight Table shows all the weights associated with the *active vertex*, which is the
vertex that was selected last (and is highlighted in white). If there is no active vertex,
or it isn't part of any vertex group, the panel is not displayed.

### Set the Active Group

Section anchor. ^rst-d3231928b4f4d237

You can click the name of a vertex group to make it the active one.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_properties_vertex-groups_vertex-weights_editor-name.png).
> Figure option: :width: 260px
Changing the active vertex group.

### Display Weights in Edit Mode

Section anchor. ^rst-58413f3e8488fe22

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_properties_vertex-groups_vertex-weights_show.png).
> Figure option: :align: right
Enable display of weights in Edit Mode.

When you are in Edit Mode, you can make the weights of the active group visible on the mesh:
open the *Mesh Edit Mode Overlays* popover and enable the *Vertex Group Weights* option.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_properties_vertex-groups_vertex-weights_edit-mode.png).
> Figure option: :width: 260px
Weights in Edit Mode.

### Change a Weight

Section anchor. ^rst-80ccb8fe8ad1fe83

You can change the weight for a vertex group by either clicking the number and typing a new
one or by dragging left and right with **LMB**. You can also click the arrows
(only shown when hovering) to change the weight in steps of 0.01.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_properties_vertex-groups_vertex-weights_editor-weight.png).
> Figure option: :width: 260px
Changing a weight value.

Reference anchor: `bpy.ops.object.vertex_weight_paste`. ^rst-c0d97ca84a8c126b

### Copy a Weight

Section anchor. ^rst-3268ece0bbe44aa9

The *Paste Weight to Selected* button copies the weight from the active vertex to the other selected
vertices. Note that, even though it uses the word "paste," it doesn't interact with the *Copy* button
and in fact doesn't use the clipboard at all.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_properties_vertex-groups_vertex-weights_editor-paste.png).
> Figure option: :width: 260px
Copying a weight.

Reference anchor: `bpy.ops.object.vertex_weight_delete`. ^rst-3cf50c62a9489d74

### Delete a Weight

Section anchor. ^rst-a33c64f90cbd5748

The *Delete Weight* button removes the active vertex from the vertex group,
making the row disappear from the list.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_properties_vertex-groups_vertex-weights_editor-delete.png).
> Figure option: :width: 260px
Deleting a weight.

## Operators

Section anchor. ^rst-15aa7513497ac827

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_properties_vertex-groups_vertex-weights_editor-functions.png).
> Figure option: :width: 260px
Vertex weight operators.

**Normalize**
Recalculates the weights of the active vertex so that they add up to 1.0 while
retaining their relative magnitude.

Reference anchor: `bpy.ops.object.vertex_weight_copy`. ^rst-29f0bc5b9ce792c8

**Copy**
Copies all the weights from the active vertex to the other selected vertices.

**Tip**
Both tools only work on the vertex groups that match the current filter setting.

## Locking

Section anchor. ^rst-effcbaf06e32a6e1

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_properties_vertex-groups_vertex-weights_editor-locked.png).
> Figure option: :width: 260px
Locked vertex group.

If a vertex group is locked, its weights become uneditable, and the buttons for copying
and normalizing weights become disabled.

**Tip**
The *Normalize* and *Copy* buttons only become disabled if there's a locked vertex
group in the current list. If (for example) only non-deforming vertex groups are locked,
you can switch to the *Deform* filter and normalize the groups that way.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/properties/vertex_groups/vertex_weights.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/properties/vertex_groups/vertex_weights.html)
