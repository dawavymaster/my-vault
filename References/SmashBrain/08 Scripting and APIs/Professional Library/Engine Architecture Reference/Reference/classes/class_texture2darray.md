---
title: "Godot 4.7 - Texture2DArray"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_texture2darray.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_texture2darray.rst) · [Unmodified local source](../../Source%20Files/classes/class_texture2darray.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Texture2DArray


**Inherits:** [ImageTextureLayered](class_imagetexturelayered.md) **<** [TextureLayered](class_texturelayered.md) **<** [Texture](https://docs.godotengine.org/en/4.7/classes/class_texture.html) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A single texture resource which consists of multiple, separate images. Each image has the same dimensions and number of mipmap levels.



## Description


A Texture2DArray is different from a Texture3D: The Texture2DArray does not support trilinear interpolation between the [Image](class_image.md)\ s, i.e. no blending. See also [Cubemap](class_cubemap.md) and [CubemapArray](class_cubemaparray.md), which are texture arrays with specialized cubemap functions.

A Texture2DArray is also different from an [AtlasTexture](class_atlastexture.md): In a Texture2DArray, all images are treated separately. In an atlas, the regions (i.e. the single images) can be of different sizes. Furthermore, you usually need to add a padding around the regions, to prevent accidental UV mapping to more than one region. The same goes for mipmapping: Mipmap chains are handled separately for each layer. In an atlas, the slicing has to be done manually in the fragment shader.

To create such a texture file yourself, reimport your image files using the Godot Editor import presets. To create a Texture2DArray from code, use [ImageTextureLayered.create_from_images()](class_imagetexturelayered.md) on an instance of the Texture2DArray class.



## Methods




```text
+---------------------------------+-----------------------------------------------------------------------------------------+
| :ref:`Resource<class_Resource>` | :ref:`create_placeholder<class_Texture2DArray_method_create_placeholder>`\ (\ ) |const| |
+---------------------------------+-----------------------------------------------------------------------------------------+
```



----



## Method Descriptions





Creates a placeholder version of this resource ([PlaceholderTexture2DArray](https://docs.godotengine.org/en/4.7/classes/class_placeholdertexture2darray.html)).

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [ImageTextureLayered](class_imagetexturelayered.md) · [TextureLayered](class_texturelayered.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Image](class_image.md) · [Cubemap](class_cubemap.md) · [CubemapArray](class_cubemaparray.md) · [AtlasTexture](class_atlastexture.md)
