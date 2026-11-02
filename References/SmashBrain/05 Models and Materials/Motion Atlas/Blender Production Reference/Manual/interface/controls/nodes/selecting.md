---
title: "Selecting Nodes"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/controls/nodes/selecting.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/selecting.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/selecting.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Selecting Nodes

Section anchor. ^rst-4b1e8bbd17205c2e

Nodes in the editor can be selected and manipulated.
Selections determine which nodes can be moved, duplicated, or connected.
The active node (last selected) is highlighted with a lighter outline.
It serves as the reference for certain operations, such as grouping or linking,
and also determines which properties are displayed in the *Sidebar* and *Properties Editor*.

Nodes are selected with **LMB**.
Multiple nodes can be selected by holding **Shift-LMB**.

Blender also provides a variety of selection tools and shortcuts for quickly choosing nodes
based on their type, connections, or layout.

Reference anchor: `bpy.ops.node.select_all`. ^rst-d19a2adfdd059763

## All

Section anchor. ^rst-c9b3e2737deccd2e

**UI reference**
:Menu:      **Select → All**
:Shortcut:  **A**
Selects all nodes.

## None

Section anchor. ^rst-7553cf7d4bf110fa

**UI reference**
:Menu:      **Select → None**
:Shortcut:  **Alt-A**
Deselects all nodes.

## Invert

Section anchor. ^rst-406851d48628f19b

**UI reference**
:Menu:      **Select → Invert**
:Shortcut:  **Ctrl-I**
Inverts the current selection, selecting all unselected nodes and deselecting the currently selected ones.

## Box Select

Section anchor. ^rst-38e09b8192631316

**UI reference**
:Menu:      **Select → Box Select**
:Shortcut:  **B**
Click and drag to select nodes within a rectangular region.
See [Box Select](../../selecting.md#^rst-a9dcca8b5079732f) for more details.

## Circle Select

Section anchor. ^rst-945826a1514e80ba

**UI reference**
:Menu:      **Select → Circle Select**
:Shortcut:  **C**
Click and drag with a circular brush to select nodes.
See [Circle Select](../../selecting.md#^rst-620302cd33112670).

## Lasso Select

Section anchor. ^rst-9ba4a468461d09c6

**UI reference**
:Menu:      **Select → Lasso Select**
Draw a freeform lasso to select nodes within the region.
See [Lasso Select](../../selecting.md#^rst-d71409a5838f4312).

Reference anchor: `bpy.ops.node.select_linked_from`. ^rst-676c6fdebf202212

## Linked From

Section anchor. ^rst-88906e312001fb38

**UI reference**
:Menu:      **Select → Linked From**
:Shortcut:  **L**
Expands the selection to all nodes connected to the inputs of the selected nodes.

Reference anchor: `bpy.ops.node.select_linked_to`. ^rst-6b7a59a8a8379ea1

## Linked To

Section anchor. ^rst-744e5eebb2b32abe

**UI reference**
:Menu:      **Select → Linked To**
:Shortcut:  **Shift-L**
Expands the selection to all nodes connected from the outputs of the selected nodes.

Reference anchor: `bpy.ops.node.select_grouped`. ^rst-efa97d652d59d4a4

## Select Grouped

Section anchor. ^rst-d7534e60db0ca134

**UI reference**
:Menu:      **Select → Select Grouped**
:Shortcut:  **Shift-G**
Selects nodes that share similar properties with the active node.

- **Type**: Select all nodes of the same type (e.g. all *Math* nodes).
- **Color**: Select nodes with the same custom [color](node_editors.md#^rst-b4626392da9ee5f3).
(This refers to user-assigned editor colors, not the color data processed by nodes.)
- **Prefix/Suffix**: Select nodes whose names match the same starting or ending text.

Reference anchor: `bpy.ops.node.select_same_type_step`. ^rst-be2de63ec299dec7

## Activate Same Type Previous/Next

Section anchor. ^rst-3df46b7c55fc5642

**UI reference**
:Menu:      **Select → Activate Same Type Previous/Next**
:Shortcut:  **Shift-]** / **Shift-[**
Cycles through nodes of the same type, activating the previous or next node in the node tree
and centering it in the view.

Reference anchor: `bpy.ops.node.find_node`. ^rst-7b166d3b42831e6a

## Find Node

Section anchor. ^rst-dd88222a137e4bc0

**UI reference**
:Menu:      **Select → Find Node**
:Shortcut:  **Ctrl-F**
Opens a search pop-up to quickly locate and select a node within the current node tree.
Nodes can be searched by name, socket label, [warning messages](../../../modeling/geometry_nodes/output/warning.md#^rst-b7999f23409f9598),
or certain socket values such as strings and data-block references.

Once a match is selected, the editor view automatically pans and centers on the found node,
highlighting it for easy access.

This operator is especially useful in large node trees for navigating complex networks efficiently.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/selecting.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/controls/nodes/selecting.html)
