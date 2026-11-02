---
title: "Godot 4.7 - EditorInspectorPlugin"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "editor-tools"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_editorinspectorplugin.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_editorinspectorplugin.rst) · [Unmodified local source](../../Source%20Files/classes/class_editorinspectorplugin.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# EditorInspectorPlugin


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Plugin for adding custom property editors on the inspector.



## Description


**EditorInspectorPlugin** allows adding custom property editors to [EditorInspector](class_editorinspector.md).

When an object is edited, the `_can_handle()` function is called and must return `true` if the object type is supported.

If supported, the function `_parse_begin()` will be called, allowing to place custom controls at the beginning of the class.

Subsequently, the `_parse_category()` and `_parse_property()` are called for every category and property. They offer the ability to add custom controls to the inspector too.

Finally, `_parse_end()` will be called.

On each of these calls, the "add" functions can be called.

To use **EditorInspectorPlugin**, register it using the [EditorPlugin.add_inspector_plugin()](class_editorplugin.md) method first.



## Tutorials


- [Inspector plugins](../tutorials/plugins/editor/inspector_plugins.md)



## Methods




```text
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`_can_handle<class_EditorInspectorPlugin_private_method__can_handle>`\ (\ object\: :ref:`Object<class_Object>`\ ) |virtual| |const|                                                                                                                                                                                                                                                                                                                                          |
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`_parse_begin<class_EditorInspectorPlugin_private_method__parse_begin>`\ (\ object\: :ref:`Object<class_Object>`\ ) |virtual|                                                                                                                                                                                                                                                                                                                                                |
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`_parse_category<class_EditorInspectorPlugin_private_method__parse_category>`\ (\ object\: :ref:`Object<class_Object>`, category\: :ref:`String<class_String>`\ ) |virtual|                                                                                                                                                                                                                                                                                                  |
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`_parse_end<class_EditorInspectorPlugin_private_method__parse_end>`\ (\ object\: :ref:`Object<class_Object>`\ ) |virtual|                                                                                                                                                                                                                                                                                                                                                    |
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`_parse_group<class_EditorInspectorPlugin_private_method__parse_group>`\ (\ object\: :ref:`Object<class_Object>`, group\: :ref:`String<class_String>`\ ) |virtual|                                                                                                                                                                                                                                                                                                           |
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`_parse_property<class_EditorInspectorPlugin_private_method__parse_property>`\ (\ object\: :ref:`Object<class_Object>`, type\: :ref:`Variant.Type<enum_@GlobalScope_Variant.Type>`, name\: :ref:`String<class_String>`, hint_type\: :ref:`PropertyHint<enum_@GlobalScope_PropertyHint>`, hint_string\: :ref:`String<class_String>`, usage_flags\: |bitfield|\[:ref:`PropertyUsageFlags<enum_@GlobalScope_PropertyUsageFlags>`\], wide\: :ref:`bool<class_bool>`\ ) |virtual| |
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`add_custom_control<class_EditorInspectorPlugin_method_add_custom_control>`\ (\ control\: :ref:`Control<class_Control>`\ )                                                                                                                                                                                                                                                                                                                                                   |
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`add_property_editor<class_EditorInspectorPlugin_method_add_property_editor>`\ (\ property\: :ref:`String<class_String>`, editor\: :ref:`Control<class_Control>`, add_to_end\: :ref:`bool<class_bool>` = false, label\: :ref:`String<class_String>` = ""\ )                                                                                                                                                                                                                  |
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`add_property_editor_for_multiple_properties<class_EditorInspectorPlugin_method_add_property_editor_for_multiple_properties>`\ (\ label\: :ref:`String<class_String>`, properties\: :ref:`PackedStringArray<class_PackedStringArray>`, editor\: :ref:`Control<class_Control>`\ )                                                                                                                                                                                             |
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions





Returns `true` if this object can be handled by this plugin.


----



|void| **_parse_begin**\ (\ object\: [Object](class_object.md)\ ) |virtual| `🔗`

Called to allow adding controls at the beginning of the property list for `object`.


----



|void| **_parse_category**\ (\ object\: [Object](class_object.md), category\: [String](class_string.md)\ ) |virtual| `🔗`

Called to allow adding controls at the beginning of a category in the property list for `object`.


----



|void| **_parse_end**\ (\ object\: [Object](class_object.md)\ ) |virtual| `🔗`

Called to allow adding controls at the end of the property list for `object`.


----



|void| **_parse_group**\ (\ object\: [Object](class_object.md), group\: [String](class_string.md)\ ) |virtual| `🔗`

Called to allow adding controls at the beginning of a group or a sub-group in the property list for `object`.


----




Called to allow adding property-specific editors to the property list for `object`. The added editor control must extend [EditorProperty](class_editorproperty.md). Returning `true` removes the built-in editor for this property, otherwise allows to insert a custom editor before the built-in one.


----



|void| **add_custom_control**\ (\ control\: [Control](class_control.md)\ ) `🔗`

Adds a custom control, which is not necessarily a property editor.


----



|void| **add_property_editor**\ (\ property\: [String](class_string.md), editor\: [Control](class_control.md), add_to_end\: [bool](class_bool.md) = false, label\: [String](class_string.md) = ""\ ) `🔗`

Adds a property editor for an individual property. The `editor` control must extend [EditorProperty](class_editorproperty.md).

There can be multiple property editors for a property. If `add_to_end` is `true`, this newly added editor will be displayed after all the other editors of the property whose `add_to_end` is `false`. For example, the editor uses this parameter to add an "Edit Region" button for [Sprite2D.region_rect](class_sprite2d.md) below the regular [Rect2](class_rect2.md) editor.

\ `label` can be used to choose a custom label for the property editor in the inspector. If left empty, the label is computed from the name of the property instead.


----



|void| **add_property_editor_for_multiple_properties**\ (\ label\: [String](class_string.md), properties\: [PackedStringArray](class_packedstringarray.md), editor\: [Control](class_control.md)\ ) `🔗`

Adds an editor that allows modifying multiple properties. The `editor` control must extend [EditorProperty](class_editorproperty.md).

Related: [Editor Tools hub](../../Topic%20Hubs/Editor%20Tools.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [EditorInspector](class_editorinspector.md) · [EditorPlugin](class_editorplugin.md) · [bool](class_bool.md) · [String](class_string.md) · [@GlobalScope](class_@globalscope.md) · [Control](class_control.md) · [PackedStringArray](class_packedstringarray.md) · [EditorProperty](class_editorproperty.md) · [Sprite2D](class_sprite2d.md) · [Rect2](class_rect2.md) · [Inspector plugins](../tutorials/plugins/editor/inspector_plugins.md)
