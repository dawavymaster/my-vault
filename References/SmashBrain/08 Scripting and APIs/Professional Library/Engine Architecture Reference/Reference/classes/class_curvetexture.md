---
title: "Godot 4.7 - CurveTexture"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_curvetexture.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_curvetexture.rst) · [Unmodified local source](../../Source%20Files/classes/class_curvetexture.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# CurveTexture


**Inherits:** [Texture2D](class_texture2d.md) **<** [Texture](https://docs.godotengine.org/en/4.7/classes/class_texture.html) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A 1D texture where pixel brightness corresponds to points on a curve.



## Description


A 1D texture where pixel brightness corresponds to points on a unit [Curve](class_curve.md) resource, either in grayscale or in red. This visual representation simplifies the task of saving curves as image files.

If you need to store up to 3 curves within a single texture, use [CurveXYZTexture](class_curvexyztexture.md) instead. See also [GradientTexture1D](https://docs.godotengine.org/en/4.7/classes/class_gradienttexture1d.html) and [GradientTexture2D](class_gradienttexture2d.md).



## Properties




```text
+---------------------------------------------------+---------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`Curve<class_Curve>`                         | :ref:`curve<class_CurveTexture_property_curve>`               |                                                                                        |
+---------------------------------------------------+---------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                           | resource_local_to_scene                                       | ``false`` (overrides :ref:`Resource<class_Resource_property_resource_local_to_scene>`) |
+---------------------------------------------------+---------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`TextureMode<enum_CurveTexture_TextureMode>` | :ref:`texture_mode<class_CurveTexture_property_texture_mode>` | ``0``                                                                                  |
+---------------------------------------------------+---------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                             | :ref:`width<class_CurveTexture_property_width>`               | ``256``                                                                                |
+---------------------------------------------------+---------------------------------------------------------------+----------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **TextureMode**: `🔗`




Store the curve equally across the red, green and blue channels. This uses more video memory, but is more compatible with shaders that only read the green and blue values.




Store the curve only in the red channel. This saves video memory, but some custom shaders may not be able to work with this.


----



## Property Descriptions






- |void| **set_curve**\ (\ value\: [Curve](class_curve.md)\ )
- [Curve](class_curve.md) **get_curve**\ (\ )

The [Curve](class_curve.md) that is rendered onto the texture. Should be a unit [Curve](class_curve.md).


----





- |void| **set_texture_mode**\ (\ value\: `TextureMode`\ )
- `TextureMode` **get_texture_mode**\ (\ )

The format the texture should be generated with. When passing a CurveTexture as an input to a [Shader](class_shader.md), this may need to be adjusted.


----





- |void| **set_width**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_width**\ (\ )

The width of the texture (in pixels). Higher values make it possible to represent high-frequency data better (such as sudden direction changes), at the cost of increased generation time and memory usage.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Texture2D](class_texture2d.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Curve](class_curve.md) · [CurveXYZTexture](class_curvexyztexture.md) · [GradientTexture2D](class_gradienttexture2d.md) · [bool](class_bool.md) · [int](class_int.md) · [Shader](class_shader.md)
