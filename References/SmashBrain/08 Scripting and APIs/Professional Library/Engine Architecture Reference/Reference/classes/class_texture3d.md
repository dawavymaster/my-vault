---
title: "Godot 4.7 - Texture3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_texture3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_texture3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_texture3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Texture3D


**Inherits:** [Texture](https://docs.godotengine.org/en/4.7/classes/class_texture.html) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [CompressedTexture3D](https://docs.godotengine.org/en/4.7/classes/class_compressedtexture3d.html), [ImageTexture3D](https://docs.godotengine.org/en/4.7/classes/class_imagetexture3d.html), [NoiseTexture3D](class_noisetexture3d.md), [PlaceholderTexture3D](https://docs.godotengine.org/en/4.7/classes/class_placeholdertexture3d.html), [Texture3DRD](https://docs.godotengine.org/en/4.7/classes/class_texture3drd.html)

Base class for 3-dimensional textures.



## Description


Base class for [ImageTexture3D](https://docs.godotengine.org/en/4.7/classes/class_imagetexture3d.html) and [CompressedTexture3D](https://docs.godotengine.org/en/4.7/classes/class_compressedtexture3d.html). Cannot be used directly, but contains all the functions necessary for accessing the derived resource types. **Texture3D** is the base class for all 3-dimensional texture types. See also [TextureLayered](class_texturelayered.md).

All images need to have the same width, height and number of mipmap levels.

To create such a texture file yourself, reimport your image files using the Godot Editor import presets.



## Methods




```text
+--------------------------------------------------------+-----------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Image<class_Image>`\] | :ref:`_get_data<class_Texture3D_private_method__get_data>`\ (\ ) |virtual| |required| |const|       |
+--------------------------------------------------------+-----------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                  | :ref:`_get_depth<class_Texture3D_private_method__get_depth>`\ (\ ) |virtual| |required| |const|     |
+--------------------------------------------------------+-----------------------------------------------------------------------------------------------------+
| :ref:`Format<enum_Image_Format>`                       | :ref:`_get_format<class_Texture3D_private_method__get_format>`\ (\ ) |virtual| |required| |const|   |
+--------------------------------------------------------+-----------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                  | :ref:`_get_height<class_Texture3D_private_method__get_height>`\ (\ ) |virtual| |required| |const|   |
+--------------------------------------------------------+-----------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                  | :ref:`_get_width<class_Texture3D_private_method__get_width>`\ (\ ) |virtual| |required| |const|     |
+--------------------------------------------------------+-----------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                | :ref:`_has_mipmaps<class_Texture3D_private_method__has_mipmaps>`\ (\ ) |virtual| |required| |const| |
+--------------------------------------------------------+-----------------------------------------------------------------------------------------------------+
| :ref:`Resource<class_Resource>`                        | :ref:`create_placeholder<class_Texture3D_method_create_placeholder>`\ (\ ) |const|                  |
+--------------------------------------------------------+-----------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Image<class_Image>`\] | :ref:`get_data<class_Texture3D_method_get_data>`\ (\ ) |const|                                      |
+--------------------------------------------------------+-----------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                  | :ref:`get_depth<class_Texture3D_method_get_depth>`\ (\ ) |const|                                    |
+--------------------------------------------------------+-----------------------------------------------------------------------------------------------------+
| :ref:`Format<enum_Image_Format>`                       | :ref:`get_format<class_Texture3D_method_get_format>`\ (\ ) |const|                                  |
+--------------------------------------------------------+-----------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                  | :ref:`get_height<class_Texture3D_method_get_height>`\ (\ ) |const|                                  |
+--------------------------------------------------------+-----------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                  | :ref:`get_width<class_Texture3D_method_get_width>`\ (\ ) |const|                                    |
+--------------------------------------------------------+-----------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                | :ref:`has_mipmaps<class_Texture3D_method_has_mipmaps>`\ (\ ) |const|                                |
+--------------------------------------------------------+-----------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions





Called when the **Texture3D**'s data is queried.


----




Called when the **Texture3D**'s depth is queried.


----




Called when the **Texture3D**'s format is queried.


----




Called when the **Texture3D**'s height is queried.


----




Called when the **Texture3D**'s width is queried.


----




Called when the presence of mipmaps in the **Texture3D** is queried.


----




Creates a placeholder version of this resource ([PlaceholderTexture3D](https://docs.godotengine.org/en/4.7/classes/class_placeholdertexture3d.html)).


----




Returns the **Texture3D**'s data as an array of [Image](class_image.md)\ s. Each [Image](class_image.md) represents a *slice* of the **Texture3D**, with different slices mapping to different depth (Z axis) levels.


----




Returns the **Texture3D**'s depth in pixels. Depth is typically represented by the Z axis (a dimension not present in [Texture2D](class_texture2d.md)).


----




Returns the current format being used by this texture.


----




Returns the **Texture3D**'s height in pixels. Width is typically represented by the Y axis.


----




Returns the **Texture3D**'s width in pixels. Width is typically represented by the X axis.


----




Returns `true` if the **Texture3D** has generated mipmaps.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [NoiseTexture3D](class_noisetexture3d.md) · [TextureLayered](class_texturelayered.md) · [Array](class_array.md) · [Image](class_image.md) · [int](class_int.md) · [bool](class_bool.md) · [Texture2D](class_texture2d.md)
