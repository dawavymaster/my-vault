---
title: "Godot 4.7 - TextureProgressBar"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_textureprogressbar.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_textureprogressbar.rst) · [Unmodified local source](../../Source%20Files/classes/class_textureprogressbar.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# TextureProgressBar


**Inherits:** [Range](class_range.md) **<** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

Texture-based progress bar. Useful for loading screens and life or stamina bars.



## Description


TextureProgressBar works like [ProgressBar](class_progressbar.md), but uses up to 3 textures instead of Godot's [Theme](class_theme.md) resource. It can be used to create horizontal, vertical and radial progress bars.



## Properties




```text
+--------------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                  | :ref:`fill_mode<class_TextureProgressBar_property_fill_mode>`                             | ``0``                                                                        |
+--------------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`MouseFilter<enum_Control_MouseFilter>`           | mouse_filter                                                                              | ``1`` (overrides :ref:`Control<class_Control_property_mouse_filter>`)        |
+--------------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                | :ref:`nine_patch_stretch<class_TextureProgressBar_property_nine_patch_stretch>`           | ``false``                                                                    |
+--------------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`                          | :ref:`radial_center_offset<class_TextureProgressBar_property_radial_center_offset>`       | ``Vector2(0, 0)``                                                            |
+--------------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`float<class_float>`                              | :ref:`radial_fill_degrees<class_TextureProgressBar_property_radial_fill_degrees>`         | ``360.0``                                                                    |
+--------------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`float<class_float>`                              | :ref:`radial_initial_angle<class_TextureProgressBar_property_radial_initial_angle>`       | ``0.0``                                                                      |
+--------------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| |bitfield|\[:ref:`SizeFlags<enum_Control_SizeFlags>`\] | size_flags_vertical                                                                       | ``1`` (overrides :ref:`Control<class_Control_property_size_flags_vertical>`) |
+--------------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`float<class_float>`                              | step                                                                                      | ``1.0`` (overrides :ref:`Range<class_Range_property_step>`)                  |
+--------------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                  | :ref:`stretch_margin_bottom<class_TextureProgressBar_property_stretch_margin_bottom>`     | ``0``                                                                        |
+--------------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                  | :ref:`stretch_margin_left<class_TextureProgressBar_property_stretch_margin_left>`         | ``0``                                                                        |
+--------------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                  | :ref:`stretch_margin_right<class_TextureProgressBar_property_stretch_margin_right>`       | ``0``                                                                        |
+--------------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                  | :ref:`stretch_margin_top<class_TextureProgressBar_property_stretch_margin_top>`           | ``0``                                                                        |
+--------------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>`                      | :ref:`texture_over<class_TextureProgressBar_property_texture_over>`                       |                                                                              |
+--------------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>`                      | :ref:`texture_progress<class_TextureProgressBar_property_texture_progress>`               |                                                                              |
+--------------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`                          | :ref:`texture_progress_offset<class_TextureProgressBar_property_texture_progress_offset>` | ``Vector2(0, 0)``                                                            |
+--------------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>`                      | :ref:`texture_under<class_TextureProgressBar_property_texture_under>`                     |                                                                              |
+--------------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`Color<class_Color>`                              | :ref:`tint_over<class_TextureProgressBar_property_tint_over>`                             | ``Color(1, 1, 1, 1)``                                                        |
+--------------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`Color<class_Color>`                              | :ref:`tint_progress<class_TextureProgressBar_property_tint_progress>`                     | ``Color(1, 1, 1, 1)``                                                        |
+--------------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`Color<class_Color>`                              | :ref:`tint_under<class_TextureProgressBar_property_tint_under>`                           | ``Color(1, 1, 1, 1)``                                                        |
+--------------------------------------------------------+-------------------------------------------------------------------------------------------+------------------------------------------------------------------------------+
```




## Methods




```text
+-----------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>` | :ref:`get_stretch_margin<class_TextureProgressBar_method_get_stretch_margin>`\ (\ margin\: :ref:`Side<enum_@GlobalScope_Side>`\ ) |const|                        |
+-----------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                | :ref:`set_stretch_margin<class_TextureProgressBar_method_set_stretch_margin>`\ (\ margin\: :ref:`Side<enum_@GlobalScope_Side>`, value\: :ref:`int<class_int>`\ ) |
+-----------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **FillMode**: `🔗`




The `texture_progress` fills from left to right.




The `texture_progress` fills from right to left.




The `texture_progress` fills from top to bottom.




The `texture_progress` fills from bottom to top.




Turns the node into a radial bar. The `texture_progress` fills clockwise. See `radial_center_offset`, `radial_initial_angle` and `radial_fill_degrees` to control the way the bar fills up.




Turns the node into a radial bar. The `texture_progress` fills counterclockwise. See `radial_center_offset`, `radial_initial_angle` and `radial_fill_degrees` to control the way the bar fills up.




The `texture_progress` fills from the center, expanding both towards the left and the right.




The `texture_progress` fills from the center, expanding both towards the top and the bottom.




Turns the node into a radial bar. The `texture_progress` fills radially from the center, expanding both clockwise and counterclockwise. See `radial_center_offset`, `radial_initial_angle` and `radial_fill_degrees` to control the way the bar fills up.


----



## Property Descriptions






- |void| **set_fill_mode**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_fill_mode**\ (\ )

The fill direction. See `FillMode` for possible values.


----





- |void| **set_nine_patch_stretch**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_nine_patch_stretch**\ (\ )

If `true`, Godot treats the bar's textures like in [NinePatchRect](class_ninepatchrect.md). Use the `stretch_margin_*` properties like `stretch_margin_bottom` to set up the nine patch's 3×3 grid. When using a radial `fill_mode`, this setting will only enable stretching for `texture_progress`, while `texture_under` and `texture_over` will be treated like in [NinePatchRect](class_ninepatchrect.md).


----





- |void| **set_radial_center_offset**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_radial_center_offset**\ (\ )

Offsets `texture_progress` if `fill_mode` is `FILL_CLOCKWISE`, `FILL_COUNTER_CLOCKWISE`, or `FILL_CLOCKWISE_AND_COUNTER_CLOCKWISE`.

**Note:** The effective radial center always stays within the `texture_progress` bounds. If you need to move it outside the texture's bounds, modify the `texture_progress` to contain additional empty space where needed.


----





- |void| **set_fill_degrees**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_fill_degrees**\ (\ )

Upper limit for the fill of `texture_progress` if `fill_mode` is `FILL_CLOCKWISE`, `FILL_COUNTER_CLOCKWISE`, or `FILL_CLOCKWISE_AND_COUNTER_CLOCKWISE`. When the node's `value` is equal to its `max_value`, the texture fills up to this angle.

See [Range.value](class_range.md), [Range.max_value](class_range.md).


----





- |void| **set_radial_initial_angle**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_radial_initial_angle**\ (\ )

Starting angle for the fill of `texture_progress` if `fill_mode` is `FILL_CLOCKWISE`, `FILL_COUNTER_CLOCKWISE`, or `FILL_CLOCKWISE_AND_COUNTER_CLOCKWISE`. When the node's `value` is equal to its `min_value`, the texture doesn't show up at all. When the `value` increases, the texture fills and tends towards `radial_fill_degrees`.

**Note:** `radial_initial_angle` is wrapped between `0` and `360` degrees (inclusive).


----





- |void| **set_stretch_margin**\ (\ margin\: [Side](class_@globalscope.md), value\: [int](class_int.md)\ )
- [int](class_int.md) **get_stretch_margin**\ (\ margin\: [Side](class_@globalscope.md)\ ) |const|

The height of the 9-patch's bottom row. A margin of 16 means the 9-slice's bottom corners and side will have a height of 16 pixels. You can set all 4 margin values individually to create panels with non-uniform borders. Only effective if `nine_patch_stretch` is `true`.


----





- |void| **set_stretch_margin**\ (\ margin\: [Side](class_@globalscope.md), value\: [int](class_int.md)\ )
- [int](class_int.md) **get_stretch_margin**\ (\ margin\: [Side](class_@globalscope.md)\ ) |const|

The width of the 9-patch's left column. Only effective if `nine_patch_stretch` is `true`.


----





- |void| **set_stretch_margin**\ (\ margin\: [Side](class_@globalscope.md), value\: [int](class_int.md)\ )
- [int](class_int.md) **get_stretch_margin**\ (\ margin\: [Side](class_@globalscope.md)\ ) |const|

The width of the 9-patch's right column. Only effective if `nine_patch_stretch` is `true`.


----





- |void| **set_stretch_margin**\ (\ margin\: [Side](class_@globalscope.md), value\: [int](class_int.md)\ )
- [int](class_int.md) **get_stretch_margin**\ (\ margin\: [Side](class_@globalscope.md)\ ) |const|

The height of the 9-patch's top row. Only effective if `nine_patch_stretch` is `true`.


----





- |void| **set_over_texture**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_over_texture**\ (\ )



----





- |void| **set_progress_texture**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_progress_texture**\ (\ )


The `value` property comes from [Range](class_range.md). See [Range.value](class_range.md), [Range.min_value](class_range.md), [Range.max_value](class_range.md).


----





- |void| **set_texture_progress_offset**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_texture_progress_offset**\ (\ )

The offset of `texture_progress`. Useful for `texture_over` and `texture_under` with fancy borders, to avoid transparent margins in your progress texture.


----





- |void| **set_under_texture**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_under_texture**\ (\ )



----





- |void| **set_tint_over**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_tint_over**\ (\ )

Multiplies the color of the bar's `texture_over` texture. The effect is similar to [CanvasItem.modulate](class_canvasitem.md), except it only affects this specific texture instead of the entire node.


----





- |void| **set_tint_progress**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_tint_progress**\ (\ )

Multiplies the color of the bar's `texture_progress` texture.


----





- |void| **set_tint_under**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_tint_under**\ (\ )

Multiplies the color of the bar's `texture_under` texture.


----



## Method Descriptions





Returns the stretch margin with the specified index. See `stretch_margin_bottom` and related properties.


----



|void| **set_stretch_margin**\ (\ margin\: [Side](class_@globalscope.md), value\: [int](class_int.md)\ ) `🔗`

Sets the stretch margin with the specified index. See `stretch_margin_bottom` and related properties.

Related: [UI hub](../../Topic%20Hubs/UI.md) · [Library index](../../INDEX.md) · [Range](class_range.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [ProgressBar](class_progressbar.md) · [Theme](class_theme.md) · [int](class_int.md) · [bool](class_bool.md) · [Vector2](class_vector2.md) · [float](class_float.md) · [Texture2D](class_texture2d.md) · [Color](class_color.md) · [@GlobalScope](class_@globalscope.md) · [NinePatchRect](class_ninepatchrect.md)
