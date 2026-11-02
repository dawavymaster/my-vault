---
title: "Godot 4.7 - Gradient"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_gradient.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_gradient.rst) · [Unmodified local source](../../Source%20Files/classes/class_gradient.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Gradient


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A color transition.



## Description


This resource describes a color transition by defining a set of colored points and how to interpolate between them.

See also [Curve](class_curve.md) which supports more complex easing methods, but does not support colors.



## Properties




```text
+-----------------------------------------------------------+-------------------------------------------------------------------------------------+----------------------------------------------+
| :ref:`PackedColorArray<class_PackedColorArray>`           | :ref:`colors<class_Gradient_property_colors>`                                       | ``PackedColorArray(0, 0, 0, 1, 1, 1, 1, 1)`` |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------+----------------------------------------------+
| :ref:`ColorSpace<enum_Gradient_ColorSpace>`               | :ref:`interpolation_color_space<class_Gradient_property_interpolation_color_space>` | ``0``                                        |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------+----------------------------------------------+
| :ref:`InterpolationMode<enum_Gradient_InterpolationMode>` | :ref:`interpolation_mode<class_Gradient_property_interpolation_mode>`               | ``0``                                        |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------+----------------------------------------------+
| :ref:`PackedFloat32Array<class_PackedFloat32Array>`       | :ref:`offsets<class_Gradient_property_offsets>`                                     | ``PackedFloat32Array(0, 1)``                 |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------+----------------------------------------------+
```




## Methods




```text
+---------------------------+--------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`add_point<class_Gradient_method_add_point>`\ (\ offset\: :ref:`float<class_float>`, color\: :ref:`Color<class_Color>`\ ) |
+---------------------------+--------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Color<class_Color>` | :ref:`get_color<class_Gradient_method_get_color>`\ (\ point\: :ref:`int<class_int>`\ )                                         |
+---------------------------+--------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`get_offset<class_Gradient_method_get_offset>`\ (\ point\: :ref:`int<class_int>`\ )                                       |
+---------------------------+--------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`     | :ref:`get_point_count<class_Gradient_method_get_point_count>`\ (\ ) |const|                                                    |
+---------------------------+--------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`remove_point<class_Gradient_method_remove_point>`\ (\ point\: :ref:`int<class_int>`\ )                                   |
+---------------------------+--------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`reverse<class_Gradient_method_reverse>`\ (\ )                                                                            |
+---------------------------+--------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Color<class_Color>` | :ref:`sample<class_Gradient_method_sample>`\ (\ offset\: :ref:`float<class_float>`\ )                                          |
+---------------------------+--------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_color<class_Gradient_method_set_color>`\ (\ point\: :ref:`int<class_int>`, color\: :ref:`Color<class_Color>`\ )      |
+---------------------------+--------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_offset<class_Gradient_method_set_offset>`\ (\ point\: :ref:`int<class_int>`, offset\: :ref:`float<class_float>`\ )   |
+---------------------------+--------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **InterpolationMode**: `🔗`




Linear interpolation.




Constant interpolation, color changes abruptly at each point and stays uniform between. This might cause visible aliasing when used for a gradient texture in some cases.




Cubic interpolation.


----



enum **ColorSpace**: `🔗`




sRGB color space.




Linear sRGB color space.




[Oklab](https://bottosson.github.io/posts/oklab/) color space. This color space provides a smooth and uniform-looking transition between colors.


----



## Property Descriptions






- |void| **set_colors**\ (\ value\: [PackedColorArray](class_packedcolorarray.md)\ )
- [PackedColorArray](class_packedcolorarray.md) **get_colors**\ (\ )

Gradient's colors as a [PackedColorArray](class_packedcolorarray.md).

**Note:** Setting this property updates all colors at once. To update any color individually use `set_color()`.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedColorArray](class_packedcolorarray.md) for more details.


----





- |void| **set_interpolation_color_space**\ (\ value\: `ColorSpace`\ )
- `ColorSpace` **get_interpolation_color_space**\ (\ )

The color space used to interpolate between points of the gradient. It does not affect the returned colors, which will always use nonlinear sRGB encoding.

**Note:** This setting has no effect when `interpolation_mode` is set to `GRADIENT_INTERPOLATE_CONSTANT`.


----





- |void| **set_interpolation_mode**\ (\ value\: `InterpolationMode`\ )
- `InterpolationMode` **get_interpolation_mode**\ (\ )

The algorithm used to interpolate between points of the gradient.


----





- |void| **set_offsets**\ (\ value\: [PackedFloat32Array](class_packedfloat32array.md)\ )
- [PackedFloat32Array](class_packedfloat32array.md) **get_offsets**\ (\ )

Gradient's offsets as a [PackedFloat32Array](class_packedfloat32array.md).

**Note:** Setting this property updates all offsets at once. To update any offset individually use `set_offset()`.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedFloat32Array](class_packedfloat32array.md) for more details.


----



## Method Descriptions




|void| **add_point**\ (\ offset\: [float](class_float.md), color\: [Color](class_color.md)\ ) `🔗`

Adds the specified color to the gradient, with the specified offset.


----




Returns the color of the gradient color at index `point`.


----




Returns the offset of the gradient color at index `point`.


----




Returns the number of colors in the gradient.


----



|void| **remove_point**\ (\ point\: [int](class_int.md)\ ) `🔗`

Removes the color at index `point`.


----



|void| **reverse**\ (\ ) `🔗`

Reverses/mirrors the gradient.

**Note:** This method mirrors all points around the middle of the gradient, which may produce unexpected results when `interpolation_mode` is set to `GRADIENT_INTERPOLATE_CONSTANT`.


----




Returns the interpolated color specified by `offset`. `offset` should be between `0.0` and `1.0` (inclusive). Using a value lower than `0.0` will return the same color as `0.0`, and using a value higher than `1.0` will return the same color as `1.0`. If your input value is not within this range, consider using [@GlobalScope.remap()](class_@globalscope.md) on the input value with output values set to `0.0` and `1.0`.


----



|void| **set_color**\ (\ point\: [int](class_int.md), color\: [Color](class_color.md)\ ) `🔗`

Sets the color of the gradient color at index `point`.


----



|void| **set_offset**\ (\ point\: [int](class_int.md), offset\: [float](class_float.md)\ ) `🔗`

Sets the offset for the gradient color at index `point`.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Curve](class_curve.md) · [PackedColorArray](class_packedcolorarray.md) · [PackedFloat32Array](class_packedfloat32array.md) · [float](class_float.md) · [Color](class_color.md) · [int](class_int.md) · [@GlobalScope](class_@globalscope.md)
