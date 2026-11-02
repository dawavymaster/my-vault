---
title: "Godot 4.7 - CanvasTexture"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_canvastexture.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_canvastexture.rst) · [Unmodified local source](../../Source%20Files/classes/class_canvastexture.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# CanvasTexture


**Inherits:** [Texture2D](class_texture2d.md) **<** [Texture](https://docs.godotengine.org/en/4.7/classes/class_texture.html) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Texture with optional normal and specular maps for use in 2D rendering.



## Description


**CanvasTexture** is an alternative to [ImageTexture](class_imagetexture.md) for 2D rendering. It allows using normal maps and specular maps in any node that inherits from [CanvasItem](class_canvasitem.md). **CanvasTexture** also allows overriding the texture's filter and repeat mode independently of the node's properties (or the project settings).

**Note:** **CanvasTexture** cannot be used in 3D. It will not display correctly when applied to any [VisualInstance3D](class_visualinstance3d.md), such as [Sprite3D](class_sprite3d.md) or [Decal](class_decal.md). For physically-based materials in 3D, use [BaseMaterial3D](class_basematerial3d.md) instead.



## Tutorials


- [2D Lights and Shadows](../tutorials/2d/2d_lights_and_shadows.md)



## Properties




```text
+-----------------------------------------------------+----------------------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>`                   | :ref:`diffuse_texture<class_CanvasTexture_property_diffuse_texture>`       |                                                                                        |
+-----------------------------------------------------+----------------------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>`                   | :ref:`normal_texture<class_CanvasTexture_property_normal_texture>`         |                                                                                        |
+-----------------------------------------------------+----------------------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                             | resource_local_to_scene                                                    | ``false`` (overrides :ref:`Resource<class_Resource_property_resource_local_to_scene>`) |
+-----------------------------------------------------+----------------------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`Color<class_Color>`                           | :ref:`specular_color<class_CanvasTexture_property_specular_color>`         | ``Color(1, 1, 1, 1)``                                                                  |
+-----------------------------------------------------+----------------------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                           | :ref:`specular_shininess<class_CanvasTexture_property_specular_shininess>` | ``1.0``                                                                                |
+-----------------------------------------------------+----------------------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>`                   | :ref:`specular_texture<class_CanvasTexture_property_specular_texture>`     |                                                                                        |
+-----------------------------------------------------+----------------------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`TextureFilter<enum_CanvasItem_TextureFilter>` | :ref:`texture_filter<class_CanvasTexture_property_texture_filter>`         | ``0``                                                                                  |
+-----------------------------------------------------+----------------------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`TextureRepeat<enum_CanvasItem_TextureRepeat>` | :ref:`texture_repeat<class_CanvasTexture_property_texture_repeat>`         | ``0``                                                                                  |
+-----------------------------------------------------+----------------------------------------------------------------------------+----------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_diffuse_texture**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_diffuse_texture**\ (\ )

The diffuse (color) texture to use. This is the main texture you want to set in most cases.


----





- |void| **set_normal_texture**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_normal_texture**\ (\ )

The normal map texture to use. Only has a visible effect if [Light2D](class_light2d.md)\ s are affecting this **CanvasTexture**.

**Note:** Godot expects the normal map to use X+, Y+, and Z+ coordinates. See [this page](http://wiki.polycount.com/wiki/Normal_Map_Technical_Details#Common_Swizzle_Coordinates) for a comparison of normal map coordinates expected by popular engines.


----





- |void| **set_specular_color**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_specular_color**\ (\ )

The multiplier for specular reflection colors. The [Light2D](class_light2d.md)'s color is also taken into account when determining the reflection color. Only has a visible effect if [Light2D](class_light2d.md)\ s are affecting this **CanvasTexture**.


----





- |void| **set_specular_shininess**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_specular_shininess**\ (\ )

The specular exponent for [Light2D](class_light2d.md) specular reflections. Higher values result in a more glossy/"wet" look, with reflections becoming more localized and less visible overall. The default value of `1.0` disables specular reflections entirely. Only has a visible effect if [Light2D](class_light2d.md)\ s are affecting this **CanvasTexture**.


----





- |void| **set_specular_texture**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_specular_texture**\ (\ )

The specular map to use for [Light2D](class_light2d.md) specular reflections. This should be a grayscale or colored texture, with brighter areas resulting in a higher `specular_shininess` value. Using a colored `specular_texture` allows controlling specular shininess on a per-channel basis. Only has a visible effect if [Light2D](class_light2d.md)\ s are affecting this **CanvasTexture**.


----





- |void| **set_texture_filter**\ (\ value\: [TextureFilter](class_canvasitem.md)\ )
- [TextureFilter](class_canvasitem.md) **get_texture_filter**\ (\ )

The texture filtering mode to use when drawing this **CanvasTexture**.


----





- |void| **set_texture_repeat**\ (\ value\: [TextureRepeat](class_canvasitem.md)\ )
- [TextureRepeat](class_canvasitem.md) **get_texture_repeat**\ (\ )

The texture repeat mode to use when drawing this **CanvasTexture**.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Texture2D](class_texture2d.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [ImageTexture](class_imagetexture.md) · [CanvasItem](class_canvasitem.md) · [VisualInstance3D](class_visualinstance3d.md) · [Sprite3D](class_sprite3d.md) · [Decal](class_decal.md) · [BaseMaterial3D](class_basematerial3d.md) · [bool](class_bool.md) · [Color](class_color.md) · [float](class_float.md) · [Light2D](class_light2d.md) · [2D lights and shadows](../tutorials/2d/2d_lights_and_shadows.md)
