---
title: "Godot 4.7 - CurveXYZTexture"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_curvexyztexture.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_curvexyztexture.rst) · [Unmodified local source](../../Source%20Files/classes/class_curvexyztexture.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# CurveXYZTexture


**Inherits:** [Texture2D](class_texture2d.md) **<** [Texture](https://docs.godotengine.org/en/4.7/classes/class_texture.html) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A 1D texture where the red, green, and blue color channels correspond to points on 3 curves.



## Description


A 1D texture where the red, green, and blue color channels correspond to points on 3 unit [Curve](class_curve.md) resources. Compared to using separate [CurveTexture](class_curvetexture.md)\ s, this further simplifies the task of saving curves as image files.

If you only need to store one curve within a single texture, use [CurveTexture](class_curvetexture.md) instead. See also [GradientTexture1D](https://docs.godotengine.org/en/4.7/classes/class_gradienttexture1d.html) and [GradientTexture2D](class_gradienttexture2d.md).



## Properties




```text
+---------------------------+--------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`Curve<class_Curve>` | :ref:`curve_x<class_CurveXYZTexture_property_curve_x>` |                                                                                        |
+---------------------------+--------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`Curve<class_Curve>` | :ref:`curve_y<class_CurveXYZTexture_property_curve_y>` |                                                                                        |
+---------------------------+--------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`Curve<class_Curve>` | :ref:`curve_z<class_CurveXYZTexture_property_curve_z>` |                                                                                        |
+---------------------------+--------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`   | resource_local_to_scene                                | ``false`` (overrides :ref:`Resource<class_Resource_property_resource_local_to_scene>`) |
+---------------------------+--------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`int<class_int>`     | :ref:`width<class_CurveXYZTexture_property_width>`     | ``256``                                                                                |
+---------------------------+--------------------------------------------------------+----------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_curve_x**\ (\ value\: [Curve](class_curve.md)\ )
- [Curve](class_curve.md) **get_curve_x**\ (\ )

The [Curve](class_curve.md) that is rendered onto the texture's red channel. Should be a unit [Curve](class_curve.md).


----





- |void| **set_curve_y**\ (\ value\: [Curve](class_curve.md)\ )
- [Curve](class_curve.md) **get_curve_y**\ (\ )

The [Curve](class_curve.md) that is rendered onto the texture's green channel. Should be a unit [Curve](class_curve.md).


----





- |void| **set_curve_z**\ (\ value\: [Curve](class_curve.md)\ )
- [Curve](class_curve.md) **get_curve_z**\ (\ )

The [Curve](class_curve.md) that is rendered onto the texture's blue channel. Should be a unit [Curve](class_curve.md).


----





- |void| **set_width**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_width**\ (\ )

The width of the texture (in pixels). Higher values make it possible to represent high-frequency data better (such as sudden direction changes), at the cost of increased generation time and memory usage.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Texture2D](class_texture2d.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Curve](class_curve.md) · [CurveTexture](class_curvetexture.md) · [GradientTexture2D](class_gradienttexture2d.md) · [bool](class_bool.md) · [int](class_int.md)
