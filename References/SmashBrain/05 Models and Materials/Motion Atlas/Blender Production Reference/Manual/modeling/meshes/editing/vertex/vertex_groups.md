---
title: "Vertex Groups"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/vertex/vertex_groups.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/vertex/vertex_groups.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/vertex/vertex_groups.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Vertex Groups

Section anchor. ^rst-9401d772b2e84b6d

Reference anchor: `bpy.ops.object.vertex_group_assign_new`. ^rst-90d81214c7dfc2ce

## Assign to New Group

Section anchor. ^rst-6264a8a4e7072b3f

**UI reference**
:Mode:      Edit Mode
:Menu:      **Vertex → Vertex Groups → Assign to New Group**
:Shortcut:  **Ctrl-G**
Creates a new [Vertex Group](../../properties/vertex_groups/introduction.md)
and assigns the selected vertices to it, with the *Weight* that's currently set
in the [Vertex Groups Panel](../../properties/vertex_groups/vertex_groups.md).

## Assign to Active Group

Section anchor. ^rst-e6534de324712652

**UI reference**
:Mode:      Edit Mode
:Menu:      **Vertex → Vertex Groups → Assign to Active Group**
:Shortcut:  **Ctrl-G**
Assigns the selected vertices to the vertex group that's selected in the Vertex Groups panel,
with the *Weight* that's currently set in that panel.

This is the same as clicking the *Assign* button in the panel itself.

## Remove from Active Group

Section anchor. ^rst-d84f1a41d36c0c8f

**UI reference**
:Mode:      Edit Mode
:Menu:      **Vertex → Vertex Groups → Remove from Active Group**
:Shortcut:  **Ctrl-G**
Removes the selected vertices from the vertex group that's selected in the Vertex Groups panel.
This is the same as clicking the *Remove* button in the panel itself.

## Remove from All

Section anchor. ^rst-9a51197b144233b9

**UI reference**
:Mode:      Edit Mode
:Menu:      **Vertex → Vertex Groups → Remove from All**
:Shortcut:  **Ctrl-G**
Removes the selected vertices from all vertex groups.

Reference anchor: `bpy.ops.object.vertex_group_set_active`. ^rst-c3b4282592674784

## Set Active Group

Section anchor. ^rst-82f79ea4a7f57dd5

**UI reference**
:Mode:      Edit Mode
:Menu:      **Vertex → Vertex Groups → Set Active Group**
:Shortcut:  **Ctrl-G**
Sets a specific vertex group (chosen from the menu) as the active one.
This is the same as selecting the group in the Vertex Groups panel.

## Remove Active Group

Section anchor. ^rst-dfe289a4d009f4e3

**UI reference**
:Mode:      Edit Mode
:Menu:      **Vertex → Vertex Groups → Remove Active Group**
:Shortcut:  **Ctrl-G**
Deletes the vertex group that's currently selected in the Vertex Groups panel.
This is the same as clicking the [icon omitted: remove] button in the panel.

## Remove All Groups

Section anchor. ^rst-516a29e6385a6a0d

**UI reference**
:Mode:      Edit Mode
:Menu:      **Vertex → Vertex Groups → Remove All Groups**
:Shortcut:  **Ctrl-G**
Deletes all vertex groups of the mesh. This can also be done by clicking the
[icon omitted: downarrow_hlt] button in the Vertex Groups panel and selecting
*Delete All Groups* in the popover menu.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/vertex/vertex_groups.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/vertex/vertex_groups.html)
