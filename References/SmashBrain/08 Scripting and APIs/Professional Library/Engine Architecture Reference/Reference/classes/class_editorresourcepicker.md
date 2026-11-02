---
title: "Godot 4.7 - EditorResourcePicker"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "editor-tools"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_editorresourcepicker.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_editorresourcepicker.rst) · [Unmodified local source](../../Source%20Files/classes/class_editorresourcepicker.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# EditorResourcePicker


**Inherits:** [HBoxContainer](https://docs.godotengine.org/en/4.7/classes/class_hboxcontainer.html) **<** [BoxContainer](class_boxcontainer.md) **<** [Container](class_container.md) **<** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [EditorScriptPicker](https://docs.godotengine.org/en/4.7/classes/class_editorscriptpicker.html)

Godot editor's control for selecting [Resource](class_resource.md) type properties.



## Description


This [Control](class_control.md) node is used in the editor's Inspector dock to allow editing of [Resource](class_resource.md) type properties. It provides options for creating, loading, saving and converting resources. Can be used with [EditorInspectorPlugin](class_editorinspectorplugin.md) to recreate the same behavior.

**Note:** This [Control](class_control.md) does not include any editor for the resource, as editing is controlled by the Inspector dock itself or sub-Inspectors.



## Properties




```text
+---------------------------------+-----------------------------------------------------------------------------+-----------+
| :ref:`String<class_String>`     | :ref:`base_type<class_EditorResourcePicker_property_base_type>`             | ``""``    |
+---------------------------------+-----------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`         | :ref:`editable<class_EditorResourcePicker_property_editable>`               | ``true``  |
+---------------------------------+-----------------------------------------------------------------------------+-----------+
| :ref:`Resource<class_Resource>` | :ref:`edited_resource<class_EditorResourcePicker_property_edited_resource>` |           |
+---------------------------------+-----------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`         | :ref:`toggle_mode<class_EditorResourcePicker_property_toggle_mode>`         | ``false`` |
+---------------------------------+-----------------------------------------------------------------------------+-----------+
```




## Methods




```text
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                           | :ref:`_handle_menu_selected<class_EditorResourcePicker_private_method__handle_menu_selected>`\ (\ id\: :ref:`int<class_int>`\ ) |virtual|          |
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`_set_create_options<class_EditorResourcePicker_private_method__set_create_options>`\ (\ menu_node\: :ref:`Object<class_Object>`\ ) |virtual| |
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedStringArray<class_PackedStringArray>` | :ref:`get_allowed_types<class_EditorResourcePicker_method_get_allowed_types>`\ (\ ) |const|                                                        |
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`set_toggle_pressed<class_EditorResourcePicker_method_set_toggle_pressed>`\ (\ pressed\: :ref:`bool<class_bool>`\ )                           |
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**resource_changed**\ (\ resource\: [Resource](class_resource.md)\ ) `🔗`

Emitted when the value of the edited resource was changed.


----



**resource_selected**\ (\ resource\: [Resource](class_resource.md), inspect\: [bool](class_bool.md)\ ) `🔗`

Emitted when the resource value was set and user clicked to edit it. When `inspect` is `true`, the signal was caused by the context menu "Edit" or "Inspect" option.


----



## Property Descriptions






- |void| **set_base_type**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_base_type**\ (\ )

The base type of allowed resource types. Can be a comma-separated list of several options.


----





- |void| **set_editable**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_editable**\ (\ )

If `true`, the value can be selected and edited.


----





- |void| **set_edited_resource**\ (\ value\: [Resource](class_resource.md)\ )
- [Resource](class_resource.md) **get_edited_resource**\ (\ )

The edited resource value.


----





- |void| **set_toggle_mode**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_toggle_mode**\ (\ )

If `true`, the main button with the resource preview works in the toggle mode. Use `set_toggle_pressed()` to manually set the state.


----



## Method Descriptions





This virtual method can be implemented to handle context menu items not handled by default. See `_set_create_options()`.


----



|void| **_set_create_options**\ (\ menu_node\: [Object](class_object.md)\ ) |virtual| `🔗`

This virtual method is called when updating the context menu of an `editable` **EditorResourcePicker**. Implement this method to override the "New" items section with your own options. `menu_node` is a reference to the [PopupMenu](class_popupmenu.md) node.

**Note:** Implement `_handle_menu_selected()` to handle these custom items.

**Note:** Relevant built-in options ("Load", "Copy", "Paste", etc.) are automatically added to the `menu_node` afterwards, using their hard-coded IDs starting from `0`. Custom options need to use non-colliding IDs to be handled properly. Using `id = 100 + custom_option_index` is safe (this is what the default items in the "New" section use).


----




Returns a list of all allowed types and subtypes corresponding to the `base_type`. If the `base_type` is empty, an empty list is returned.


----



|void| **set_toggle_pressed**\ (\ pressed\: [bool](class_bool.md)\ ) `🔗`

Sets the toggle mode state for the main button. Works only if `toggle_mode` is set to `true`.

Related: [Editor Tools hub](../../Topic%20Hubs/Editor%20Tools.md) · [Library index](../../INDEX.md) · [BoxContainer](class_boxcontainer.md) · [Container](class_container.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [Resource](class_resource.md) · [EditorInspectorPlugin](class_editorinspectorplugin.md) · [String](class_string.md) · [bool](class_bool.md) · [int](class_int.md) · [PackedStringArray](class_packedstringarray.md) · [PopupMenu](class_popupmenu.md)
