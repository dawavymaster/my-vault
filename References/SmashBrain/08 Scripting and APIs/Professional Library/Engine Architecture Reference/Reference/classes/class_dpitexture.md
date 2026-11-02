---
title: "Godot 4.7 - DPITexture"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_dpitexture.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_dpitexture.rst) · [Unmodified local source](../../Source%20Files/classes/class_dpitexture.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# DPITexture


**Experimental:** This class may be changed or removed in future versions.

**Inherits:** [Texture2D](class_texture2d.md) **<** [Texture](https://docs.godotengine.org/en/4.7/classes/class_texture.html) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

An automatically scalable [Texture2D](class_texture2d.md) based on an SVG image.



## Description


An automatically scalable [Texture2D](class_texture2d.md) based on an SVG image. **DPITexture**\ s are used to automatically re-rasterize icons and other texture based UI theme elements to match viewport scale and font oversampling. See also [ProjectSettings.display/window/stretch/mode](class_projectsettings.md) ("canvas_items" mode) and [Viewport.oversampling_override](class_viewport.md).



## Properties




```text
+-------------------------------------+---------------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`float<class_float>`           | :ref:`base_scale<class_DPITexture_property_base_scale>`             | ``1.0``                                                                                |
+-------------------------------------+---------------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`Dictionary<class_Dictionary>` | :ref:`color_map<class_DPITexture_property_color_map>`               | ``{}``                                                                                 |
+-------------------------------------+---------------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`fix_alpha_border<class_DPITexture_property_fix_alpha_border>` | ``false``                                                                              |
+-------------------------------------+---------------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`premult_alpha<class_DPITexture_property_premult_alpha>`       | ``false``                                                                              |
+-------------------------------------+---------------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | resource_local_to_scene                                             | ``false`` (overrides :ref:`Resource<class_Resource_property_resource_local_to_scene>`) |
+-------------------------------------+---------------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`float<class_float>`           | :ref:`saturation<class_DPITexture_property_saturation>`             | ``1.0``                                                                                |
+-------------------------------------+---------------------------------------------------------------------+----------------------------------------------------------------------------------------+
```




## Methods




```text
+-------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`DPITexture<class_DPITexture>` | :ref:`create_from_string<class_DPITexture_method_create_from_string>`\ (\ source\: :ref:`String<class_String>`, scale\: :ref:`float<class_float>` = 1.0, saturation\: :ref:`float<class_float>` = 1.0, color_map\: :ref:`Dictionary<class_Dictionary>` = {}\ ) |static| |
+-------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`RID<class_RID>`               | :ref:`get_scaled_rid<class_DPITexture_method_get_scaled_rid>`\ (\ ) |const|                                                                                                                                                                                             |
+-------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`         | :ref:`get_source<class_DPITexture_method_get_source>`\ (\ ) |const|                                                                                                                                                                                                     |
+-------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                              | :ref:`set_size_override<class_DPITexture_method_set_size_override>`\ (\ size\: :ref:`Vector2i<class_Vector2i>`\ )                                                                                                                                                       |
+-------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                              | :ref:`set_source<class_DPITexture_method_set_source>`\ (\ source\: :ref:`String<class_String>`\ )                                                                                                                                                                       |
+-------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_base_scale**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_base_scale**\ (\ )

Texture scale. `1.0` is the original SVG size. Higher values result in a larger image.


----





- |void| **set_color_map**\ (\ value\: [Dictionary](class_dictionary.md)\ )
- [Dictionary](class_dictionary.md) **get_color_map**\ (\ )

If set, remaps texture colors according to [Color](class_color.md)-[Color](class_color.md) map.


----





- |void| **set_fix_alpha_border**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_fix_alpha_border**\ (\ )

If `true`, puts pixels of the same surrounding color in transition from transparent to opaque areas. For textures displayed with bilinear filtering, this helps to reduce the outline effect when exporting images from an image editor.


----





- |void| **set_premult_alpha**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_premult_alpha**\ (\ )

An alternative to fixing darkened borders with `fix_alpha_border` is to use premultiplied alpha. By enabling this option, the texture will be converted to this format. A premultiplied alpha texture requires specific materials to be displayed correctly:

- In 2D, a [CanvasItemMaterial](class_canvasitemmaterial.md) will need to be created and configured to use the [CanvasItemMaterial.BLEND_MODE_PREMULT_ALPHA](class_canvasitemmaterial.md) blend mode on [CanvasItem](class_canvasitem.md)\ s that use this texture. In custom `canvas_item` shaders, `render_mode blend_premul_alpha;` should be used.

- In 3D, a [BaseMaterial3D](class_basematerial3d.md) will need to be created and configured to use the [BaseMaterial3D.BLEND_MODE_PREMULT_ALPHA](class_basematerial3d.md) blend mode on materials that use this texture. In custom `spatial` shaders, `render_mode blend_premul_alpha;` should be used.


----





- |void| **set_saturation**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_saturation**\ (\ )

Overrides texture saturation.


----



## Method Descriptions





Creates a new **DPITexture** and initializes it by allocating and setting the SVG data to `source`.


----




Returns the [RID](class_rid.md) of the texture rasterized to match the oversampling of the currently drawn canvas item.


----




Returns this SVG texture's source code.


----



|void| **set_size_override**\ (\ size\: [Vector2i](class_vector2i.md)\ ) `🔗`

Resizes the texture to the specified dimensions.


----



|void| **set_source**\ (\ source\: [String](class_string.md)\ ) `🔗`

Sets this SVG texture's source code.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Texture2D](class_texture2d.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [ProjectSettings](class_projectsettings.md) · [Viewport](class_viewport.md) · [float](class_float.md) · [Dictionary](class_dictionary.md) · [bool](class_bool.md) · [String](class_string.md) · [RID](class_rid.md) · [Vector2i](class_vector2i.md) · [Color](class_color.md) · [CanvasItemMaterial](class_canvasitemmaterial.md) · [CanvasItem](class_canvasitem.md) · [BaseMaterial3D](class_basematerial3d.md)
