---
title: "Godot 4.7 - TextureLayered"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_texturelayered.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_texturelayered.rst) · [Unmodified local source](../../Source%20Files/classes/class_texturelayered.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# TextureLayered


**Inherits:** [Texture](https://docs.godotengine.org/en/4.7/classes/class_texture.html) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [CompressedTextureLayered](https://docs.godotengine.org/en/4.7/classes/class_compressedtexturelayered.html), [ImageTextureLayered](class_imagetexturelayered.md), [PlaceholderTextureLayered](https://docs.godotengine.org/en/4.7/classes/class_placeholdertexturelayered.html), [TextureLayeredRD](https://docs.godotengine.org/en/4.7/classes/class_texturelayeredrd.html)

Base class for texture types which contain the data of multiple [Image](class_image.md)\ s. Each image is of the same size and format.



## Description


Base class for [ImageTextureLayered](class_imagetexturelayered.md) and [CompressedTextureLayered](https://docs.godotengine.org/en/4.7/classes/class_compressedtexturelayered.html). Cannot be used directly, but contains all the functions necessary for accessing the derived resource types. See also [Texture3D](class_texture3d.md).

Data is set on a per-layer basis. For [Texture2DArray](class_texture2darray.md)\ s, the layer specifies the array layer.

All images need to have the same width, height and number of mipmap levels.

A **TextureLayered** can be loaded with [ResourceLoader.load()](class_resourceloader.md).

Internally, Godot maps these files to their respective counterparts in the target rendering driver (Vulkan, OpenGL3).



## Methods




```text
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Format<enum_Image_Format>`                    | :ref:`_get_format<class_TextureLayered_private_method__get_format>`\ (\ ) |virtual| |required| |const|                                              |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                               | :ref:`_get_height<class_TextureLayered_private_method__get_height>`\ (\ ) |virtual| |required| |const|                                              |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Image<class_Image>`                           | :ref:`_get_layer_data<class_TextureLayered_private_method__get_layer_data>`\ (\ layer_index\: :ref:`int<class_int>`\ ) |virtual| |required| |const| |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                               | :ref:`_get_layered_type<class_TextureLayered_private_method__get_layered_type>`\ (\ ) |virtual| |required| |const|                                  |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                               | :ref:`_get_layers<class_TextureLayered_private_method__get_layers>`\ (\ ) |virtual| |required| |const|                                              |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                               | :ref:`_get_width<class_TextureLayered_private_method__get_width>`\ (\ ) |virtual| |required| |const|                                                |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                             | :ref:`_has_mipmaps<class_TextureLayered_private_method__has_mipmaps>`\ (\ ) |virtual| |required| |const|                                            |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Format<enum_Image_Format>`                    | :ref:`get_format<class_TextureLayered_method_get_format>`\ (\ ) |const|                                                                             |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                               | :ref:`get_height<class_TextureLayered_method_get_height>`\ (\ ) |const|                                                                             |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Image<class_Image>`                           | :ref:`get_layer_data<class_TextureLayered_method_get_layer_data>`\ (\ layer\: :ref:`int<class_int>`\ ) |const|                                      |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`LayeredType<enum_TextureLayered_LayeredType>` | :ref:`get_layered_type<class_TextureLayered_method_get_layered_type>`\ (\ ) |const|                                                                 |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                               | :ref:`get_layers<class_TextureLayered_method_get_layers>`\ (\ ) |const|                                                                             |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                               | :ref:`get_width<class_TextureLayered_method_get_width>`\ (\ ) |const|                                                                               |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                             | :ref:`has_mipmaps<class_TextureLayered_method_has_mipmaps>`\ (\ ) |const|                                                                           |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **LayeredType**: `🔗`




Texture is a generic [Texture2DArray](class_texture2darray.md).




Texture is a [Cubemap](class_cubemap.md), with each side in its own layer (6 in total).




Texture is a [CubemapArray](class_cubemaparray.md), with each cubemap being made of 6 layers.


----



## Method Descriptions





Called when the **TextureLayered**'s format is queried.


----




Called when the **TextureLayered**'s height is queried.


----




Called when the data for a layer in the **TextureLayered** is queried.


----




Called when the layers' type in the **TextureLayered** is queried.


----




Called when the number of layers in the **TextureLayered** is queried.


----




Called when the **TextureLayered**'s width queried.


----




Called when the presence of mipmaps in the **TextureLayered** is queried.


----




Returns the current format being used by this texture.


----




Returns the height of the texture in pixels. Height is typically represented by the Y axis.


----




Returns an [Image](class_image.md) resource with the data from specified `layer`.


----




Returns the **TextureLayered**'s type. The type determines how the data is accessed, with cubemaps having special types.


----




Returns the number of referenced [Image](class_image.md)\ s.


----




Returns the width of the texture in pixels. Width is typically represented by the X axis.


----




Returns `true` if the layers have generated mipmaps.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [ImageTextureLayered](class_imagetexturelayered.md) · [Image](class_image.md) · [Texture3D](class_texture3d.md) · [Texture2DArray](class_texture2darray.md) · [ResourceLoader](class_resourceloader.md) · [int](class_int.md) · [bool](class_bool.md) · [Cubemap](class_cubemap.md) · [CubemapArray](class_cubemaparray.md)
