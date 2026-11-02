---
title: "Godot 4.7 - Label"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_label.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_label.rst) · [Unmodified local source](../../Source%20Files/classes/class_label.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Label


**Inherits:** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A control for displaying plain text.



## Description


A control for displaying plain text. It gives you control over the horizontal and vertical alignment and can wrap the text inside the node's bounding rectangle. It doesn't support bold, italics, or other rich text formatting. For that, use [RichTextLabel](class_richtextlabel.md) instead.

**Note:** A single Label node is not designed to display huge amounts of text. To display large amounts of text in a single node, consider using [RichTextLabel](class_richtextlabel.md) instead as it supports features like an integrated scroll bar and threading. [RichTextLabel](class_richtextlabel.md) generally performs better when displaying large amounts of text (several pages or more).



## Tutorials


- [2D Dodge The Creeps Demo](https://godotengine.org/asset-library/asset/2712)



## Properties




```text
+-----------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`AutowrapMode<enum_TextServer_AutowrapMode>`                           | :ref:`autowrap_mode<class_Label_property_autowrap_mode>`                                                 | ``0``                                                                        |
+-----------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| |bitfield|\[:ref:`LineBreakFlag<enum_TextServer_LineBreakFlag>`\]           | :ref:`autowrap_trim_flags<class_Label_property_autowrap_trim_flags>`                                     | ``192``                                                                      |
+-----------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                     | :ref:`clip_text<class_Label_property_clip_text>`                                                         | ``false``                                                                    |
+-----------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                                 | :ref:`ellipsis_char<class_Label_property_ellipsis_char>`                                                 | ``"…"``                                                                      |
+-----------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`HorizontalAlignment<enum_@GlobalScope_HorizontalAlignment>`           | :ref:`horizontal_alignment<class_Label_property_horizontal_alignment>`                                   | ``0``                                                                        |
+-----------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| |bitfield|\[:ref:`JustificationFlag<enum_TextServer_JustificationFlag>`\]   | :ref:`justification_flags<class_Label_property_justification_flags>`                                     | ``163``                                                                      |
+-----------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`LabelSettings<class_LabelSettings>`                                   | :ref:`label_settings<class_Label_property_label_settings>`                                               |                                                                              |
+-----------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                                 | :ref:`language<class_Label_property_language>`                                                           | ``""``                                                                       |
+-----------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                                       | :ref:`lines_skipped<class_Label_property_lines_skipped>`                                                 | ``0``                                                                        |
+-----------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                                       | :ref:`max_lines_visible<class_Label_property_max_lines_visible>`                                         | ``-1``                                                                       |
+-----------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`MouseFilter<enum_Control_MouseFilter>`                                | mouse_filter                                                                                             | ``2`` (overrides :ref:`Control<class_Control_property_mouse_filter>`)        |
+-----------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                                 | :ref:`paragraph_separator<class_Label_property_paragraph_separator>`                                     | ``"\\n"``                                                                    |
+-----------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| |bitfield|\[:ref:`SizeFlags<enum_Control_SizeFlags>`\]                      | size_flags_vertical                                                                                      | ``4`` (overrides :ref:`Control<class_Control_property_size_flags_vertical>`) |
+-----------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`StructuredTextParser<enum_TextServer_StructuredTextParser>`           | :ref:`structured_text_bidi_override<class_Label_property_structured_text_bidi_override>`                 | ``0``                                                                        |
+-----------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`                                                   | :ref:`structured_text_bidi_override_options<class_Label_property_structured_text_bidi_override_options>` | ``[]``                                                                       |
+-----------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`PackedFloat32Array<class_PackedFloat32Array>`                         | :ref:`tab_stops<class_Label_property_tab_stops>`                                                         | ``PackedFloat32Array()``                                                     |
+-----------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                                 | :ref:`text<class_Label_property_text>`                                                                   | ``""``                                                                       |
+-----------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`TextDirection<enum_Control_TextDirection>`                            | :ref:`text_direction<class_Label_property_text_direction>`                                               | ``0``                                                                        |
+-----------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`OverrunBehavior<enum_TextServer_OverrunBehavior>`                     | :ref:`text_overrun_behavior<class_Label_property_text_overrun_behavior>`                                 | ``0``                                                                        |
+-----------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                     | :ref:`uppercase<class_Label_property_uppercase>`                                                         | ``false``                                                                    |
+-----------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`VerticalAlignment<enum_@GlobalScope_VerticalAlignment>`               | :ref:`vertical_alignment<class_Label_property_vertical_alignment>`                                       | ``0``                                                                        |
+-----------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                                       | :ref:`visible_characters<class_Label_property_visible_characters>`                                       | ``-1``                                                                       |
+-----------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`VisibleCharactersBehavior<enum_TextServer_VisibleCharactersBehavior>` | :ref:`visible_characters_behavior<class_Label_property_visible_characters_behavior>`                     | ``0``                                                                        |
+-----------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                                   | :ref:`visible_ratio<class_Label_property_visible_ratio>`                                                 | ``1.0``                                                                      |
+-----------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
```




## Methods




```text
+---------------------------+-----------------------------------------------------------------------------------------------------------------+
| :ref:`Rect2<class_Rect2>` | :ref:`get_character_bounds<class_Label_method_get_character_bounds>`\ (\ pos\: :ref:`int<class_int>`\ ) |const| |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`     | :ref:`get_line_count<class_Label_method_get_line_count>`\ (\ ) |const|                                          |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`     | :ref:`get_line_height<class_Label_method_get_line_height>`\ (\ line\: :ref:`int<class_int>` = -1\ ) |const|     |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`     | :ref:`get_total_character_count<class_Label_method_get_total_character_count>`\ (\ ) |const|                    |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`     | :ref:`get_visible_line_count<class_Label_method_get_visible_line_count>`\ (\ ) |const|                          |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+
```




## Theme Properties




```text
+---------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`Color<class_Color>`       | :ref:`font_color<class_Label_theme_color_font_color>`                      | ``Color(1, 1, 1, 1)`` |
+---------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`Color<class_Color>`       | :ref:`font_outline_color<class_Label_theme_color_font_outline_color>`      | ``Color(0, 0, 0, 1)`` |
+---------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`Color<class_Color>`       | :ref:`font_shadow_color<class_Label_theme_color_font_shadow_color>`        | ``Color(0, 0, 0, 0)`` |
+---------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`           | :ref:`line_spacing<class_Label_theme_constant_line_spacing>`               | ``3``                 |
+---------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`           | :ref:`outline_size<class_Label_theme_constant_outline_size>`               | ``0``                 |
+---------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`           | :ref:`paragraph_spacing<class_Label_theme_constant_paragraph_spacing>`     | ``0``                 |
+---------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`           | :ref:`shadow_offset_x<class_Label_theme_constant_shadow_offset_x>`         | ``1``                 |
+---------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`           | :ref:`shadow_offset_y<class_Label_theme_constant_shadow_offset_y>`         | ``1``                 |
+---------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`           | :ref:`shadow_outline_size<class_Label_theme_constant_shadow_outline_size>` | ``1``                 |
+---------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`Font<class_Font>`         | :ref:`font<class_Label_theme_font_font>`                                   |                       |
+---------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`           | :ref:`font_size<class_Label_theme_font_size_font_size>`                    |                       |
+---------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`StyleBox<class_StyleBox>` | :ref:`focus<class_Label_theme_style_focus>`                                |                       |
+---------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`StyleBox<class_StyleBox>` | :ref:`normal<class_Label_theme_style_normal>`                              |                       |
+---------------------------------+----------------------------------------------------------------------------+-----------------------+
```



----



## Property Descriptions






- |void| **set_autowrap_mode**\ (\ value\: [AutowrapMode](class_textserver.md)\ )
- [AutowrapMode](class_textserver.md) **get_autowrap_mode**\ (\ )

If set to something other than [TextServer.AUTOWRAP_OFF](class_textserver.md), the text gets wrapped inside the node's bounding rectangle. If you resize the node, it will change its height automatically to show all the text.

**Note:** Labels with autowrapping enabled must have a custom maximum width configured to work correctly, either through the Label's own [Control.custom_maximum_size](class_control.md) or as a result of a propagated maximum size from a parent Control with [Control.propagate_maximum_size](class_control.md) enabled.


----



|bitfield|\[[LineBreakFlag](class_textserver.md)\] **autowrap_trim_flags** = `192` `🔗`


- |void| **set_autowrap_trim_flags**\ (\ value\: |bitfield|\[[LineBreakFlag](class_textserver.md)\]\ )
- |bitfield|\[[LineBreakFlag](class_textserver.md)\] **get_autowrap_trim_flags**\ (\ )

Autowrap space trimming flags. See [TextServer.BREAK_TRIM_START_EDGE_SPACES](class_textserver.md) and [TextServer.BREAK_TRIM_END_EDGE_SPACES](class_textserver.md) for more info.


----





- |void| **set_clip_text**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_clipping_text**\ (\ )

If `true`, the Label only shows the text that fits inside its bounding rectangle and will clip text horizontally.


----





- |void| **set_ellipsis_char**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_ellipsis_char**\ (\ )

Ellipsis character used for text clipping.


----





- |void| **set_horizontal_alignment**\ (\ value\: [HorizontalAlignment](class_@globalscope.md)\ )
- [HorizontalAlignment](class_@globalscope.md) **get_horizontal_alignment**\ (\ )

Controls the text's horizontal alignment. Supports left, center, right, and fill (also known as justify).


----



|bitfield|\[[JustificationFlag](class_textserver.md)\] **justification_flags** = `163` `🔗`


- |void| **set_justification_flags**\ (\ value\: |bitfield|\[[JustificationFlag](class_textserver.md)\]\ )
- |bitfield|\[[JustificationFlag](class_textserver.md)\] **get_justification_flags**\ (\ )

Line fill alignment rules.


----





- |void| **set_label_settings**\ (\ value\: [LabelSettings](class_labelsettings.md)\ )
- [LabelSettings](class_labelsettings.md) **get_label_settings**\ (\ )

A [LabelSettings](class_labelsettings.md) resource that can be shared between multiple **Label** nodes. Takes priority over theme properties.


----





- |void| **set_language**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_language**\ (\ )

Language code used for line-breaking and text shaping algorithms. If left empty, the current locale is used instead.


----





- |void| **set_lines_skipped**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_lines_skipped**\ (\ )

The number of the lines ignored and not displayed from the start of the `text` value.


----





- |void| **set_max_lines_visible**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_max_lines_visible**\ (\ )

Limits the lines of text the node shows on screen.


----





- |void| **set_paragraph_separator**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_paragraph_separator**\ (\ )

String used as a paragraph separator. Each paragraph is processed independently, in its own BiDi context.


----





- |void| **set_structured_text_bidi_override**\ (\ value\: [StructuredTextParser](class_textserver.md)\ )
- [StructuredTextParser](class_textserver.md) **get_structured_text_bidi_override**\ (\ )

Set BiDi algorithm override for the structured text.


----





- |void| **set_structured_text_bidi_override_options**\ (\ value\: [Array](class_array.md)\ )
- [Array](class_array.md) **get_structured_text_bidi_override_options**\ (\ )

Set additional options for BiDi override.


----





- |void| **set_tab_stops**\ (\ value\: [PackedFloat32Array](class_packedfloat32array.md)\ )
- [PackedFloat32Array](class_packedfloat32array.md) **get_tab_stops**\ (\ )

Aligns text to the given tab-stops.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedFloat32Array](class_packedfloat32array.md) for more details.


----





- |void| **set_text**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_text**\ (\ )

The text to display on screen.


----





- |void| **set_text_direction**\ (\ value\: [TextDirection](class_control.md)\ )
- [TextDirection](class_control.md) **get_text_direction**\ (\ )

Base text writing direction.


----





- |void| **set_text_overrun_behavior**\ (\ value\: [OverrunBehavior](class_textserver.md)\ )
- [OverrunBehavior](class_textserver.md) **get_text_overrun_behavior**\ (\ )

The clipping behavior when the text exceeds the node's bounding rectangle.


----





- |void| **set_uppercase**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_uppercase**\ (\ )

If `true`, all the text displays as UPPERCASE.


----





- |void| **set_vertical_alignment**\ (\ value\: [VerticalAlignment](class_@globalscope.md)\ )
- [VerticalAlignment](class_@globalscope.md) **get_vertical_alignment**\ (\ )

Controls the text's vertical alignment. Supports top, center, bottom, and fill.


----





- |void| **set_visible_characters**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_visible_characters**\ (\ )

The number of characters to display. If set to `-1`, all characters are displayed. This can be useful when animating the text appearing in a dialog box.

**Note:** Setting this property updates `visible_ratio` accordingly.

**Note:** Characters are counted as Unicode codepoints. A single visible grapheme may contain multiple codepoints (e.g. certain emoji use three codepoints). A single codepoint may contain two UTF-16 characters, which are used in C# strings.


----





- |void| **set_visible_characters_behavior**\ (\ value\: [VisibleCharactersBehavior](class_textserver.md)\ )
- [VisibleCharactersBehavior](class_textserver.md) **get_visible_characters_behavior**\ (\ )

The clipping behavior when `visible_characters` or `visible_ratio` is set.


----





- |void| **set_visible_ratio**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_visible_ratio**\ (\ )

The fraction of characters to display, relative to the total number of characters (see `get_total_character_count()`). If set to `1.0`, all characters are displayed. If set to `0.5`, only half of the characters will be displayed. This can be useful when animating the text appearing in a dialog box.

**Note:** Setting this property updates `visible_characters` accordingly.


----



## Method Descriptions





Returns the bounding rectangle of the character at position `pos` in the label's local coordinate system. If the character is a non-visual character or `pos` is outside the valid range, an empty [Rect2](class_rect2.md) is returned. If the character is a part of a composite grapheme, the bounding rectangle of the whole grapheme is returned.


----




Returns the number of lines of text the Label has.


----




Returns the height of the line `line`.

If `line` is set to `-1`, returns the biggest line height.

If there are no lines, returns font size in pixels.


----




Returns the total number of printable characters in the text (excluding spaces and newlines).


----




Returns the number of lines shown. Useful if the **Label**'s height cannot currently display all lines.


----



## Theme Property Descriptions





Default text [Color](class_color.md) of the **Label**.


----




The color of text outline.


----






----




Additional vertical spacing between lines (in pixels), spacing is added to line descent. This value can be negative.


----




Text outline size.

**Note:** If using a font with [FontFile.multichannel_signed_distance_field](class_fontfile.md) enabled, its [FontFile.msdf_pixel_range](class_fontfile.md) must be set to at least *twice* the value of `outline_size` for outline rendering to look correct. Otherwise, the outline may appear to be cut off earlier than intended.

**Note:** Using a value that is larger than half the font size is not recommended, as the font outline may fail to be fully closed in this case.


----




Vertical space between paragraphs. Added on top of `line_spacing`.


----




The horizontal offset of the text's shadow.


----




The vertical offset of the text's shadow.


----




The size of the shadow outline.


----






----




Font size of the **Label**'s text.


----






----




Background [StyleBox](class_stylebox.md) for the **Label**.

Related: [UI hub](../../Topic%20Hubs/UI.md) · [Library index](../../INDEX.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [RichTextLabel](class_richtextlabel.md) · [TextServer](class_textserver.md) · [bool](class_bool.md) · [String](class_string.md) · [@GlobalScope](class_@globalscope.md) · [LabelSettings](class_labelsettings.md) · [int](class_int.md) · [Array](class_array.md) · [PackedFloat32Array](class_packedfloat32array.md) · [float](class_float.md) · [Rect2](class_rect2.md) · [Color](class_color.md) · [Font](class_font.md) · [StyleBox](class_stylebox.md) · [FontFile](class_fontfile.md)
