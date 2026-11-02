---
title: "Godot 4.7 - MenuButton"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_menubutton.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_menubutton.rst) · [Unmodified local source](../../Source%20Files/classes/class_menubutton.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# MenuButton


**Inherits:** [Button](class_button.md) **<** [BaseButton](class_basebutton.md) **<** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A button that brings up a [PopupMenu](class_popupmenu.md) when clicked.



## Description


A button that brings up a [PopupMenu](class_popupmenu.md) when clicked. To create new items inside this [PopupMenu](class_popupmenu.md), use `get_popup().add_item("My Item Name")`. You can also create them directly from Godot editor's inspector.

See also [BaseButton](class_basebutton.md) which contains common properties and methods associated with this node.



## Properties




```text
+-----------------------------------------------+---------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`ActionMode<enum_BaseButton_ActionMode>` | action_mode                                                                                 | ``0`` (overrides :ref:`BaseButton<class_BaseButton_property_action_mode>`)    |
+-----------------------------------------------+---------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                       | flat                                                                                        | ``true`` (overrides :ref:`Button<class_Button_property_flat>`)                |
+-----------------------------------------------+---------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`FocusMode<enum_Control_FocusMode>`      | focus_mode                                                                                  | ``3`` (overrides :ref:`Control<class_Control_property_focus_mode>`)           |
+-----------------------------------------------+---------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`int<class_int>`                         | :ref:`item_count<class_MenuButton_property_item_count>`                                     | ``0``                                                                         |
+-----------------------------------------------+---------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`int<class_int>`                         | :ref:`popup/item_{index}/checkable<class_MenuButton_property_popup/item_{index}/checkable>` | ``0``                                                                         |
+-----------------------------------------------+---------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                       | :ref:`popup/item_{index}/checked<class_MenuButton_property_popup/item_{index}/checked>`     | ``false``                                                                     |
+-----------------------------------------------+---------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                       | :ref:`popup/item_{index}/disabled<class_MenuButton_property_popup/item_{index}/disabled>`   | ``false``                                                                     |
+-----------------------------------------------+---------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>`             | :ref:`popup/item_{index}/icon<class_MenuButton_property_popup/item_{index}/icon>`           |                                                                               |
+-----------------------------------------------+---------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`int<class_int>`                         | :ref:`popup/item_{index}/id<class_MenuButton_property_popup/item_{index}/id>`               | ``0``                                                                         |
+-----------------------------------------------+---------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                       | :ref:`popup/item_{index}/separator<class_MenuButton_property_popup/item_{index}/separator>` | ``false``                                                                     |
+-----------------------------------------------+---------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`String<class_String>`                   | :ref:`popup/item_{index}/text<class_MenuButton_property_popup/item_{index}/text>`           | ``""``                                                                        |
+-----------------------------------------------+---------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                       | :ref:`switch_on_hover<class_MenuButton_property_switch_on_hover>`                           | ``false``                                                                     |
+-----------------------------------------------+---------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                       | toggle_mode                                                                                 | ``true`` (overrides :ref:`BaseButton<class_BaseButton_property_toggle_mode>`) |
+-----------------------------------------------+---------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------+
```




## Methods




```text
+-----------------------------------+-----------------------------------------------------------------------------------------------------------------------+
| :ref:`PopupMenu<class_PopupMenu>` | :ref:`get_popup<class_MenuButton_method_get_popup>`\ (\ ) |const|                                                     |
+-----------------------------------+-----------------------------------------------------------------------------------------------------------------------+
| |void|                            | :ref:`set_disable_shortcuts<class_MenuButton_method_set_disable_shortcuts>`\ (\ disabled\: :ref:`bool<class_bool>`\ ) |
+-----------------------------------+-----------------------------------------------------------------------------------------------------------------------+
| |void|                            | :ref:`show_popup<class_MenuButton_method_show_popup>`\ (\ )                                                           |
+-----------------------------------+-----------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**about_to_popup**\ (\ ) `🔗`

Emitted when the [PopupMenu](class_popupmenu.md) of this MenuButton is about to show.


----



## Property Descriptions






- |void| **set_item_count**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_item_count**\ (\ )

The number of items currently in the list.


----




The checkable item type of the item at `index`.

**Note:** `index` is a value in the `0 .. item_count - 1` range.


----




If `true`, the item at `index` is checked.

**Note:** `index` is a value in the `0 .. item_count - 1` range.


----




If `true`, the item at `index` is disabled.

**Note:** `index` is a value in the `0 .. item_count - 1` range.


----




The icon of the item at `index`.

**Note:** `index` is a value in the `0 .. item_count - 1` range.


----




The ID of the item at `index`.

**Note:** `index` is a value in the `0 .. item_count - 1` range.


----




If `true`, the item at `index` is a separator.

**Note:** `index` is a value in the `0 .. item_count - 1` range.


----




The text of the item at `index`.

**Note:** `index` is a value in the `0 .. item_count - 1` range.


----





- |void| **set_switch_on_hover**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_switch_on_hover**\ (\ )

If `true`, when the cursor hovers above another **MenuButton** within the same parent which also has `switch_on_hover` enabled, it will close the current **MenuButton** and open the other one.


----



## Method Descriptions





Returns the [PopupMenu](class_popupmenu.md) contained in this button.

**Warning:** This is a required internal node, removing and freeing it may cause a crash. If you wish to hide it or any of its children, use their [Window.visible](class_window.md) property.


----



|void| **set_disable_shortcuts**\ (\ disabled\: [bool](class_bool.md)\ ) `🔗`

If `true`, shortcuts are disabled and cannot be used to trigger the button.


----



|void| **show_popup**\ (\ ) `🔗`

Adjusts popup position and sizing for the **MenuButton**, then shows the [PopupMenu](class_popupmenu.md). Prefer this over using `get_popup().popup()`.

Related: [UI hub](../../Topic%20Hubs/UI.md) · [Library index](../../INDEX.md) · [Button](class_button.md) · [BaseButton](class_basebutton.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [PopupMenu](class_popupmenu.md) · [bool](class_bool.md) · [int](class_int.md) · [Texture2D](class_texture2d.md) · [String](class_string.md) · [Window](class_window.md)
