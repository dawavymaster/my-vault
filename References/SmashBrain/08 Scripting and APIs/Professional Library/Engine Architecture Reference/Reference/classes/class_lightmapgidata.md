---
title: "Godot 4.7 - LightmapGIData"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_lightmapgidata.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_lightmapgidata.rst) · [Unmodified local source](../../Source%20Files/classes/class_lightmapgidata.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# LightmapGIData


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Contains baked lightmap and dynamic object probe data for [LightmapGI](class_lightmapgi.md).



## Description


**LightmapGIData** contains baked lightmap and dynamic object probe data for [LightmapGI](class_lightmapgi.md). It is replaced every time lightmaps are baked in [LightmapGI](class_lightmapgi.md).



## Properties




```text
+--------------------------------------------------------------------------+-------------------------------------------------------------------------------+--------+
| :ref:`TextureLayered<class_TextureLayered>`                              | :ref:`light_texture<class_LightmapGIData_property_light_texture>`             |        |
+--------------------------------------------------------------------------+-------------------------------------------------------------------------------+--------+
| :ref:`Array<class_Array>`\[:ref:`TextureLayered<class_TextureLayered>`\] | :ref:`lightmap_textures<class_LightmapGIData_property_lightmap_textures>`     | ``[]`` |
+--------------------------------------------------------------------------+-------------------------------------------------------------------------------+--------+
| :ref:`Array<class_Array>`\[:ref:`TextureLayered<class_TextureLayered>`\] | :ref:`shadowmask_textures<class_LightmapGIData_property_shadowmask_textures>` | ``[]`` |
+--------------------------------------------------------------------------+-------------------------------------------------------------------------------+--------+
```




## Methods




```text
+---------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                          | :ref:`add_user<class_LightmapGIData_method_add_user>`\ (\ path\: :ref:`NodePath<class_NodePath>`, uv_scale\: :ref:`Rect2<class_Rect2>`, slice_index\: :ref:`int<class_int>`, sub_instance\: :ref:`int<class_int>`\ ) |
+---------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                          | :ref:`clear_users<class_LightmapGIData_method_clear_users>`\ (\ )                                                                                                                                                    |
+---------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`           | :ref:`get_user_count<class_LightmapGIData_method_get_user_count>`\ (\ ) |const|                                                                                                                                      |
+---------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`NodePath<class_NodePath>` | :ref:`get_user_path<class_LightmapGIData_method_get_user_path>`\ (\ user_idx\: :ref:`int<class_int>`\ ) |const|                                                                                                      |
+---------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`         | :ref:`is_using_spherical_harmonics<class_LightmapGIData_method_is_using_spherical_harmonics>`\ (\ ) |const|                                                                                                          |
+---------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                          | :ref:`set_uses_spherical_harmonics<class_LightmapGIData_method_set_uses_spherical_harmonics>`\ (\ uses_spherical_harmonics\: :ref:`bool<class_bool>`\ )                                                              |
+---------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **ShadowmaskMode**: `🔗`




Shadowmasking is disabled. No shadowmask texture will be created when baking lightmaps. Existing shadowmask textures will be removed during baking.




Shadowmasking is enabled. Directional shadows that are outside the [DirectionalLight3D.directional_shadow_max_distance](class_directionallight3d.md) will be rendered using the shadowmask texture. Shadows that are inside the range will be rendered using real-time shadows exclusively. This mode allows for more precise real-time shadows up close, without the potential "smearing" effect that can occur when using lightmaps with a high texel size. The downside is that when the camera moves fast, the transition between the real-time light and shadowmask can be obvious. Also, objects that only have shadows baked in the shadowmask (and no real-time shadows) won't display any shadows up close.




Shadowmasking is enabled. Directional shadows will be rendered with real-time shadows overlaid on top of the shadowmask texture. This mode makes for smoother shadow transitions when the camera moves fast, at the cost of a potential smearing effect for directional shadows that are up close (due to the real-time shadow being mixed with a low-resolution shadowmask). Objects that only have shadows baked in the shadowmask (and no real-time shadows) will keep their shadows up close.


----



## Property Descriptions






- |void| **set_light_texture**\ (\ value\: [TextureLayered](class_texturelayered.md)\ )
- [TextureLayered](class_texturelayered.md) **get_light_texture**\ (\ )

**Deprecated:** The lightmap atlas can now contain multiple textures. See `lightmap_textures`.

The lightmap atlas texture generated by the lightmapper.


----





- |void| **set_lightmap_textures**\ (\ value\: [Array](class_array.md)\[[TextureLayered](class_texturelayered.md)\]\ )
- [Array](class_array.md)\[[TextureLayered](class_texturelayered.md)\] **get_lightmap_textures**\ (\ )

The lightmap atlas textures generated by the lightmapper.


----





- |void| **set_shadowmask_textures**\ (\ value\: [Array](class_array.md)\[[TextureLayered](class_texturelayered.md)\]\ )
- [Array](class_array.md)\[[TextureLayered](class_texturelayered.md)\] **get_shadowmask_textures**\ (\ )

The shadowmask atlas textures generated by the lightmapper.


----



## Method Descriptions




|void| **add_user**\ (\ path\: [NodePath](class_nodepath.md), uv_scale\: [Rect2](class_rect2.md), slice_index\: [int](class_int.md), sub_instance\: [int](class_int.md)\ ) `🔗`

Adds an object that is considered baked within this **LightmapGIData**.


----



|void| **clear_users**\ (\ ) `🔗`

Clear all objects that are considered baked within this **LightmapGIData**.


----




Returns the number of objects that are considered baked within this **LightmapGIData**.


----




Returns the [NodePath](class_nodepath.md) of the baked object at index `user_idx`.


----




If `true`, lightmaps were baked with directional information. See also [LightmapGI.directional](class_lightmapgi.md).


----



|void| **set_uses_spherical_harmonics**\ (\ uses_spherical_harmonics\: [bool](class_bool.md)\ ) `🔗`

If `uses_spherical_harmonics` is `true`, tells the engine to treat the lightmap data as if it was baked with directional information.

**Note:** Changing this value on already baked lightmaps will not cause them to be baked again. This means the material appearance will look incorrect until lightmaps are baked again, in which case the value set here is discarded as the entire **LightmapGIData** resource is replaced by the lightmapper.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [LightmapGI](class_lightmapgi.md) · [TextureLayered](class_texturelayered.md) · [Array](class_array.md) · [NodePath](class_nodepath.md) · [Rect2](class_rect2.md) · [int](class_int.md) · [bool](class_bool.md) · [DirectionalLight3D](class_directionallight3d.md)
