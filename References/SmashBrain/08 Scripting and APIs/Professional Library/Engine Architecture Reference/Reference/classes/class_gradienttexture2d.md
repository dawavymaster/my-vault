---
title: "Godot 4.7 - GradientTexture2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_gradienttexture2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_gradienttexture2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_gradienttexture2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# GradientTexture2D


**Inherits:** [Texture2D](class_texture2d.md) **<** [Texture](https://docs.godotengine.org/en/4.7/classes/class_texture.html) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A 2D texture that creates a pattern with colors obtained from a [Gradient](class_gradient.md).



## Description


A 2D texture that obtains colors from a [Gradient](class_gradient.md) to fill the texture data. This texture is able to transform a color transition into different patterns such as a linear or a radial gradient. The texture is filled by interpolating colors starting from `fill_from` to `fill_to` offsets by default, but the gradient fill can be repeated to cover the entire texture.

The gradient is sampled individually for each pixel so it does not necessarily represent an exact copy of the gradient (see `width` and `height`). See also [GradientTexture1D](https://docs.godotengine.org/en/4.7/classes/class_gradienttexture1d.html), [CurveTexture](class_curvetexture.md) and [CurveXYZTexture](class_curvexyztexture.md).



## Properties




```text
+----------------------------------------------+--------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`Fill<enum_GradientTexture2D_Fill>`     | :ref:`fill<class_GradientTexture2D_property_fill>`           | ``0``                                                                                  |
+----------------------------------------------+--------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`                | :ref:`fill_from<class_GradientTexture2D_property_fill_from>` | ``Vector2(0, 0)``                                                                      |
+----------------------------------------------+--------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`                | :ref:`fill_to<class_GradientTexture2D_property_fill_to>`     | ``Vector2(1, 0)``                                                                      |
+----------------------------------------------+--------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`Gradient<class_Gradient>`              | :ref:`gradient<class_GradientTexture2D_property_gradient>`   |                                                                                        |
+----------------------------------------------+--------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                        | :ref:`height<class_GradientTexture2D_property_height>`       | ``64``                                                                                 |
+----------------------------------------------+--------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`Repeat<enum_GradientTexture2D_Repeat>` | :ref:`repeat<class_GradientTexture2D_property_repeat>`       | ``0``                                                                                  |
+----------------------------------------------+--------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                      | resource_local_to_scene                                      | ``false`` (overrides :ref:`Resource<class_Resource_property_resource_local_to_scene>`) |
+----------------------------------------------+--------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                      | :ref:`use_hdr<class_GradientTexture2D_property_use_hdr>`     | ``false``                                                                              |
+----------------------------------------------+--------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                        | :ref:`width<class_GradientTexture2D_property_width>`         | ``64``                                                                                 |
+----------------------------------------------+--------------------------------------------------------------+----------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **Fill**: `🔗`




The colors are linearly interpolated in a straight line.




The colors are linearly interpolated in a circular pattern.




The colors are linearly interpolated in a square pattern.




The colors are linearly interpolated in a cone pattern.


----



enum **Repeat**: `🔗`




The gradient fill is restricted to the range defined by `fill_from` to `fill_to` offsets.




The texture is filled starting from `fill_from` to `fill_to` offsets, repeating the same pattern in both directions.




The texture is filled starting from `fill_from` to `fill_to` offsets, mirroring the pattern in both directions.


----



## Property Descriptions






- |void| **set_fill**\ (\ value\: `Fill`\ )
- `Fill` **get_fill**\ (\ )

The gradient's fill type.


----





- |void| **set_fill_from**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_fill_from**\ (\ )

The initial offset used to fill the texture specified in UV coordinates.


----





- |void| **set_fill_to**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_fill_to**\ (\ )

The final offset used to fill the texture specified in UV coordinates.


----





- |void| **set_gradient**\ (\ value\: [Gradient](class_gradient.md)\ )
- [Gradient](class_gradient.md) **get_gradient**\ (\ )

The [Gradient](class_gradient.md) used to fill the texture.


----





- |void| **set_height**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_height**\ (\ )

The number of vertical color samples that will be obtained from the [Gradient](class_gradient.md), which also represents the texture's height.


----





- |void| **set_repeat**\ (\ value\: `Repeat`\ )
- `Repeat` **get_repeat**\ (\ )

The gradient's repeat type.


----





- |void| **set_use_hdr**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_using_hdr**\ (\ )

If `true`, the generated texture will support high dynamic range ([Image.FORMAT_RGBAF](class_image.md) format). This allows for glow effects to work if [Environment.glow_enabled](class_environment.md) is `true`. If `false`, the generated texture will use low dynamic range; overbright colors will be clamped ([Image.FORMAT_RGBA8](class_image.md) format).


----





- |void| **set_width**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_width**\ (\ )

The number of horizontal color samples that will be obtained from the [Gradient](class_gradient.md), which also represents the texture's width.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Texture2D](class_texture2d.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Gradient](class_gradient.md) · [CurveTexture](class_curvetexture.md) · [CurveXYZTexture](class_curvexyztexture.md) · [Vector2](class_vector2.md) · [int](class_int.md) · [bool](class_bool.md) · [Image](class_image.md) · [Environment](class_environment.md)
