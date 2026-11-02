---
title: "Godot 4.7 - LabelSettings"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_labelsettings.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_labelsettings.rst) · [Unmodified local source](../../Source%20Files/classes/class_labelsettings.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# LabelSettings


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Provides common settings to customize the text in a [Label](class_label.md).



## Description


**LabelSettings** is a resource that provides common settings to customize the text in a [Label](class_label.md). It will take priority over the properties defined in [Control.theme](class_control.md). The resource can be shared between multiple labels and changed on the fly, so it's convenient and flexible way to setup text style.



## Properties




```text
+-------------------------------+--------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`Font<class_Font>`       | :ref:`font<class_LabelSettings_property_font>`                                                               |                       |
+-------------------------------+--------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`Color<class_Color>`     | :ref:`font_color<class_LabelSettings_property_font_color>`                                                   | ``Color(1, 1, 1, 1)`` |
+-------------------------------+--------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`         | :ref:`font_size<class_LabelSettings_property_font_size>`                                                     | ``16``                |
+-------------------------------+--------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`     | :ref:`line_spacing<class_LabelSettings_property_line_spacing>`                                               | ``3.0``               |
+-------------------------------+--------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`Color<class_Color>`     | :ref:`outline_color<class_LabelSettings_property_outline_color>`                                             | ``Color(1, 1, 1, 1)`` |
+-------------------------------+--------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`         | :ref:`outline_size<class_LabelSettings_property_outline_size>`                                               | ``0``                 |
+-------------------------------+--------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`     | :ref:`paragraph_spacing<class_LabelSettings_property_paragraph_spacing>`                                     | ``0.0``               |
+-------------------------------+--------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`Color<class_Color>`     | :ref:`shadow_color<class_LabelSettings_property_shadow_color>`                                               | ``Color(0, 0, 0, 0)`` |
+-------------------------------+--------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`shadow_offset<class_LabelSettings_property_shadow_offset>`                                             | ``Vector2(1, 1)``     |
+-------------------------------+--------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`         | :ref:`shadow_size<class_LabelSettings_property_shadow_size>`                                                 | ``1``                 |
+-------------------------------+--------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`         | :ref:`stacked_outline_count<class_LabelSettings_property_stacked_outline_count>`                             | ``0``                 |
+-------------------------------+--------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`Color<class_Color>`     | :ref:`stacked_outline_{index}/color<class_LabelSettings_property_stacked_outline_{index}/color>`             | ``Color(0, 0, 0, 1)`` |
+-------------------------------+--------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`         | :ref:`stacked_outline_{index}/size<class_LabelSettings_property_stacked_outline_{index}/size>`               | ``0``                 |
+-------------------------------+--------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`         | :ref:`stacked_shadow_count<class_LabelSettings_property_stacked_shadow_count>`                               | ``0``                 |
+-------------------------------+--------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`Color<class_Color>`     | :ref:`stacked_shadow_{index}/color<class_LabelSettings_property_stacked_shadow_{index}/color>`               | ``Color(0, 0, 0, 1)`` |
+-------------------------------+--------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`stacked_shadow_{index}/offset<class_LabelSettings_property_stacked_shadow_{index}/offset>`             | ``Vector2(1, 1)``     |
+-------------------------------+--------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`         | :ref:`stacked_shadow_{index}/outline_size<class_LabelSettings_property_stacked_shadow_{index}/outline_size>` | ``0``                 |
+-------------------------------+--------------------------------------------------------------------------------------------------------------+-----------------------+
```




## Methods




```text
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`add_stacked_outline<class_LabelSettings_method_add_stacked_outline>`\ (\ index\: :ref:`int<class_int>` = -1\ )                                                  |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`add_stacked_shadow<class_LabelSettings_method_add_stacked_shadow>`\ (\ index\: :ref:`int<class_int>` = -1\ )                                                    |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Color<class_Color>`     | :ref:`get_stacked_outline_color<class_LabelSettings_method_get_stacked_outline_color>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                   |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`         | :ref:`get_stacked_outline_size<class_LabelSettings_method_get_stacked_outline_size>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                     |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Color<class_Color>`     | :ref:`get_stacked_shadow_color<class_LabelSettings_method_get_stacked_shadow_color>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                     |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`get_stacked_shadow_offset<class_LabelSettings_method_get_stacked_shadow_offset>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                   |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`         | :ref:`get_stacked_shadow_outline_size<class_LabelSettings_method_get_stacked_shadow_outline_size>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                       |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`move_stacked_outline<class_LabelSettings_method_move_stacked_outline>`\ (\ from_index\: :ref:`int<class_int>`, to_position\: :ref:`int<class_int>`\ )           |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`move_stacked_shadow<class_LabelSettings_method_move_stacked_shadow>`\ (\ from_index\: :ref:`int<class_int>`, to_position\: :ref:`int<class_int>`\ )             |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`remove_stacked_outline<class_LabelSettings_method_remove_stacked_outline>`\ (\ index\: :ref:`int<class_int>`\ )                                                 |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`remove_stacked_shadow<class_LabelSettings_method_remove_stacked_shadow>`\ (\ index\: :ref:`int<class_int>`\ )                                                   |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`set_stacked_outline_color<class_LabelSettings_method_set_stacked_outline_color>`\ (\ index\: :ref:`int<class_int>`, color\: :ref:`Color<class_Color>`\ )        |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`set_stacked_outline_size<class_LabelSettings_method_set_stacked_outline_size>`\ (\ index\: :ref:`int<class_int>`, size\: :ref:`int<class_int>`\ )               |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`set_stacked_shadow_color<class_LabelSettings_method_set_stacked_shadow_color>`\ (\ index\: :ref:`int<class_int>`, color\: :ref:`Color<class_Color>`\ )          |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`set_stacked_shadow_offset<class_LabelSettings_method_set_stacked_shadow_offset>`\ (\ index\: :ref:`int<class_int>`, offset\: :ref:`Vector2<class_Vector2>`\ )   |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`set_stacked_shadow_outline_size<class_LabelSettings_method_set_stacked_shadow_outline_size>`\ (\ index\: :ref:`int<class_int>`, size\: :ref:`int<class_int>`\ ) |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_font**\ (\ value\: [Font](class_font.md)\ )
- [Font](class_font.md) **get_font**\ (\ )



----





- |void| **set_font_color**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_font_color**\ (\ )

Color of the text.


----





- |void| **set_font_size**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_font_size**\ (\ )

Size of the text.


----





- |void| **set_line_spacing**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_line_spacing**\ (\ )

Additional vertical spacing between lines (in pixels), spacing is added to line descent. This value can be negative.


----





- |void| **set_outline_color**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_outline_color**\ (\ )

The color of the outline.


----





- |void| **set_outline_size**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_outline_size**\ (\ )

Text outline size.


----





- |void| **set_paragraph_spacing**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_paragraph_spacing**\ (\ )

Vertical space between paragraphs. Added on top of `line_spacing`.


----





- |void| **set_shadow_color**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_shadow_color**\ (\ )

Color of the shadow effect. If alpha is `0`, no shadow will be drawn.


----





- |void| **set_shadow_offset**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_shadow_offset**\ (\ )

Offset of the shadow effect, in pixels.


----





- |void| **set_shadow_size**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_shadow_size**\ (\ )

Size of the shadow effect.


----





- |void| **set_stacked_outline_count**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_stacked_outline_count**\ (\ )

The number of stacked outlines.


----




The color of the outline at `index`.

**Note:** `index` is a value in the `0 .. stacked_outline_count - 1` range.


----




The size of the outline at `index`.

**Note:** `index` is a value in the `0 .. stacked_outline_count - 1` range.


----





- |void| **set_stacked_shadow_count**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_stacked_shadow_count**\ (\ )

The number of stacked shadows.


----




The color of the shadow at `index`.

**Note:** `index` is a value in the `0 .. stacked_shadow_count - 1` range.


----




The offset of the shadow at `index`.

**Note:** `index` is a value in the `0 .. stacked_shadow_count - 1` range.


----




The size of the shadow outline at `index`.

**Note:** `index` is a value in the `0 .. stacked_shadow_count - 1` range.


----



## Method Descriptions




|void| **add_stacked_outline**\ (\ index\: [int](class_int.md) = -1\ ) `🔗`

Adds a new stacked outline to the label at the given `index`. If `index` is `-1`, the new stacked outline will be added at the end of the list.


----



|void| **add_stacked_shadow**\ (\ index\: [int](class_int.md) = -1\ ) `🔗`

Adds a new stacked shadow to the label at the given `index`. If `index` is `-1`, the new stacked shadow will be added at the end of the list.


----




Returns the color of the stacked outline at `index`.


----




Returns the size of the stacked outline at `index`.


----




Returns the color of the stacked shadow at `index`.


----




Returns the offset of the stacked shadow at `index`.


----




Returns the outline size of the stacked shadow at `index`.


----



|void| **move_stacked_outline**\ (\ from_index\: [int](class_int.md), to_position\: [int](class_int.md)\ ) `🔗`

Moves the stacked outline at index `from_index` to the given position `to_position` in the array.


----



|void| **move_stacked_shadow**\ (\ from_index\: [int](class_int.md), to_position\: [int](class_int.md)\ ) `🔗`

Moves the stacked shadow at index `from_index` to the given position `to_position` in the array.


----



|void| **remove_stacked_outline**\ (\ index\: [int](class_int.md)\ ) `🔗`

Removes the stacked outline at index `index`.


----



|void| **remove_stacked_shadow**\ (\ index\: [int](class_int.md)\ ) `🔗`

Removes the stacked shadow at index `index`.


----



|void| **set_stacked_outline_color**\ (\ index\: [int](class_int.md), color\: [Color](class_color.md)\ ) `🔗`

Sets the color of the stacked outline identified by the given `index` to `color`.


----



|void| **set_stacked_outline_size**\ (\ index\: [int](class_int.md), size\: [int](class_int.md)\ ) `🔗`

Sets the size of the stacked outline identified by the given `index` to `size`.


----



|void| **set_stacked_shadow_color**\ (\ index\: [int](class_int.md), color\: [Color](class_color.md)\ ) `🔗`

Sets the color of the stacked shadow identified by the given `index` to `color`.


----



|void| **set_stacked_shadow_offset**\ (\ index\: [int](class_int.md), offset\: [Vector2](class_vector2.md)\ ) `🔗`

Sets the offset of the stacked shadow identified by the given `index` to `offset`.


----



|void| **set_stacked_shadow_outline_size**\ (\ index\: [int](class_int.md), size\: [int](class_int.md)\ ) `🔗`

Sets the outline size of the stacked shadow identified by the given `index` to `size`.

Related: [UI hub](../../Topic%20Hubs/UI.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Label](class_label.md) · [Control](class_control.md) · [Font](class_font.md) · [Color](class_color.md) · [int](class_int.md) · [float](class_float.md) · [Vector2](class_vector2.md)
