---
title: "Godot 4.7 - SpinBox"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_spinbox.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_spinbox.rst) · [Unmodified local source](../../Source%20Files/classes/class_spinbox.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# SpinBox


**Inherits:** [Range](class_range.md) **<** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

An input field for numbers.



## Description


**SpinBox** is a numerical input text field. It allows entering integers and floating-point numbers. The **SpinBox** also has up and down buttons that can be clicked to increase or decrease the value. The value can also be changed by dragging the mouse up or down over the **SpinBox**'s arrows.

Additionally, mathematical expressions can be entered. These are evaluated when the user presses `Enter` while editing the **SpinBox**'s text field. This uses the [Expression](class_expression.md) class to parse and evaluate the expression. The result of the expression is then set as the value of the **SpinBox**. Some examples of valid expressions are `5 + 2 * 3`, `pow(2, 4)`, and `PI + sin(0.5)`. Expressions are case-sensitive.

**Example:** Create a **SpinBox**, disable its context menu and set its text alignment to right.




```gdscript
var spin_box = SpinBox.new()
add_child(spin_box)
var line_edit = spin_box.get_line_edit()
line_edit.context_menu_enabled = false
spin_box.horizontal_alignment = LineEdit.HORIZONTAL_ALIGNMENT_RIGHT
```


```csharp
var spinBox = new SpinBox();
AddChild(spinBox);
var lineEdit = spinBox.GetLineEdit();
lineEdit.ContextMenuEnabled = false;
spinBox.AlignHorizontal = LineEdit.HorizontalAlignEnum.Right;
```

See [Range](class_range.md) class for more options over the **SpinBox**.

**Note:** With the **SpinBox**'s context menu disabled, you can right-click the bottom half of the spinbox to set the value to its minimum, while right-clicking the top half sets the value to its maximum.

**Note:** **SpinBox** relies on an underlying [LineEdit](class_lineedit.md) node. To theme a **SpinBox**'s background, add theme items for [LineEdit](class_lineedit.md) and customize them. The [LineEdit](class_lineedit.md) has the `SpinBoxInnerLineEdit` theme variation, so that you can give it a distinct appearance from regular [LineEdit](class_lineedit.md)\ s.

**Note:** If you want to implement drag and drop for the underlying [LineEdit](class_lineedit.md), you can use [Control.set_drag_forwarding()](class_control.md) on the node returned by `get_line_edit()`.



## Properties




```text
+-------------------------------------------------------------------+------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`HorizontalAlignment<enum_@GlobalScope_HorizontalAlignment>` | :ref:`alignment<class_SpinBox_property_alignment>`                           | ``0``                                                                        |
+-------------------------------------------------------------------+------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                           | :ref:`custom_arrow_round<class_SpinBox_property_custom_arrow_round>`         | ``false``                                                                    |
+-------------------------------------------------------------------+------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                         | :ref:`custom_arrow_step<class_SpinBox_property_custom_arrow_step>`           | ``0.0``                                                                      |
+-------------------------------------------------------------------+------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                           | :ref:`editable<class_SpinBox_property_editable>`                             | ``true``                                                                     |
+-------------------------------------------------------------------+------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                       | :ref:`prefix<class_SpinBox_property_prefix>`                                 | ``""``                                                                       |
+-------------------------------------------------------------------+------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                           | :ref:`select_all_on_focus<class_SpinBox_property_select_all_on_focus>`       | ``false``                                                                    |
+-------------------------------------------------------------------+------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| |bitfield|\[:ref:`SizeFlags<enum_Control_SizeFlags>`\]            | size_flags_vertical                                                          | ``1`` (overrides :ref:`Control<class_Control_property_size_flags_vertical>`) |
+-------------------------------------------------------------------+------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                         | step                                                                         | ``1.0`` (overrides :ref:`Range<class_Range_property_step>`)                  |
+-------------------------------------------------------------------+------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                       | :ref:`suffix<class_SpinBox_property_suffix>`                                 | ``""``                                                                       |
+-------------------------------------------------------------------+------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                           | :ref:`update_on_text_changed<class_SpinBox_property_update_on_text_changed>` | ``false``                                                                    |
+-------------------------------------------------------------------+------------------------------------------------------------------------------+------------------------------------------------------------------------------+
```




## Methods




```text
+---------------------------------+----------------------------------------------------------------+
| |void|                          | :ref:`apply<class_SpinBox_method_apply>`\ (\ )                 |
+---------------------------------+----------------------------------------------------------------+
| :ref:`LineEdit<class_LineEdit>` | :ref:`get_line_edit<class_SpinBox_method_get_line_edit>`\ (\ ) |
+---------------------------------+----------------------------------------------------------------+
```




## Theme Properties




```text
+-----------------------------------+--------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`down_disabled_icon_modulate<class_SpinBox_theme_color_down_disabled_icon_modulate>`              | ``Color(0.875, 0.875, 0.875, 0.5)`` |
+-----------------------------------+--------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`down_hover_icon_modulate<class_SpinBox_theme_color_down_hover_icon_modulate>`                    | ``Color(0.95, 0.95, 0.95, 1)``      |
+-----------------------------------+--------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`down_icon_modulate<class_SpinBox_theme_color_down_icon_modulate>`                                | ``Color(0.875, 0.875, 0.875, 1)``   |
+-----------------------------------+--------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`down_pressed_icon_modulate<class_SpinBox_theme_color_down_pressed_icon_modulate>`                | ``Color(0.95, 0.95, 0.95, 1)``      |
+-----------------------------------+--------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`up_disabled_icon_modulate<class_SpinBox_theme_color_up_disabled_icon_modulate>`                  | ``Color(0.875, 0.875, 0.875, 0.5)`` |
+-----------------------------------+--------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`up_hover_icon_modulate<class_SpinBox_theme_color_up_hover_icon_modulate>`                        | ``Color(0.95, 0.95, 0.95, 1)``      |
+-----------------------------------+--------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`up_icon_modulate<class_SpinBox_theme_color_up_icon_modulate>`                                    | ``Color(0.875, 0.875, 0.875, 1)``   |
+-----------------------------------+--------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`up_pressed_icon_modulate<class_SpinBox_theme_color_up_pressed_icon_modulate>`                    | ``Color(0.95, 0.95, 0.95, 1)``      |
+-----------------------------------+--------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`buttons_vertical_separation<class_SpinBox_theme_constant_buttons_vertical_separation>`           | ``0``                               |
+-----------------------------------+--------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`buttons_width<class_SpinBox_theme_constant_buttons_width>`                                       | ``16``                              |
+-----------------------------------+--------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`field_and_buttons_separation<class_SpinBox_theme_constant_field_and_buttons_separation>`         | ``2``                               |
+-----------------------------------+--------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`set_min_buttons_width_from_icons<class_SpinBox_theme_constant_set_min_buttons_width_from_icons>` | ``1``                               |
+-----------------------------------+--------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`down<class_SpinBox_theme_icon_down>`                                                             |                                     |
+-----------------------------------+--------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`down_disabled<class_SpinBox_theme_icon_down_disabled>`                                           |                                     |
+-----------------------------------+--------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`down_hover<class_SpinBox_theme_icon_down_hover>`                                                 |                                     |
+-----------------------------------+--------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`down_pressed<class_SpinBox_theme_icon_down_pressed>`                                             |                                     |
+-----------------------------------+--------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`up<class_SpinBox_theme_icon_up>`                                                                 |                                     |
+-----------------------------------+--------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`up_disabled<class_SpinBox_theme_icon_up_disabled>`                                               |                                     |
+-----------------------------------+--------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`up_hover<class_SpinBox_theme_icon_up_hover>`                                                     |                                     |
+-----------------------------------+--------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`up_pressed<class_SpinBox_theme_icon_up_pressed>`                                                 |                                     |
+-----------------------------------+--------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`updown<class_SpinBox_theme_icon_updown>`                                                         |                                     |
+-----------------------------------+--------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`down_background<class_SpinBox_theme_style_down_background>`                                      |                                     |
+-----------------------------------+--------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`down_background_disabled<class_SpinBox_theme_style_down_background_disabled>`                    |                                     |
+-----------------------------------+--------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`down_background_hovered<class_SpinBox_theme_style_down_background_hovered>`                      |                                     |
+-----------------------------------+--------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`down_background_pressed<class_SpinBox_theme_style_down_background_pressed>`                      |                                     |
+-----------------------------------+--------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`field_and_buttons_separator<class_SpinBox_theme_style_field_and_buttons_separator>`              |                                     |
+-----------------------------------+--------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`up_background<class_SpinBox_theme_style_up_background>`                                          |                                     |
+-----------------------------------+--------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`up_background_disabled<class_SpinBox_theme_style_up_background_disabled>`                        |                                     |
+-----------------------------------+--------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`up_background_hovered<class_SpinBox_theme_style_up_background_hovered>`                          |                                     |
+-----------------------------------+--------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`up_background_pressed<class_SpinBox_theme_style_up_background_pressed>`                          |                                     |
+-----------------------------------+--------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`up_down_buttons_separator<class_SpinBox_theme_style_up_down_buttons_separator>`                  |                                     |
+-----------------------------------+--------------------------------------------------------------------------------------------------------+-------------------------------------+
```



----



## Property Descriptions






- |void| **set_horizontal_alignment**\ (\ value\: [HorizontalAlignment](class_@globalscope.md)\ )
- [HorizontalAlignment](class_@globalscope.md) **get_horizontal_alignment**\ (\ )

Changes the alignment of the underlying [LineEdit](class_lineedit.md).


----





- |void| **set_custom_arrow_round**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_custom_arrow_rounding**\ (\ )

If `true`, the value will be rounded to a multiple of `custom_arrow_step` when interacting with the arrow buttons. Otherwise, increments the value by `custom_arrow_step` and then rounds it according to [Range.step](class_range.md).


----





- |void| **set_custom_arrow_step**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_custom_arrow_step**\ (\ )

If not `0`, sets the step when interacting with the arrow buttons of the **SpinBox**.

**Note:** [Range.value](class_range.md) will still be rounded to a multiple of [Range.step](class_range.md).


----





- |void| **set_editable**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_editable**\ (\ )

If `true`, the **SpinBox** will be editable. Otherwise, it will be read only.


----





- |void| **set_prefix**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_prefix**\ (\ )

Adds the specified prefix string before the numerical value of the **SpinBox**.


----





- |void| **set_select_all_on_focus**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_select_all_on_focus**\ (\ )

If `true`, the **SpinBox** will select the whole text when the [LineEdit](class_lineedit.md) gains focus. Clicking the up and down arrows won't trigger this behavior.


----





- |void| **set_suffix**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_suffix**\ (\ )

Adds the specified suffix string after the numerical value of the **SpinBox**.


----





- |void| **set_update_on_text_changed**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_update_on_text_changed**\ (\ )

Sets the value of the [Range](class_range.md) for this **SpinBox** when the [LineEdit](class_lineedit.md) text is *changed* instead of *submitted*. See [LineEdit.text_changed](class_lineedit.md) and [LineEdit.text_submitted](class_lineedit.md).

**Note:** If set to `true`, this will interfere with entering mathematical expressions in the **SpinBox**. The **SpinBox** will try to evaluate the expression as you type, which means symbols like a trailing `+` are removed immediately by the expression being evaluated.


----



## Method Descriptions




|void| **apply**\ (\ ) `🔗`

Applies the current value of this **SpinBox**. This is equivalent to pressing `Enter` while editing the [LineEdit](class_lineedit.md) used by the **SpinBox**. This will cause [LineEdit.text_submitted](class_lineedit.md) to be emitted and its currently contained expression to be evaluated.


----




Returns the [LineEdit](class_lineedit.md) instance from this **SpinBox**. You can use it to access properties and methods of [LineEdit](class_lineedit.md).

**Warning:** This is a required internal node, removing and freeing it may cause a crash. If you wish to hide it or any of its children, use their [CanvasItem.visible](class_canvasitem.md) property.


----



## Theme Property Descriptions





Down button icon modulation color, when the button is disabled.


----




Down button icon modulation color, when the button is hovered.


----




Down button icon modulation color.


----




Down button icon modulation color, when the button is being pressed.


----




Up button icon modulation color, when the button is disabled.


----




Up button icon modulation color, when the button is hovered.


----




Up button icon modulation color.


----




Up button icon modulation color, when the button is being pressed.


----




Vertical separation between the up and down buttons.


----




Width of the up and down buttons. If smaller than any icon set on the buttons, the respective icon may overlap neighboring elements. If smaller than `0`, the width is automatically adjusted from the icon size.


----




Width of the horizontal separation between the text input field ([LineEdit](class_lineedit.md)) and the buttons.


----




If not `0`, the minimum button width corresponds to the widest of all icons set on those buttons, even if `buttons_width` is smaller.


----




Down button icon, displayed in the middle of the down (value-decreasing) button.


----




Down button icon when the button is disabled.


----




Down button icon when the button is hovered.


----




Down button icon when the button is being pressed.


----




Up button icon, displayed in the middle of the up (value-increasing) button.


----




Up button icon when the button is disabled.


----




Up button icon when the button is hovered.


----




Up button icon when the button is being pressed.


----




Single texture representing both the up and down buttons icons. It is displayed in the middle of the buttons and does not change upon interaction. If a valid icon is assigned, it will replace `up` and `down`.


----




Background style of the down button.


----




Background style of the down button when disabled.


----




Background style of the down button when hovered.


----




Background style of the down button when being pressed.


----






----




Background style of the up button.


----




Background style of the up button when disabled.


----




Background style of the up button when hovered.


----




Background style of the up button when being pressed.


----

Related: [UI hub](../../Topic%20Hubs/UI.md) · [Library index](../../INDEX.md) · [Range](class_range.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [Expression](class_expression.md) · [LineEdit](class_lineedit.md) · [@GlobalScope](class_@globalscope.md) · [bool](class_bool.md) · [float](class_float.md) · [String](class_string.md) · [Color](class_color.md) · [int](class_int.md) · [Texture2D](class_texture2d.md) · [StyleBox](class_stylebox.md)
