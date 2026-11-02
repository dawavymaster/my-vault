---
title: "Godot 4.7 - EditorSelection"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "editor-tools"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_editorselection.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_editorselection.rst) · [Unmodified local source](../../Source%20Files/classes/class_editorselection.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# EditorSelection


**Inherits:** [Object](class_object.md)

Manages the SceneTree selection in the editor.



## Description


This object manages the SceneTree selection in the editor.

**Note:** This class shouldn't be instantiated directly. Instead, access the singleton using [EditorInterface.get_selection()](class_editorinterface.md).



## Methods




```text
+------------------------------------------------------+--------------------------------------------------------------------------------------------------------------+
| |void|                                               | :ref:`add_node<class_EditorSelection_method_add_node>`\ (\ node\: :ref:`Node<class_Node>`\ )                 |
+------------------------------------------------------+--------------------------------------------------------------------------------------------------------------+
| |void|                                               | :ref:`clear<class_EditorSelection_method_clear>`\ (\ )                                                       |
+------------------------------------------------------+--------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Node<class_Node>`\] | :ref:`get_selected_nodes<class_EditorSelection_method_get_selected_nodes>`\ (\ )                             |
+------------------------------------------------------+--------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Node<class_Node>`\] | :ref:`get_top_selected_nodes<class_EditorSelection_method_get_top_selected_nodes>`\ (\ )                     |
+------------------------------------------------------+--------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Node<class_Node>`\] | :ref:`get_transformable_selected_nodes<class_EditorSelection_method_get_transformable_selected_nodes>`\ (\ ) |
+------------------------------------------------------+--------------------------------------------------------------------------------------------------------------+
| |void|                                               | :ref:`remove_node<class_EditorSelection_method_remove_node>`\ (\ node\: :ref:`Node<class_Node>`\ )           |
+------------------------------------------------------+--------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**selection_changed**\ (\ ) `🔗`

Emitted when the selection changes.


----



## Method Descriptions




|void| **add_node**\ (\ node\: [Node](class_node.md)\ ) `🔗`

Adds a node to the selection.

**Note:** The newly selected node will not be automatically edited in the inspector. If you want to edit a node, use [EditorInterface.edit_node()](class_editorinterface.md).


----



|void| **clear**\ (\ ) `🔗`

Clear the selection.


----




Returns the list of selected nodes.


----




Returns the list of top selected nodes only, excluding any children. This is useful for performing transform operations (moving them, rotating, etc.).

For example, if there is a node A with a child B and a sibling C, then selecting all three will cause this method to return only A and C. Changing the global transform of A will affect the global transform of B, so there is no need to change B separately.


----




**Deprecated:** Use `get_top_selected_nodes()` instead.

Returns the list of top selected nodes only, excluding any children. This is useful for performing transform operations (moving them, rotating, etc.). See `get_top_selected_nodes()`.


----



|void| **remove_node**\ (\ node\: [Node](class_node.md)\ ) `🔗`

Removes a node from the selection.

Related: [Editor Tools hub](../../Topic%20Hubs/Editor%20Tools.md) · [Library index](../../INDEX.md) · [Object](class_object.md) · [EditorInterface](class_editorinterface.md) · [Node](class_node.md) · [Array](class_array.md)
