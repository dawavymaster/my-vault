---
title: "Godot 4.7 - LinkButton"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_linkbutton.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_linkbutton.rst) · [Unmodified local source](../../Source%20Files/classes/class_linkbutton.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# LinkButton


**Inherits:** [BaseButton](class_basebutton.md) **<** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A button that represents a link.



## Description


A button that represents a link. This type of button is primarily used for interactions that cause a context change (like linking to a web page).

See also [BaseButton](class_basebutton.md) which contains common properties and methods associated with this node.



## Properties




```text
+-------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                       | :ref:`ellipsis_char<class_LinkButton_property_ellipsis_char>`                                                 | ``"…"``                                                                             |
+-------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+
| :ref:`FocusMode<enum_Control_FocusMode>`                          | focus_mode                                                                                                    | ``3`` (overrides :ref:`Control<class_Control_property_focus_mode>`)                 |
+-------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                       | :ref:`language<class_LinkButton_property_language>`                                                           | ``""``                                                                              |
+-------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+
| :ref:`CursorShape<enum_Control_CursorShape>`                      | mouse_default_cursor_shape                                                                                    | ``2`` (overrides :ref:`Control<class_Control_property_mouse_default_cursor_shape>`) |
+-------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+
| :ref:`StructuredTextParser<enum_TextServer_StructuredTextParser>` | :ref:`structured_text_bidi_override<class_LinkButton_property_structured_text_bidi_override>`                 | ``0``                                                                               |
+-------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`                                         | :ref:`structured_text_bidi_override_options<class_LinkButton_property_structured_text_bidi_override_options>` | ``[]``                                                                              |
+-------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                       | :ref:`text<class_LinkButton_property_text>`                                                                   | ``""``                                                                              |
+-------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+
| :ref:`TextDirection<enum_Control_TextDirection>`                  | :ref:`text_direction<class_LinkButton_property_text_direction>`                                               | ``0``                                                                               |
+-------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+
| :ref:`OverrunBehavior<enum_TextServer_OverrunBehavior>`           | :ref:`text_overrun_behavior<class_LinkButton_property_text_overrun_behavior>`                                 | ``0``                                                                               |
+-------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+
| :ref:`UnderlineMode<enum_LinkButton_UnderlineMode>`               | :ref:`underline<class_LinkButton_property_underline>`                                                         | ``0``                                                                               |
+-------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                       | :ref:`uri<class_LinkButton_property_uri>`                                                                     | ``""``                                                                              |
+-------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+
```




## Theme Properties




```text
+---------------------------------+----------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`Color<class_Color>`       | :ref:`font_color<class_LinkButton_theme_color_font_color>`                             | ``Color(0.875, 0.875, 0.875, 1)`` |
+---------------------------------+----------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`Color<class_Color>`       | :ref:`font_disabled_color<class_LinkButton_theme_color_font_disabled_color>`           | ``Color(0, 0, 0, 1)``             |
+---------------------------------+----------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`Color<class_Color>`       | :ref:`font_focus_color<class_LinkButton_theme_color_font_focus_color>`                 | ``Color(0.95, 0.95, 0.95, 1)``    |
+---------------------------------+----------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`Color<class_Color>`       | :ref:`font_hover_color<class_LinkButton_theme_color_font_hover_color>`                 | ``Color(0.95, 0.95, 0.95, 1)``    |
+---------------------------------+----------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`Color<class_Color>`       | :ref:`font_hover_pressed_color<class_LinkButton_theme_color_font_hover_pressed_color>` | ``Color(0, 0, 0, 1)``             |
+---------------------------------+----------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`Color<class_Color>`       | :ref:`font_outline_color<class_LinkButton_theme_color_font_outline_color>`             | ``Color(0, 0, 0, 1)``             |
+---------------------------------+----------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`Color<class_Color>`       | :ref:`font_pressed_color<class_LinkButton_theme_color_font_pressed_color>`             | ``Color(1, 1, 1, 1)``             |
+---------------------------------+----------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`int<class_int>`           | :ref:`outline_size<class_LinkButton_theme_constant_outline_size>`                      | ``0``                             |
+---------------------------------+----------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`int<class_int>`           | :ref:`underline_spacing<class_LinkButton_theme_constant_underline_spacing>`            | ``2``                             |
+---------------------------------+----------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`Font<class_Font>`         | :ref:`font<class_LinkButton_theme_font_font>`                                          |                                   |
+---------------------------------+----------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`int<class_int>`           | :ref:`font_size<class_LinkButton_theme_font_size_font_size>`                           |                                   |
+---------------------------------+----------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`StyleBox<class_StyleBox>` | :ref:`focus<class_LinkButton_theme_style_focus>`                                       |                                   |
+---------------------------------+----------------------------------------------------------------------------------------+-----------------------------------+
```



----



## Enumerations




enum **UnderlineMode**: `🔗`




The LinkButton will always show an underline at the bottom of its text.




The LinkButton will show an underline at the bottom of its text when the mouse cursor is over it.




The LinkButton will never show an underline at the bottom of its text.


----



## Property Descriptions






- |void| **set_ellipsis_char**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_ellipsis_char**\ (\ )

Ellipsis character used for text clipping.


----





- |void| **set_language**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_language**\ (\ )

Language code used for line-breaking and text shaping algorithms. If left empty, the current locale is used instead.


----





- |void| **set_structured_text_bidi_override**\ (\ value\: [StructuredTextParser](class_textserver.md)\ )
- [StructuredTextParser](class_textserver.md) **get_structured_text_bidi_override**\ (\ )

Set BiDi algorithm override for the structured text.


----





- |void| **set_structured_text_bidi_override_options**\ (\ value\: [Array](class_array.md)\ )
- [Array](class_array.md) **get_structured_text_bidi_override_options**\ (\ )

Set additional options for BiDi override.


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





- |void| **set_underline_mode**\ (\ value\: `UnderlineMode`\ )
- `UnderlineMode` **get_underline_mode**\ (\ )

The underline mode to use for the text.


----





- |void| **set_uri**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_uri**\ (\ )

The [URI](https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) for this **LinkButton**. If set to a valid URI, pressing the button opens the URI using the operating system's default program for the protocol (via [OS.shell_open()](class_os.md)). HTTP and HTTPS URLs open the default web browser.




```gdscript
uri = "https://godotengine.org"  # Opens the URL in the default web browser.
uri = "C:\SomeFolder"  # Opens the file explorer at the given path.
uri = "C:\SomeImage.png"  # Opens the given image in the default viewing app.
```


```csharp
Uri = "https://godotengine.org"; // Opens the URL in the default web browser.
Uri = "C:\SomeFolder"; // Opens the file explorer at the given path.
Uri = "C:\SomeImage.png"; // Opens the given image in the default viewing app.
```


----



## Theme Property Descriptions





Default text [Color](class_color.md) of the **LinkButton**.


----




Text [Color](class_color.md) used when the **LinkButton** is disabled.


----




Text [Color](class_color.md) used when the **LinkButton** is focused. Only replaces the normal text color of the button. Disabled, hovered, and pressed states take precedence over this color.


----




Text [Color](class_color.md) used when the **LinkButton** is being hovered.


----




Text [Color](class_color.md) used when the **LinkButton** is being hovered and pressed.


----




The tint of text outline of the **LinkButton**.


----




Text [Color](class_color.md) used when the **LinkButton** is being pressed.


----




The size of the text outline.

**Note:** If using a font with [FontFile.multichannel_signed_distance_field](class_fontfile.md) enabled, its [FontFile.msdf_pixel_range](class_fontfile.md) must be set to at least *twice* the value of `outline_size` for outline rendering to look correct. Otherwise, the outline may appear to be cut off earlier than intended.


----




The vertical space between the baseline of text and the underline.


----






----




Font size of the **LinkButton**'s text.


----

Related: [UI hub](../../Topic%20Hubs/UI.md) · [Library index](../../INDEX.md) · [BaseButton](class_basebutton.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [String](class_string.md) · [TextServer](class_textserver.md) · [Array](class_array.md) · [Color](class_color.md) · [int](class_int.md) · [Font](class_font.md) · [StyleBox](class_stylebox.md) · [Description](class_os.md) · [FontFile](class_fontfile.md)
