---
title: "Geometry Node Editor"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/geometry_node.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/geometry_node.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/geometry_node.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

**Source index terms:** Editors; Geometry Node Editor
# Geometry Node Editor

Section anchor. ^rst-d666af2d52dd3254

The Geometry Node editor is used to edit [Node Groups](../interface/controls/nodes/groups.md)
which are used by the [Geometry Node Modifier](../modeling/modifiers/geometry_nodes.md).
Such a node group can define many operations to modify an object's geometry.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/geometry_node.rst#L11).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/geometry_node.rst#L12).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/geometry_node.rst#L13).

A list of all [Geometry Nodes](../modeling/geometry_nodes/index.md) is available in the modeling section.
Also see the [Nodes](../interface/controls/nodes/index.md) page for information on working with
nodes in general.

## Interface

Section anchor. ^rst-9eda69643558dae5

### Header

Section anchor. ^rst-3e74203086658808

Reference anchor: `bpy.types.SpaceNodeEditor.node_tree_sub_type`. ^rst-80abe505270376c6

**Node Tree Sub-Type**
Geometry Nodes can have multiple contexts depending on the intended function of the node group.
Changing the context adjusts the user interface to best fit the needs of the selected context.

- :Modifier: Used to create node groups that will be used by the [Geometry Nodes Modifier](../modeling/modifiers/geometry_nodes.md).
- :Tool: Used to create node groups that will be used to create [Node-Based Tools](../modeling/geometry_nodes/tools.md).

**View**
Standard view menu.
**Select**
Menu for [Selecting Nodes](../interface/controls/nodes/selecting.md).
**Add**
Menu for adding new [Geometry Nodes](../modeling/geometry_nodes/index.md).
**Node**
Menu for [Editing Nodes](../interface/controls/nodes/editing.md).

----

**Geometry Node Group**
[Data-Block Menu](../interface/controls/templates/data_block.md) for creating and selecting node groups.
**[icon omitted: unpinned] / [icon omitted: pinned] Pinned**
The pin button will keep the current node group selection fixed,
instead of using the [Active Modifier](../modeling/modifiers/introduction.md#^rst-b4d14ec8bcd5d9b7).
When a node group is pinned, it will remain visible in the Geometry Node editor
even when another object or modifier is selected elsewhere.

----

**Parent Node Tree**
Jumps up a node group level. See [bpy.ops.node.tree_path_parent](../interface/controls/nodes/groups.md#^rst-0ff5d062e46078e8) for details.
**Snapping**
Snapping options. See [Arranging Nodes](../interface/controls/nodes/arranging.md) for details.
**Overlays**
See [Overlays](../interface/controls/nodes/node_editors.md#^rst-e6a47c8a69656ed5).

### Toolbar

Section anchor. ^rst-a11da8a4c78804b0

**Select**
See [Selecting Nodes](../interface/controls/nodes/selecting.md).
**Annotate**
See [Annotations](../interface/annotate_tool.md).
**Links Cut**
See [Cut Links](../interface/controls/nodes/editing.md#^rst-9949e1db5cbae039).

### Sidebar

Section anchor. ^rst-e86475dc83759b32

#### Node

Section anchor. ^rst-ed7c5322151667f1

This tab gives access to the active node's properties.

#### Tool

Section anchor. ^rst-5eafb7bf68312af1

This tab gives access to the active tool's settings.

#### View

Section anchor. ^rst-2b5f89a7373afdbd

This tab allows managing annotations.

#### Group

Section anchor. ^rst-d3909f264e8fab8a

This tab allows you to edit the current node group's inputs and outputs.

**Tip**
In the [Geometry Node Modifier](../modeling/modifiers/geometry_nodes.md),
you can specify values for the root node group's inputs, as well as select destination
[Attributes](../modeling/geometry_nodes/attributes_reference.md) for its outputs.

Reference anchor: `editors-geometry_nodes-tool_context`. ^rst-0ea522feb0eca4da

## Tool Context

Section anchor. ^rst-52ba89888f8d1592

These popover menus are displayed in the header when the tool context is enabled.
These properties determine where the tool is available in the user interface.

See [modeling-geometry_nodes-tools_contexts](../modeling/geometry_nodes/tools.md#^rst-57d81c5e985b2938) for more information.

### Types

Section anchor. ^rst-dc1d01ca1b15db2b

The [Object Types](../scene_layout/object/types.md) the tool supports.

Reference anchor: `bpy.types.GeometryNodeTree.is_type_mesh`. ^rst-9e8e5894369c13ee

**Mesh**
The node tree supports [Mesh Objects](../modeling/meshes/index.md).

Reference anchor: `bpy.types.GeometryNodeTree.is_type_curve`. ^rst-ceb2890ed70f05c6

**Hair Curves**
The node tree supports [Curve Objects](../modeling/curves/index.md).

Reference anchor: `bpy.types.GeometryNodeTree.is_type_grease_pencil`. ^rst-6dd7107695ee7a4c

**Grease Pencil**
The node tree supports [Grease Pencil Objects](../grease_pencil/index.md).

Reference anchor: `bpy.types.GeometryNodeTree.is_type_pointcloud`. ^rst-e0404fdcac8c62cd

**Point Cloud**
The node tree supports [Point Cloud Objects](../modeling/point_cloud/index.md).

### Modes

Section anchor. ^rst-9d09f3ffb6fd3c11

The [Object Modes](3dview/modes.md) the tool supports.

Reference anchor: `bpy.types.GeometryNodeTree.is_mode_object`. ^rst-168de9516bec340d

**Object Mode**
The node group can be used in Object mode.

Reference anchor: `bpy.types.GeometryNodeTree.is_mode_edit`. ^rst-ece0056f92728ae5

**Edit Mode**
The node group can be used in edit mode.

Reference anchor: `bpy.types.GeometryNodeTree.is_mode_sculpt`. ^rst-dd8644aa160cd348

**Sculpt Mode**
The node group can be used in [Sculpt Mode](../sculpt_paint/sculpting/index.md).

Reference anchor: `bpy.types.GeometryNodeTree.is_mode_paint`. ^rst-d37b07d43be6b16b

**Draw Mode **Grease Pencil****
The node group can be used in Grease Pencil [Draw Mode](../grease_pencil/modes/draw/index.md).

### Options

Section anchor. ^rst-05754d17d01f0a6d

Reference anchor: `bpy.types.GeometryNodeTree.use_wait_for_click`. ^rst-6a32a7166e6a45f5

**Wait for Click**
Wait for a mouse click input (**LMB**) before running the operator from a menu.
This is useful for the [Mouse Position Node](../modeling/geometry_nodes/input/scene/mouse_position.md).

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/geometry_node.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/geometry_node.html)
