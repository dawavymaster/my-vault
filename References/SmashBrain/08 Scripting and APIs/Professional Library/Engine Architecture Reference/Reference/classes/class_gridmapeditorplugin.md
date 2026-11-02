---
title: "Godot 4.7 - GridMapEditorPlugin"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "editor-tools"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_gridmapeditorplugin.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_gridmapeditorplugin.rst) · [Unmodified local source](../../Source%20Files/classes/class_gridmapeditorplugin.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# GridMapEditorPlugin


**Inherits:** [EditorPlugin](class_editorplugin.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

Editor for [GridMap](class_gridmap.md) nodes.



## Description


GridMapEditorPlugin provides access to the [GridMap](class_gridmap.md) editor functionality.



## Methods




```text
+-------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`clear_selection<class_GridMapEditorPlugin_method_clear_selection>`\ (\ )                                                                             |
+-------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`GridMap<class_GridMap>` | :ref:`get_current_grid_map<class_GridMapEditorPlugin_method_get_current_grid_map>`\ (\ ) |const|                                                           |
+-------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`     | :ref:`get_selected_cells<class_GridMapEditorPlugin_method_get_selected_cells>`\ (\ ) |const|                                                               |
+-------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`         | :ref:`get_selected_palette_item<class_GridMapEditorPlugin_method_get_selected_palette_item>`\ (\ ) |const|                                                 |
+-------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`AABB<class_AABB>`       | :ref:`get_selection<class_GridMapEditorPlugin_method_get_selection>`\ (\ ) |const|                                                                         |
+-------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`       | :ref:`has_selection<class_GridMapEditorPlugin_method_has_selection>`\ (\ ) |const|                                                                         |
+-------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`set_selected_palette_item<class_GridMapEditorPlugin_method_set_selected_palette_item>`\ (\ item\: :ref:`int<class_int>`\ ) |const|                   |
+-------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`set_selection<class_GridMapEditorPlugin_method_set_selection>`\ (\ begin\: :ref:`Vector3i<class_Vector3i>`, end\: :ref:`Vector3i<class_Vector3i>`\ ) |
+-------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions




|void| **clear_selection**\ (\ ) `🔗`

Deselects any currently selected cells.


----




Returns the [GridMap](class_gridmap.md) node currently edited by the grid map editor.


----




Returns an array of [Vector3i](class_vector3i.md)\ s with the selected cells' coordinates.


----




Returns the index of the selected [MeshLibrary](class_meshlibrary.md) item in the grid map editor's palette or `-1` if no item is selected.

**Note:** The indices might not be in the same order as they appear in the editor's interface.


----




Returns the cell coordinate bounds of the current selection. Use `has_selection()` to check if there is an active selection.


----




Returns `true` if there are selected cells.


----



|void| **set_selected_palette_item**\ (\ item\: [int](class_int.md)\ ) |const| `🔗`

Selects the [MeshLibrary](class_meshlibrary.md) item with the given index in the grid map editor's palette. If a negative index is given, no item will be selected. If a value greater than the last index is given, the last item will be selected.

**Note:** The indices might not be in the same order as they appear in the editor's interface.


----



|void| **set_selection**\ (\ begin\: [Vector3i](class_vector3i.md), end\: [Vector3i](class_vector3i.md)\ ) `🔗`

Selects the cells inside the given bounds from `begin` to `end`.

Related: [Editor Tools hub](../../Topic%20Hubs/Editor%20Tools.md) · [Library index](../../INDEX.md) · [EditorPlugin](class_editorplugin.md) · [Node](class_node.md) · [Object](class_object.md) · [GridMap](class_gridmap.md) · [Array](class_array.md) · [int](class_int.md) · [AABB](class_aabb.md) · [bool](class_bool.md) · [Vector3i](class_vector3i.md) · [MeshLibrary](class_meshlibrary.md)
