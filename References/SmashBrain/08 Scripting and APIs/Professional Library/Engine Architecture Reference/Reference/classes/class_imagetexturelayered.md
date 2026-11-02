---
title: "Godot 4.7 - ImageTextureLayered"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_imagetexturelayered.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_imagetexturelayered.rst) · [Unmodified local source](../../Source%20Files/classes/class_imagetexturelayered.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ImageTextureLayered


**Inherits:** [TextureLayered](class_texturelayered.md) **<** [Texture](https://docs.godotengine.org/en/4.7/classes/class_texture.html) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [Cubemap](class_cubemap.md), [CubemapArray](class_cubemaparray.md), [Texture2DArray](class_texture2darray.md)

Base class for texture types which contain the data of multiple [ImageTexture](class_imagetexture.md)\ s. Each image is of the same size and format.



## Description


Base class for [Texture2DArray](class_texture2darray.md), [Cubemap](class_cubemap.md) and [CubemapArray](class_cubemaparray.md). Cannot be used directly, but contains all the functions necessary for accessing the derived resource types. See also [Texture3D](class_texture3d.md).



## Methods




```text
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>` | :ref:`create_from_images<class_ImageTextureLayered_method_create_from_images>`\ (\ images\: :ref:`Array<class_Array>`\[:ref:`Image<class_Image>`\]\ ) |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`update_layer<class_ImageTextureLayered_method_update_layer>`\ (\ image\: :ref:`Image<class_Image>`, layer\: :ref:`int<class_int>`\ )            |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions





Creates an **ImageTextureLayered** from an array of [Image](class_image.md)\ s. See [Image.create()](class_image.md) for the expected data format. The first image decides the width, height, image format and mipmapping setting. The other images *must* have the same width, height, image format and mipmapping setting.

Each [Image](class_image.md) represents one `layer`.


```text
# Fill in an array of Images with different colors.
var images = []
const LAYERS = 6
for i in LAYERS:
    var image = Image.create_empty(128, 128, false, Image.FORMAT_RGB8)
    if i % 3 == 0:
        image.fill(Color.RED)
    elif i % 3 == 1:
        image.fill(Color.GREEN)
    else:
        image.fill(Color.BLUE)
    images.push_back(image)

# Create and save a 2D texture array. The array of images must have at least 1 Image.
var texture_2d_array = Texture2DArray.new()
texture_2d_array.create_from_images(images)
ResourceSaver.save(texture_2d_array, "res://texture_2d_array.res", ResourceSaver.FLAG_COMPRESS)

# Create and save a cubemap. The array of images must have exactly 6 Images.
# The cubemap's images are specified in this order: X+, X-, Y+, Y-, Z+, Z-
# (in Godot's coordinate system, so Y+ is "up" and Z- is "forward").
var cubemap = Cubemap.new()
cubemap.create_from_images(images)
ResourceSaver.save(cubemap, "res://cubemap.res", ResourceSaver.FLAG_COMPRESS)

# Create and save a cubemap array. The array of images must have a multiple of 6 Images.
# Each cubemap's images are specified in this order: X+, X-, Y+, Y-, Z+, Z-
# (in Godot's coordinate system, so Y+ is "up" and Z- is "forward").
var cubemap_array = CubemapArray.new()
cubemap_array.create_from_images(images)
ResourceSaver.save(cubemap_array, "res://cubemap_array.res", ResourceSaver.FLAG_COMPRESS)
```


----



|void| **update_layer**\ (\ image\: [Image](class_image.md), layer\: [int](class_int.md)\ ) `🔗`

Replaces the existing [Image](class_image.md) data at the given `layer` with this new image.

The given [Image](class_image.md) must have the same width, height, image format, and mipmapping flag as the rest of the referenced images.

If the image format is unsupported, it will be decompressed and converted to a similar and supported [Format](class_image.md).

The update is immediate: it's synchronized with drawing.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [TextureLayered](class_texturelayered.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Cubemap](class_cubemap.md) · [CubemapArray](class_cubemaparray.md) · [Texture2DArray](class_texture2darray.md) · [ImageTexture](class_imagetexture.md) · [Texture3D](class_texture3d.md) · [@GlobalScope](class_@globalscope.md) · [Array](class_array.md) · [Image](class_image.md) · [int](class_int.md)
