---
title: "Godot 4.7 - StyleBoxTexture"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_styleboxtexture.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_styleboxtexture.rst) · [Unmodified local source](../../Source%20Files/classes/class_styleboxtexture.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# StyleBoxTexture


**Inherits:** [StyleBox](class_stylebox.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A texture-based nine-patch [StyleBox](class_stylebox.md).



## Description


A texture-based nine-patch [StyleBox](class_stylebox.md), in a way similar to [NinePatchRect](class_ninepatchrect.md). This stylebox performs a 3×3 scaling of a texture, where only the center cell is fully stretched. This makes it possible to design bordered styles regardless of the stylebox's size.



## Properties




```text
+--------------------------------------------------------------+----------------------------------------------------------------------------------------+-----------------------+
| :ref:`AxisStretchMode<enum_StyleBoxTexture_AxisStretchMode>` | :ref:`axis_stretch_horizontal<class_StyleBoxTexture_property_axis_stretch_horizontal>` | ``0``                 |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------+-----------------------+
| :ref:`AxisStretchMode<enum_StyleBoxTexture_AxisStretchMode>` | :ref:`axis_stretch_vertical<class_StyleBoxTexture_property_axis_stretch_vertical>`     | ``0``                 |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                                      | :ref:`draw_center<class_StyleBoxTexture_property_draw_center>`                         | ``true``              |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                                    | :ref:`expand_margin_bottom<class_StyleBoxTexture_property_expand_margin_bottom>`       | ``0.0``               |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                                    | :ref:`expand_margin_left<class_StyleBoxTexture_property_expand_margin_left>`           | ``0.0``               |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                                    | :ref:`expand_margin_right<class_StyleBoxTexture_property_expand_margin_right>`         | ``0.0``               |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                                    | :ref:`expand_margin_top<class_StyleBoxTexture_property_expand_margin_top>`             | ``0.0``               |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------+-----------------------+
| :ref:`Color<class_Color>`                                    | :ref:`modulate_color<class_StyleBoxTexture_property_modulate_color>`                   | ``Color(1, 1, 1, 1)`` |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------+-----------------------+
| :ref:`Rect2<class_Rect2>`                                    | :ref:`region_rect<class_StyleBoxTexture_property_region_rect>`                         | ``Rect2(0, 0, 0, 0)`` |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------+-----------------------+
| :ref:`Texture2D<class_Texture2D>`                            | :ref:`texture<class_StyleBoxTexture_property_texture>`                                 |                       |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                                    | :ref:`texture_margin_bottom<class_StyleBoxTexture_property_texture_margin_bottom>`     | ``0.0``               |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                                    | :ref:`texture_margin_left<class_StyleBoxTexture_property_texture_margin_left>`         | ``0.0``               |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                                    | :ref:`texture_margin_right<class_StyleBoxTexture_property_texture_margin_right>`       | ``0.0``               |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                                    | :ref:`texture_margin_top<class_StyleBoxTexture_property_texture_margin_top>`           | ``0.0``               |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------+-----------------------+
```




## Methods




```text
+---------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`get_expand_margin<class_StyleBoxTexture_method_get_expand_margin>`\ (\ margin\: :ref:`Side<enum_@GlobalScope_Side>`\ ) |const|                             |
+---------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`get_texture_margin<class_StyleBoxTexture_method_get_texture_margin>`\ (\ margin\: :ref:`Side<enum_@GlobalScope_Side>`\ ) |const|                           |
+---------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_expand_margin<class_StyleBoxTexture_method_set_expand_margin>`\ (\ margin\: :ref:`Side<enum_@GlobalScope_Side>`, size\: :ref:`float<class_float>`\ )   |
+---------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_expand_margin_all<class_StyleBoxTexture_method_set_expand_margin_all>`\ (\ size\: :ref:`float<class_float>`\ )                                         |
+---------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_texture_margin<class_StyleBoxTexture_method_set_texture_margin>`\ (\ margin\: :ref:`Side<enum_@GlobalScope_Side>`, size\: :ref:`float<class_float>`\ ) |
+---------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_texture_margin_all<class_StyleBoxTexture_method_set_texture_margin_all>`\ (\ size\: :ref:`float<class_float>`\ )                                       |
+---------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **AxisStretchMode**: `🔗`




Stretch the stylebox's texture. This results in visible distortion unless the texture size matches the stylebox's size perfectly.




Repeats the stylebox's texture to match the stylebox's size according to the nine-patch system.




Repeats the stylebox's texture to match the stylebox's size according to the nine-patch system. Unlike `AXIS_STRETCH_MODE_TILE`, the texture may be slightly stretched to make the nine-patch texture tile seamlessly.


----



## Property Descriptions






- |void| **set_h_axis_stretch_mode**\ (\ value\: `AxisStretchMode`\ )
- `AxisStretchMode` **get_h_axis_stretch_mode**\ (\ )

Controls how the stylebox's texture will be stretched or tiled horizontally.


----





- |void| **set_v_axis_stretch_mode**\ (\ value\: `AxisStretchMode`\ )
- `AxisStretchMode` **get_v_axis_stretch_mode**\ (\ )

Controls how the stylebox's texture will be stretched or tiled vertically.


----





- |void| **set_draw_center**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_draw_center_enabled**\ (\ )

If `true`, the nine-patch texture's center tile will be drawn.


----





- |void| **set_expand_margin**\ (\ margin\: [Side](class_@globalscope.md), size\: [float](class_float.md)\ )
- [float](class_float.md) **get_expand_margin**\ (\ margin\: [Side](class_@globalscope.md)\ ) |const|

Expands the bottom margin of this style box when drawing, causing it to be drawn larger than requested.


----





- |void| **set_expand_margin**\ (\ margin\: [Side](class_@globalscope.md), size\: [float](class_float.md)\ )
- [float](class_float.md) **get_expand_margin**\ (\ margin\: [Side](class_@globalscope.md)\ ) |const|

Expands the left margin of this style box when drawing, causing it to be drawn larger than requested.


----





- |void| **set_expand_margin**\ (\ margin\: [Side](class_@globalscope.md), size\: [float](class_float.md)\ )
- [float](class_float.md) **get_expand_margin**\ (\ margin\: [Side](class_@globalscope.md)\ ) |const|

Expands the right margin of this style box when drawing, causing it to be drawn larger than requested.


----





- |void| **set_expand_margin**\ (\ margin\: [Side](class_@globalscope.md), size\: [float](class_float.md)\ )
- [float](class_float.md) **get_expand_margin**\ (\ margin\: [Side](class_@globalscope.md)\ ) |const|

Expands the top margin of this style box when drawing, causing it to be drawn larger than requested.


----





- |void| **set_modulate**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_modulate**\ (\ )

Modulates the color of the texture when this style box is drawn.


----





- |void| **set_region_rect**\ (\ value\: [Rect2](class_rect2.md)\ )
- [Rect2](class_rect2.md) **get_region_rect**\ (\ )

The region to use from the `texture`.

This is equivalent to first wrapping the `texture` in an [AtlasTexture](class_atlastexture.md) with the same region.

If empty (`Rect2(0, 0, 0, 0)`), the whole `texture` is used.


----





- |void| **set_texture**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_texture**\ (\ )

The texture to use when drawing this style box.


----





- |void| **set_texture_margin**\ (\ margin\: [Side](class_@globalscope.md), size\: [float](class_float.md)\ )
- [float](class_float.md) **get_texture_margin**\ (\ margin\: [Side](class_@globalscope.md)\ ) |const|

Increases the bottom margin of the 3×3 texture box.

A higher value means more of the source texture is considered to be part of the bottom border of the 3×3 box.

This is also the value used as fallback for [StyleBox.content_margin_bottom](class_stylebox.md) if it is negative.


----





- |void| **set_texture_margin**\ (\ margin\: [Side](class_@globalscope.md), size\: [float](class_float.md)\ )
- [float](class_float.md) **get_texture_margin**\ (\ margin\: [Side](class_@globalscope.md)\ ) |const|

Increases the left margin of the 3×3 texture box.

A higher value means more of the source texture is considered to be part of the left border of the 3×3 box.

This is also the value used as fallback for [StyleBox.content_margin_left](class_stylebox.md) if it is negative.


----





- |void| **set_texture_margin**\ (\ margin\: [Side](class_@globalscope.md), size\: [float](class_float.md)\ )
- [float](class_float.md) **get_texture_margin**\ (\ margin\: [Side](class_@globalscope.md)\ ) |const|

Increases the right margin of the 3×3 texture box.

A higher value means more of the source texture is considered to be part of the right border of the 3×3 box.

This is also the value used as fallback for [StyleBox.content_margin_right](class_stylebox.md) if it is negative.


----





- |void| **set_texture_margin**\ (\ margin\: [Side](class_@globalscope.md), size\: [float](class_float.md)\ )
- [float](class_float.md) **get_texture_margin**\ (\ margin\: [Side](class_@globalscope.md)\ ) |const|

Increases the top margin of the 3×3 texture box.

A higher value means more of the source texture is considered to be part of the top border of the 3×3 box.

This is also the value used as fallback for [StyleBox.content_margin_top](class_stylebox.md) if it is negative.


----



## Method Descriptions





Returns the expand margin size of the specified [Side](class_@globalscope.md).


----




Returns the margin size of the specified [Side](class_@globalscope.md).


----



|void| **set_expand_margin**\ (\ margin\: [Side](class_@globalscope.md), size\: [float](class_float.md)\ ) `🔗`

Sets the expand margin to `size` pixels for the specified [Side](class_@globalscope.md).


----



|void| **set_expand_margin_all**\ (\ size\: [float](class_float.md)\ ) `🔗`

Sets the expand margin to `size` pixels for all sides.


----



|void| **set_texture_margin**\ (\ margin\: [Side](class_@globalscope.md), size\: [float](class_float.md)\ ) `🔗`

Sets the margin to `size` pixels for the specified [Side](class_@globalscope.md).


----



|void| **set_texture_margin_all**\ (\ size\: [float](class_float.md)\ ) `🔗`

Sets the margin to `size` pixels for all sides.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [StyleBox](class_stylebox.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [NinePatchRect](class_ninepatchrect.md) · [bool](class_bool.md) · [float](class_float.md) · [Color](class_color.md) · [Rect2](class_rect2.md) · [Texture2D](class_texture2d.md) · [@GlobalScope](class_@globalscope.md) · [AtlasTexture](class_atlastexture.md)
