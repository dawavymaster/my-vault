---
title: "Godot 4.7 - EditorProperty"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "editor-tools"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_editorproperty.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_editorproperty.rst) · [Unmodified local source](../../Source%20Files/classes/class_editorproperty.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# EditorProperty


**Inherits:** [Container](class_container.md) **<** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

Custom control for editing properties that can be added to the [EditorInspector](class_editorinspector.md).



## Description


A custom control for editing properties that can be added to the [EditorInspector](class_editorinspector.md). It is added via [EditorInspectorPlugin](class_editorinspectorplugin.md).



## Properties




```text
+------------------------------------------+-------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`bool<class_bool>`                  | :ref:`checkable<class_EditorProperty_property_checkable>`               | ``false``                                                           |
+------------------------------------------+-------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`bool<class_bool>`                  | :ref:`checked<class_EditorProperty_property_checked>`                   | ``false``                                                           |
+------------------------------------------+-------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`bool<class_bool>`                  | :ref:`deletable<class_EditorProperty_property_deletable>`               | ``false``                                                           |
+------------------------------------------+-------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`bool<class_bool>`                  | :ref:`draw_background<class_EditorProperty_property_draw_background>`   | ``true``                                                            |
+------------------------------------------+-------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`bool<class_bool>`                  | :ref:`draw_label<class_EditorProperty_property_draw_label>`             | ``true``                                                            |
+------------------------------------------+-------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`bool<class_bool>`                  | :ref:`draw_warning<class_EditorProperty_property_draw_warning>`         | ``false``                                                           |
+------------------------------------------+-------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`FocusMode<enum_Control_FocusMode>` | focus_mode                                                              | ``3`` (overrides :ref:`Control<class_Control_property_focus_mode>`) |
+------------------------------------------+-------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`bool<class_bool>`                  | :ref:`keying<class_EditorProperty_property_keying>`                     | ``false``                                                           |
+------------------------------------------+-------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`String<class_String>`              | :ref:`label<class_EditorProperty_property_label>`                       | ``""``                                                              |
+------------------------------------------+-------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`float<class_float>`                | :ref:`name_split_ratio<class_EditorProperty_property_name_split_ratio>` | ``0.5``                                                             |
+------------------------------------------+-------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`bool<class_bool>`                  | :ref:`read_only<class_EditorProperty_property_read_only>`               | ``false``                                                           |
+------------------------------------------+-------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`bool<class_bool>`                  | :ref:`selectable<class_EditorProperty_property_selectable>`             | ``true``                                                            |
+------------------------------------------+-------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`bool<class_bool>`                  | :ref:`use_folding<class_EditorProperty_property_use_folding>`           | ``false``                                                           |
+------------------------------------------+-------------------------------------------------------------------------+---------------------------------------------------------------------+
```




## Methods




```text
+-------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                              | :ref:`_set_read_only<class_EditorProperty_private_method__set_read_only>`\ (\ read_only\: :ref:`bool<class_bool>`\ ) |virtual|                                                                                                                            |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                              | :ref:`_update_property<class_EditorProperty_private_method__update_property>`\ (\ ) |virtual|                                                                                                                                                             |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                              | :ref:`add_focusable<class_EditorProperty_method_add_focusable>`\ (\ control\: :ref:`Control<class_Control>`\ )                                                                                                                                            |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                              | :ref:`deselect<class_EditorProperty_method_deselect>`\ (\ )                                                                                                                                                                                               |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                              | :ref:`emit_changed<class_EditorProperty_method_emit_changed>`\ (\ property\: :ref:`StringName<class_StringName>`, value\: :ref:`Variant<class_Variant>`, field\: :ref:`StringName<class_StringName>` = &"", changing\: :ref:`bool<class_bool>` = false\ ) |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Object<class_Object>`         | :ref:`get_edited_object<class_EditorProperty_method_get_edited_object>`\ (\ )                                                                                                                                                                             |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`StringName<class_StringName>` | :ref:`get_edited_property<class_EditorProperty_method_get_edited_property>`\ (\ ) |const|                                                                                                                                                                 |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`is_selected<class_EditorProperty_method_is_selected>`\ (\ ) |const|                                                                                                                                                                                 |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                              | :ref:`select<class_EditorProperty_method_select>`\ (\ focusable\: :ref:`int<class_int>` = -1\ )                                                                                                                                                           |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                              | :ref:`set_bottom_editor<class_EditorProperty_method_set_bottom_editor>`\ (\ editor\: :ref:`Control<class_Control>`\ )                                                                                                                                     |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                              | :ref:`set_label_reference<class_EditorProperty_method_set_label_reference>`\ (\ control\: :ref:`Control<class_Control>`\ )                                                                                                                                |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                              | :ref:`set_object_and_property<class_EditorProperty_method_set_object_and_property>`\ (\ object\: :ref:`Object<class_Object>`, property\: :ref:`StringName<class_StringName>`\ )                                                                           |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                              | :ref:`update_property<class_EditorProperty_method_update_property>`\ (\ )                                                                                                                                                                                 |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**multiple_properties_changed**\ (\ properties\: [PackedStringArray](class_packedstringarray.md), value\: [Array](class_array.md)\ ) `🔗`

Emit it if you want multiple properties modified at the same time. Do not use if added via [EditorInspectorPlugin._parse_property()](class_editorinspectorplugin.md).


----



**object_id_selected**\ (\ property\: [StringName](class_stringname.md), id\: [int](class_int.md)\ ) `🔗`

Used by sub-inspectors. Emit it if what was selected was an Object ID.


----



**property_can_revert_changed**\ (\ property\: [StringName](class_stringname.md), can_revert\: [bool](class_bool.md)\ ) `🔗`

Emitted when the revertability (i.e., whether it has a non-default value and thus is displayed with a revert icon) of a property has changed.


----



**property_changed**\ (\ property\: [StringName](class_stringname.md), value\: [Variant](class_variant.md), field\: [StringName](class_stringname.md), changing\: [bool](class_bool.md)\ ) `🔗`

Do not emit this manually, use the `emit_changed()` method instead.


----



**property_checked**\ (\ property\: [StringName](class_stringname.md), checked\: [bool](class_bool.md)\ ) `🔗`

Emitted when a property was checked. Used internally.


----



**property_deleted**\ (\ property\: [StringName](class_stringname.md)\ ) `🔗`

Emitted when a property was deleted. Used internally.


----



**property_favorited**\ (\ property\: [StringName](class_stringname.md), favorited\: [bool](class_bool.md)\ ) `🔗`

Emit it if you want to mark a property as favorited, making it appear at the top of the inspector.


----



**property_keyed**\ (\ property\: [StringName](class_stringname.md)\ ) `🔗`

Emit it if you want to add this value as an animation key (check for keying being enabled first).


----



**property_keyed_with_value**\ (\ property\: [StringName](class_stringname.md), value\: [Variant](class_variant.md)\ ) `🔗`

Emit it if you want to key a property with a single value.


----



**property_overridden**\ (\ ) `🔗`

Emitted when a setting override for the current project is requested.


----



**property_pinned**\ (\ property\: [StringName](class_stringname.md), pinned\: [bool](class_bool.md)\ ) `🔗`

Emit it if you want to mark (or unmark) the value of a property for being saved regardless of being equal to the default value.

The default value is the one the property will get when the node is just instantiated and can come from an ancestor scene in the inheritance/instantiation chain, a script or a builtin class.


----



**resource_selected**\ (\ path\: [String](class_string.md), resource\: [Resource](class_resource.md)\ ) `🔗`

If you want a sub-resource to be edited, emit this signal with the resource.


----



**selected**\ (\ path\: [String](class_string.md), focusable_idx\: [int](class_int.md)\ ) `🔗`

Emitted when selected. Used internally.


----



## Property Descriptions






- |void| **set_checkable**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_checkable**\ (\ )

Used by the inspector, set to `true` when the property is checkable.


----





- |void| **set_checked**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_checked**\ (\ )

Used by the inspector, set to `true` when the property is checked.


----





- |void| **set_deletable**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_deletable**\ (\ )

Used by the inspector, set to `true` when the property can be deleted by the user.


----





- |void| **set_draw_background**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_draw_background**\ (\ )

Used by the inspector, set to `true` when the property background is drawn.


----





- |void| **set_draw_label**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_draw_label**\ (\ )

Used by the inspector, set to `true` when the property label is drawn.


----





- |void| **set_draw_warning**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_draw_warning**\ (\ )

Used by the inspector, set to `true` when the property is drawn with the editor theme's warning color. This is used for editable children's properties.


----





- |void| **set_keying**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_keying**\ (\ )

Used by the inspector, set to `true` when the property can add keys for animation.


----





- |void| **set_label**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_label**\ (\ )

Set this property to change the label (if you want to show one).


----





- |void| **set_name_split_ratio**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_name_split_ratio**\ (\ )

Space distribution ratio between the label and the editing field.


----





- |void| **set_read_only**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_read_only**\ (\ )

Used by the inspector, set to `true` when the property is read-only.


----





- |void| **set_selectable**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_selectable**\ (\ )

Used by the inspector, set to `true` when the property is selectable.


----





- |void| **set_use_folding**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_using_folding**\ (\ )

Used by the inspector, set to `true` when the property is using folding.


----



## Method Descriptions




|void| **_set_read_only**\ (\ read_only\: [bool](class_bool.md)\ ) |virtual| `🔗`

Called when the read-only status of the property is changed. It may be used to change custom controls into a read-only or modifiable state.


----



|void| **_update_property**\ (\ ) |virtual| `🔗`

When this virtual function is called, you must update your editor.


----



|void| **add_focusable**\ (\ control\: [Control](class_control.md)\ ) `🔗`

If any of the controls added can gain keyboard focus, add it here. This ensures that focus will be restored if the inspector is refreshed.


----



|void| **deselect**\ (\ ) `🔗`

Draw property as not selected. Used by the inspector.


----



|void| **emit_changed**\ (\ property\: [StringName](class_stringname.md), value\: [Variant](class_variant.md), field\: [StringName](class_stringname.md) = &"", changing\: [bool](class_bool.md) = false\ ) `🔗`

If one or several properties have changed, this must be called. `field` is used in case your editor can modify fields separately (as an example, Vector3.x). The `changing` argument avoids the editor requesting this property to be refreshed (leave as `false` if unsure).


----




Returns the edited object.

**Note:** This method could return `null` if the editor has not yet been associated with a property. However, in `_update_property()` and `_set_read_only()`, this value is *guaranteed* to be non-`null`.


----




Returns the edited property. If your editor is for a single property (added via [EditorInspectorPlugin._parse_property()](class_editorinspectorplugin.md)), then this will return the property.

**Note:** This method could return `null` if the editor has not yet been associated with a property. However, in `_update_property()` and `_set_read_only()`, this value is *guaranteed* to be non-`null`.


----




Returns `true` if property is drawn as selected. Used by the inspector.


----



|void| **select**\ (\ focusable\: [int](class_int.md) = -1\ ) `🔗`

Draw property as selected. Used by the inspector.


----



|void| **set_bottom_editor**\ (\ editor\: [Control](class_control.md)\ ) `🔗`

Puts the `editor` control below the property label. The control must be previously added using [Node.add_child()](class_node.md).


----



|void| **set_label_reference**\ (\ control\: [Control](class_control.md)\ ) `🔗`

Used by the inspector, set to a control that will be used as a reference to calculate the size of the label.


----



|void| **set_object_and_property**\ (\ object\: [Object](class_object.md), property\: [StringName](class_stringname.md)\ ) `🔗`

Assigns object and property to edit.


----



|void| **update_property**\ (\ ) `🔗`

Forces a refresh of the property display.

Related: [Editor Tools hub](../../Topic%20Hubs/Editor%20Tools.md) · [Library index](../../INDEX.md) · [Container](class_container.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [EditorInspector](class_editorinspector.md) · [EditorInspectorPlugin](class_editorinspectorplugin.md) · [bool](class_bool.md) · [String](class_string.md) · [float](class_float.md) · [StringName](class_stringname.md) · [Variant](class_variant.md) · [int](class_int.md) · [PackedStringArray](class_packedstringarray.md) · [Array](class_array.md) · [Resource](class_resource.md)
