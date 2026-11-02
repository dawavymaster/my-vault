---
title: "Godot 4.7 - CheckBox"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_checkbox.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_checkbox.rst) · [Unmodified local source](../../Source%20Files/classes/class_checkbox.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# CheckBox


**Inherits:** [Button](class_button.md) **<** [BaseButton](class_basebutton.md) **<** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A button that represents a binary choice.



## Description


**CheckBox** allows the user to choose one of only two possible options. It's similar to [CheckButton](class_checkbutton.md) in functionality, but it has a different appearance. To follow established UX patterns, it's recommended to use **CheckBox** when toggling it has **no** immediate effect on something. For example, it could be used when toggling it will only do something once a confirmation button is pressed.

See also [BaseButton](class_basebutton.md) which contains common properties and methods associated with this node.

When [BaseButton.button_group](class_basebutton.md) specifies a [ButtonGroup](https://docs.godotengine.org/en/4.7/classes/class_buttongroup.html), **CheckBox** changes its appearance to that of a radio button and uses the various `radio_*` theme properties.



## Properties




```text
+-------------------------------------------------------------------+-------------+-------------------------------------------------------------------------------+
| :ref:`HorizontalAlignment<enum_@GlobalScope_HorizontalAlignment>` | alignment   | ``0`` (overrides :ref:`Button<class_Button_property_alignment>`)              |
+-------------------------------------------------------------------+-------------+-------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                           | toggle_mode | ``true`` (overrides :ref:`BaseButton<class_BaseButton_property_toggle_mode>`) |
+-------------------------------------------------------------------+-------------+-------------------------------------------------------------------------------+
```




## Theme Properties




```text
+-----------------------------------+--------------------------------------------------------------------------------------+-----------------------+
| :ref:`Color<class_Color>`         | :ref:`checkbox_checked_color<class_CheckBox_theme_color_checkbox_checked_color>`     | ``Color(1, 1, 1, 1)`` |
+-----------------------------------+--------------------------------------------------------------------------------------+-----------------------+
| :ref:`Color<class_Color>`         | :ref:`checkbox_unchecked_color<class_CheckBox_theme_color_checkbox_unchecked_color>` | ``Color(1, 1, 1, 1)`` |
+-----------------------------------+--------------------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`             | :ref:`check_v_offset<class_CheckBox_theme_constant_check_v_offset>`                  | ``0``                 |
+-----------------------------------+--------------------------------------------------------------------------------------+-----------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`checked<class_CheckBox_theme_icon_checked>`                                    |                       |
+-----------------------------------+--------------------------------------------------------------------------------------+-----------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`checked_disabled<class_CheckBox_theme_icon_checked_disabled>`                  |                       |
+-----------------------------------+--------------------------------------------------------------------------------------+-----------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`radio_checked<class_CheckBox_theme_icon_radio_checked>`                        |                       |
+-----------------------------------+--------------------------------------------------------------------------------------+-----------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`radio_checked_disabled<class_CheckBox_theme_icon_radio_checked_disabled>`      |                       |
+-----------------------------------+--------------------------------------------------------------------------------------+-----------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`radio_unchecked<class_CheckBox_theme_icon_radio_unchecked>`                    |                       |
+-----------------------------------+--------------------------------------------------------------------------------------+-----------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`radio_unchecked_disabled<class_CheckBox_theme_icon_radio_unchecked_disabled>`  |                       |
+-----------------------------------+--------------------------------------------------------------------------------------+-----------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`unchecked<class_CheckBox_theme_icon_unchecked>`                                |                       |
+-----------------------------------+--------------------------------------------------------------------------------------+-----------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`unchecked_disabled<class_CheckBox_theme_icon_unchecked_disabled>`              |                       |
+-----------------------------------+--------------------------------------------------------------------------------------+-----------------------+
```



----



## Theme Property Descriptions





The color of the checked icon when the checkbox is pressed.


----




The color of the unchecked icon when the checkbox is not pressed.


----




The vertical offset used when rendering the check icons (in pixels).


----




The check icon to display when the **CheckBox** is checked.


----




The check icon to display when the **CheckBox** is checked and is disabled.


----




The check icon to display when the **CheckBox** is configured as a radio button and is checked.


----




The check icon to display when the **CheckBox** is configured as a radio button, is disabled, and is unchecked.


----




The check icon to display when the **CheckBox** is configured as a radio button and is unchecked.


----




The check icon to display when the **CheckBox** is configured as a radio button, is disabled, and is unchecked.


----




The check icon to display when the **CheckBox** is unchecked.


----




The check icon to display when the **CheckBox** is unchecked and is disabled.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Button](class_button.md) · [BaseButton](class_basebutton.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [CheckButton](class_checkbutton.md) · [@GlobalScope](class_@globalscope.md) · [bool](class_bool.md) · [Color](class_color.md) · [int](class_int.md) · [Texture2D](class_texture2d.md)
