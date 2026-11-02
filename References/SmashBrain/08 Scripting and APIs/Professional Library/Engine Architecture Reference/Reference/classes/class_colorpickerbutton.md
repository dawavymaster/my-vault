---
title: "Godot 4.7 - ColorPickerButton"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_colorpickerbutton.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_colorpickerbutton.rst) · [Unmodified local source](../../Source%20Files/classes/class_colorpickerbutton.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ColorPickerButton


**Inherits:** [Button](class_button.md) **<** [BaseButton](class_basebutton.md) **<** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A button that brings up a [ColorPicker](class_colorpicker.md) when pressed.



## Description


Encapsulates a [ColorPicker](class_colorpicker.md), making it accessible by pressing a button. Pressing the button will toggle the [ColorPicker](class_colorpicker.md)'s visibility.

See also [BaseButton](class_basebutton.md) which contains common properties and methods associated with this node.

**Note:** By default, the button may not be wide enough for the color preview swatch to be visible. Make sure to set [Control.custom_minimum_size](class_control.md) to a big enough value to give the button enough space.



## Tutorials


- [2D GD Paint Demo](https://godotengine.org/asset-library/asset/2768)

- [GUI Drag And Drop Demo](https://godotengine.org/asset-library/asset/2767)



## Properties




```text
+---------------------------+------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`Color<class_Color>` | :ref:`color<class_ColorPickerButton_property_color>`                   | ``Color(0, 0, 0, 1)``                                                         |
+---------------------------+------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`   | :ref:`edit_alpha<class_ColorPickerButton_property_edit_alpha>`         | ``true``                                                                      |
+---------------------------+------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`   | :ref:`edit_intensity<class_ColorPickerButton_property_edit_intensity>` | ``true``                                                                      |
+---------------------------+------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`   | toggle_mode                                                            | ``true`` (overrides :ref:`BaseButton<class_BaseButton_property_toggle_mode>`) |
+---------------------------+------------------------------------------------------------------------+-------------------------------------------------------------------------------+
```




## Methods




```text
+---------------------------------------+--------------------------------------------------------------------+
| :ref:`ColorPicker<class_ColorPicker>` | :ref:`get_picker<class_ColorPickerButton_method_get_picker>`\ (\ ) |
+---------------------------------------+--------------------------------------------------------------------+
| :ref:`PopupPanel<class_PopupPanel>`   | :ref:`get_popup<class_ColorPickerButton_method_get_popup>`\ (\ )   |
+---------------------------------------+--------------------------------------------------------------------+
```




## Theme Properties




```text
+-----------------------------------+--------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`bg<class_ColorPickerButton_theme_icon_bg>` |
+-----------------------------------+--------------------------------------------------+
```



----



## Signals




**color_changed**\ (\ color\: [Color](class_color.md)\ ) `🔗`

Emitted when the color changes.


----



**picker_created**\ (\ ) `🔗`

Emitted when the [ColorPicker](class_colorpicker.md) is created (the button is pressed for the first time).


----



**popup_closed**\ (\ ) `🔗`

Emitted when the [ColorPicker](class_colorpicker.md) is closed.


----



## Property Descriptions






- |void| **set_pick_color**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_pick_color**\ (\ )

The currently selected color.


----





- |void| **set_edit_alpha**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_editing_alpha**\ (\ )

If `true`, the alpha channel in the displayed [ColorPicker](class_colorpicker.md) will be visible.


----





- |void| **set_edit_intensity**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_editing_intensity**\ (\ )

If `true`, the intensity slider in the displayed [ColorPicker](class_colorpicker.md) will be visible.


----



## Method Descriptions





Returns the [ColorPicker](class_colorpicker.md) that this node toggles.

**Warning:** This is a required internal node, removing and freeing it may cause a crash. If you wish to hide it or any of its children, use their [CanvasItem.visible](class_canvasitem.md) property.


----




Returns the control's [PopupPanel](https://docs.godotengine.org/en/4.7/classes/class_popuppanel.html) which allows you to connect to popup signals. This allows you to handle events when the ColorPicker is shown or hidden.

**Warning:** This is a required internal node, removing and freeing it may cause a crash. If you wish to hide it or any of its children, use their [Window.visible](class_window.md) property.


----



## Theme Property Descriptions





The background of the color preview rect on the button.

Related: [UI hub](../../Topic%20Hubs/UI.md) · [Library index](../../INDEX.md) · [Button](class_button.md) · [BaseButton](class_basebutton.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [ColorPicker](class_colorpicker.md) · [Color](class_color.md) · [bool](class_bool.md) · [Texture2D](class_texture2d.md) · [Window](class_window.md)
