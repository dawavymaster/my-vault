---
title: "Godot 4.7 - Button"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_button.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_button.rst) · [Unmodified local source](../../Source%20Files/classes/class_button.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Button


**Inherits:** [BaseButton](class_basebutton.md) **<** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [CheckBox](class_checkbox.md), [CheckButton](class_checkbutton.md), [ColorPickerButton](class_colorpickerbutton.md), [MenuButton](class_menubutton.md), [OptionButton](class_optionbutton.md)

A themed button that can contain text and an icon.



## Description


**Button** is the standard themed button. It can contain text and an icon, and it will display them according to the current [Theme](class_theme.md).

**Example:** Create a button and connect a method that will be called when the button is pressed:




```gdscript
func _ready():
    var button = Button.new()
    button.text = "Click me"
    button.pressed.connect(_button_pressed)
    add_child(button)

func _button_pressed():
    print("Hello world!")
```


```csharp
public override void _Ready()
{
    var button = new Button();
    button.Text = "Click me";
    button.Pressed += ButtonPressed;
    AddChild(button);
}

private void ButtonPressed()
{
    GD.Print("Hello world!");
}
```

See also [BaseButton](class_basebutton.md) which contains common properties and methods associated with this node.

**Note:** Buttons support multitouch via touch input, allowing multiple buttons to be pressed at the same time. Otherwise, mouse input is used, limiting interaction to one button press at a time.



## Tutorials


- [2D Dodge The Creeps Demo](https://godotengine.org/asset-library/asset/2712)

- [Operating System Testing Demo](https://godotengine.org/asset-library/asset/2789)



## Properties




```text
+-------------------------------------------------------------------+-------------------------------------------------------------------------------+-----------+
| :ref:`HorizontalAlignment<enum_@GlobalScope_HorizontalAlignment>` | :ref:`alignment<class_Button_property_alignment>`                             | ``1``     |
+-------------------------------------------------------------------+-------------------------------------------------------------------------------+-----------+
| :ref:`AutowrapMode<enum_TextServer_AutowrapMode>`                 | :ref:`autowrap_mode<class_Button_property_autowrap_mode>`                     | ``0``     |
+-------------------------------------------------------------------+-------------------------------------------------------------------------------+-----------+
| |bitfield|\[:ref:`LineBreakFlag<enum_TextServer_LineBreakFlag>`\] | :ref:`autowrap_trim_flags<class_Button_property_autowrap_trim_flags>`         | ``128``   |
+-------------------------------------------------------------------+-------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                           | :ref:`clip_text<class_Button_property_clip_text>`                             | ``false`` |
+-------------------------------------------------------------------+-------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                           | :ref:`expand_icon<class_Button_property_expand_icon>`                         | ``false`` |
+-------------------------------------------------------------------+-------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                           | :ref:`flat<class_Button_property_flat>`                                       | ``false`` |
+-------------------------------------------------------------------+-------------------------------------------------------------------------------+-----------+
| :ref:`Texture2D<class_Texture2D>`                                 | :ref:`icon<class_Button_property_icon>`                                       |           |
+-------------------------------------------------------------------+-------------------------------------------------------------------------------+-----------+
| :ref:`HorizontalAlignment<enum_@GlobalScope_HorizontalAlignment>` | :ref:`icon_alignment<class_Button_property_icon_alignment>`                   | ``0``     |
+-------------------------------------------------------------------+-------------------------------------------------------------------------------+-----------+
| :ref:`String<class_String>`                                       | :ref:`language<class_Button_property_language>`                               | ``""``    |
+-------------------------------------------------------------------+-------------------------------------------------------------------------------+-----------+
| :ref:`String<class_String>`                                       | :ref:`text<class_Button_property_text>`                                       | ``""``    |
+-------------------------------------------------------------------+-------------------------------------------------------------------------------+-----------+
| :ref:`TextDirection<enum_Control_TextDirection>`                  | :ref:`text_direction<class_Button_property_text_direction>`                   | ``0``     |
+-------------------------------------------------------------------+-------------------------------------------------------------------------------+-----------+
| :ref:`OverrunBehavior<enum_TextServer_OverrunBehavior>`           | :ref:`text_overrun_behavior<class_Button_property_text_overrun_behavior>`     | ``0``     |
+-------------------------------------------------------------------+-------------------------------------------------------------------------------+-----------+
| :ref:`VerticalAlignment<enum_@GlobalScope_VerticalAlignment>`     | :ref:`vertical_icon_alignment<class_Button_property_vertical_icon_alignment>` | ``1``     |
+-------------------------------------------------------------------+-------------------------------------------------------------------------------+-----------+
```




## Theme Properties




```text
+-----------------------------------+-----------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`font_color<class_Button_theme_color_font_color>`                                  | ``Color(0.875, 0.875, 0.875, 1)``   |
+-----------------------------------+-----------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`font_disabled_color<class_Button_theme_color_font_disabled_color>`                | ``Color(0.875, 0.875, 0.875, 0.5)`` |
+-----------------------------------+-----------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`font_focus_color<class_Button_theme_color_font_focus_color>`                      | ``Color(0.95, 0.95, 0.95, 1)``      |
+-----------------------------------+-----------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`font_hover_color<class_Button_theme_color_font_hover_color>`                      | ``Color(0.95, 0.95, 0.95, 1)``      |
+-----------------------------------+-----------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`font_hover_pressed_color<class_Button_theme_color_font_hover_pressed_color>`      | ``Color(1, 1, 1, 1)``               |
+-----------------------------------+-----------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`font_outline_color<class_Button_theme_color_font_outline_color>`                  | ``Color(0, 0, 0, 1)``               |
+-----------------------------------+-----------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`font_pressed_color<class_Button_theme_color_font_pressed_color>`                  | ``Color(1, 1, 1, 1)``               |
+-----------------------------------+-----------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`icon_disabled_color<class_Button_theme_color_icon_disabled_color>`                | ``Color(1, 1, 1, 0.4)``             |
+-----------------------------------+-----------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`icon_focus_color<class_Button_theme_color_icon_focus_color>`                      | ``Color(1, 1, 1, 1)``               |
+-----------------------------------+-----------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`icon_hover_color<class_Button_theme_color_icon_hover_color>`                      | ``Color(1, 1, 1, 1)``               |
+-----------------------------------+-----------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`icon_hover_pressed_color<class_Button_theme_color_icon_hover_pressed_color>`      | ``Color(1, 1, 1, 1)``               |
+-----------------------------------+-----------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`icon_normal_color<class_Button_theme_color_icon_normal_color>`                    | ``Color(1, 1, 1, 1)``               |
+-----------------------------------+-----------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`icon_pressed_color<class_Button_theme_color_icon_pressed_color>`                  | ``Color(1, 1, 1, 1)``               |
+-----------------------------------+-----------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`align_to_largest_stylebox<class_Button_theme_constant_align_to_largest_stylebox>` | ``0``                               |
+-----------------------------------+-----------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`h_separation<class_Button_theme_constant_h_separation>`                           | ``4``                               |
+-----------------------------------+-----------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`icon_max_width<class_Button_theme_constant_icon_max_width>`                       | ``0``                               |
+-----------------------------------+-----------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`line_spacing<class_Button_theme_constant_line_spacing>`                           | ``0``                               |
+-----------------------------------+-----------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`outline_size<class_Button_theme_constant_outline_size>`                           | ``0``                               |
+-----------------------------------+-----------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Font<class_Font>`           | :ref:`font<class_Button_theme_font_font>`                                               |                                     |
+-----------------------------------+-----------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`font_size<class_Button_theme_font_size_font_size>`                                |                                     |
+-----------------------------------+-----------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`icon<class_Button_theme_icon_icon>`                                               |                                     |
+-----------------------------------+-----------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`disabled<class_Button_theme_style_disabled>`                                      |                                     |
+-----------------------------------+-----------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`disabled_mirrored<class_Button_theme_style_disabled_mirrored>`                    |                                     |
+-----------------------------------+-----------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`focus<class_Button_theme_style_focus>`                                            |                                     |
+-----------------------------------+-----------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`hover<class_Button_theme_style_hover>`                                            |                                     |
+-----------------------------------+-----------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`hover_mirrored<class_Button_theme_style_hover_mirrored>`                          |                                     |
+-----------------------------------+-----------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`hover_pressed<class_Button_theme_style_hover_pressed>`                            |                                     |
+-----------------------------------+-----------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`hover_pressed_mirrored<class_Button_theme_style_hover_pressed_mirrored>`          |                                     |
+-----------------------------------+-----------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`normal<class_Button_theme_style_normal>`                                          |                                     |
+-----------------------------------+-----------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`normal_mirrored<class_Button_theme_style_normal_mirrored>`                        |                                     |
+-----------------------------------+-----------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`pressed<class_Button_theme_style_pressed>`                                        |                                     |
+-----------------------------------+-----------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`pressed_mirrored<class_Button_theme_style_pressed_mirrored>`                      |                                     |
+-----------------------------------+-----------------------------------------------------------------------------------------+-------------------------------------+
```



----



## Property Descriptions






- |void| **set_text_alignment**\ (\ value\: [HorizontalAlignment](class_@globalscope.md)\ )
- [HorizontalAlignment](class_@globalscope.md) **get_text_alignment**\ (\ )

Text alignment policy for the button's text.


----





- |void| **set_autowrap_mode**\ (\ value\: [AutowrapMode](class_textserver.md)\ )
- [AutowrapMode](class_textserver.md) **get_autowrap_mode**\ (\ )

If set to something other than [TextServer.AUTOWRAP_OFF](class_textserver.md), the text gets wrapped inside the node's bounding rectangle.


----



|bitfield|\[[LineBreakFlag](class_textserver.md)\] **autowrap_trim_flags** = `128` `🔗`


- |void| **set_autowrap_trim_flags**\ (\ value\: |bitfield|\[[LineBreakFlag](class_textserver.md)\]\ )
- |bitfield|\[[LineBreakFlag](class_textserver.md)\] **get_autowrap_trim_flags**\ (\ )

Autowrap space trimming flags. See [TextServer.BREAK_TRIM_START_EDGE_SPACES](class_textserver.md) and [TextServer.BREAK_TRIM_END_EDGE_SPACES](class_textserver.md) for more info.


----





- |void| **set_clip_text**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_clip_text**\ (\ )

If `true`, text that is too large to fit the button is clipped horizontally. If `false`, the button will always be wide enough to hold the text. The text is not vertically clipped, and the button's height is not affected by this property.


----





- |void| **set_expand_icon**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_expand_icon**\ (\ )

When enabled, the button's icon will expand/shrink to fit the button's size while keeping its aspect. See also `icon_max_width`.


----





- |void| **set_flat**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_flat**\ (\ )

Flat buttons don't display decoration.


----





- |void| **set_button_icon**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_button_icon**\ (\ )

Button's icon, if text is present the icon will be placed before the text.

To edit margin and spacing of the icon, use `h_separation` theme property and `content_margin_*` properties of the used [StyleBox](class_stylebox.md)\ es.


----





- |void| **set_icon_alignment**\ (\ value\: [HorizontalAlignment](class_@globalscope.md)\ )
- [HorizontalAlignment](class_@globalscope.md) **get_icon_alignment**\ (\ )

Specifies if the icon should be aligned horizontally to the left, right, or center of a button. Uses the same [HorizontalAlignment](class_@globalscope.md) constants as the text alignment. If centered horizontally and vertically, text will draw on top of the icon.


----





- |void| **set_language**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_language**\ (\ )

Language code used for line-breaking and text shaping algorithms. If left empty, the current locale is used instead.


----





- |void| **set_text**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_text**\ (\ )

The button's text that will be displayed inside the button's area.


----





- |void| **set_text_direction**\ (\ value\: [TextDirection](class_control.md)\ )
- [TextDirection](class_control.md) **get_text_direction**\ (\ )

Base text writing direction.


----





- |void| **set_text_overrun_behavior**\ (\ value\: [OverrunBehavior](class_textserver.md)\ )
- [OverrunBehavior](class_textserver.md) **get_text_overrun_behavior**\ (\ )

Sets the clipping behavior when the text exceeds the node's bounding rectangle.


----





- |void| **set_vertical_icon_alignment**\ (\ value\: [VerticalAlignment](class_@globalscope.md)\ )
- [VerticalAlignment](class_@globalscope.md) **get_vertical_icon_alignment**\ (\ )

Specifies if the icon should be aligned vertically to the top, bottom, or center of a button. Uses the same [VerticalAlignment](class_@globalscope.md) constants as the text alignment. If centered horizontally and vertically, text will draw on top of the icon.


----



## Theme Property Descriptions





Default text [Color](class_color.md) of the **Button**.


----




Text [Color](class_color.md) used when the **Button** is disabled.


----




Text [Color](class_color.md) used when the **Button** is focused. Only replaces the normal text color of the button. Disabled, hovered, and pressed states take precedence over this color.


----




Text [Color](class_color.md) used when the **Button** is being hovered.


----




Text [Color](class_color.md) used when the **Button** is being hovered and pressed.


----




The tint of text outline of the **Button**.


----




Text [Color](class_color.md) used when the **Button** is being pressed.


----




Icon modulate [Color](class_color.md) used when the **Button** is disabled.


----




Icon modulate [Color](class_color.md) used when the **Button** is focused. Only replaces the normal modulate color of the button. Disabled, hovered, and pressed states take precedence over this color.


----




Icon modulate [Color](class_color.md) used when the **Button** is being hovered.


----




Icon modulate [Color](class_color.md) used when the **Button** is being hovered and pressed.


----




Default icon modulate [Color](class_color.md) of the **Button**.


----




Icon modulate [Color](class_color.md) used when the **Button** is being pressed.


----




This constant acts as a boolean. If `true`, the minimum size of the button and text/icon alignment is always based on the largest stylebox margins, otherwise it's based on the current button state stylebox margins.


----




The horizontal space between **Button**'s icon and text. Negative values will be treated as `0` when used.


----




The maximum allowed width of the **Button**'s icon. This limit is applied on top of the default size of the icon, or its expanded size if `expand_icon` is `true`. The height is adjusted according to the icon's ratio. If the button has additional icons (e.g. [CheckBox](class_checkbox.md)), they will also be limited.


----




Additional vertical spacing between lines (in pixels), spacing is added to line descent. This value can be negative.


----




The size of the text outline.

**Note:** If using a font with [FontFile.multichannel_signed_distance_field](class_fontfile.md) enabled, its [FontFile.msdf_pixel_range](class_fontfile.md) must be set to at least *twice* the value of `outline_size` for outline rendering to look correct. Otherwise, the outline may appear to be cut off earlier than intended.


----






----




Font size of the **Button**'s text.


----




Default icon for the **Button**. Appears only if `icon` is not assigned.


----






----






----






----






----






----






----






----




Default [StyleBox](class_stylebox.md) for the **Button**.


----




Default [StyleBox](class_stylebox.md) for the **Button** (for right-to-left layouts).


----






----

Related: [UI hub](../../Topic%20Hubs/UI.md) · [Library index](../../INDEX.md) · [BaseButton](class_basebutton.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [CheckBox](class_checkbox.md) · [CheckButton](class_checkbutton.md) · [ColorPickerButton](class_colorpickerbutton.md) · [MenuButton](class_menubutton.md) · [OptionButton](class_optionbutton.md) · [Theme](class_theme.md) · [@GlobalScope](class_@globalscope.md) · [TextServer](class_textserver.md) · [bool](class_bool.md) · [Texture2D](class_texture2d.md) · [String](class_string.md) · [Color](class_color.md) · [int](class_int.md) · [Font](class_font.md) · [StyleBox](class_stylebox.md) · [FontFile](class_fontfile.md)
