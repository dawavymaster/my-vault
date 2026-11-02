---
title: "Godot 4.7 - ImageTexture"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_imagetexture.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_imagetexture.rst) · [Unmodified local source](../../Source%20Files/classes/class_imagetexture.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ImageTexture


**Inherits:** [Texture2D](class_texture2d.md) **<** [Texture](https://docs.godotengine.org/en/4.7/classes/class_texture.html) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A [Texture2D](class_texture2d.md) based on an [Image](class_image.md).



## Description


A [Texture2D](class_texture2d.md) based on an [Image](class_image.md). For an image to be displayed, an **ImageTexture** has to be created from it using the `create_from_image()` method:


```text
var image = Image.load_from_file("res://icon.svg")
var texture = ImageTexture.create_from_image(image)
$Sprite2D.texture = texture
```

This way, textures can be created at run-time by loading images both from within the editor and externally.

**Warning:** Prefer to load imported textures with [@GDScript.load()](class_@gdscript.md) over loading them from within the filesystem dynamically with [Image.load()](class_image.md), as it may not work in exported projects:


```text
var texture = load("res://icon.svg")
$Sprite2D.texture = texture
```

This is because images have to be imported as a [CompressedTexture2D](class_compressedtexture2d.md) first to be loaded with [@GDScript.load()](class_@gdscript.md). If you'd still like to load an image file just like any other [Resource](class_resource.md), import it as an [Image](class_image.md) resource instead, and then load it normally using the [@GDScript.load()](class_@gdscript.md) method.

**Note:** The image can be retrieved from an imported texture using the [Texture2D.get_image()](class_texture2d.md) method, which returns a copy of the image:


```text
var texture = load("res://icon.svg")
var image = texture.get_image()
```

An **ImageTexture** is not meant to be operated from within the editor interface directly, and is mostly useful for rendering images on screen dynamically via code. If you need to generate images procedurally from within the editor, consider saving and importing images as custom texture resources implementing a new [EditorImportPlugin](class_editorimportplugin.md).

**Note:** The maximum texture size is 16384×16384 pixels due to graphics hardware limitations.



## Tutorials


- [Importing images](../tutorials/assets_pipeline/importing_images.md)



## Properties




```text
+-------------------------+-------------------------+----------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | resource_local_to_scene | ``false`` (overrides :ref:`Resource<class_Resource_property_resource_local_to_scene>`) |
+-------------------------+-------------------------+----------------------------------------------------------------------------------------+
```




## Methods




```text
+-----------------------------------------+-------------------------------------------------------------------------------------------------------------------------+
| :ref:`ImageTexture<class_ImageTexture>` | :ref:`create_from_image<class_ImageTexture_method_create_from_image>`\ (\ image\: :ref:`Image<class_Image>`\ ) |static| |
+-----------------------------------------+-------------------------------------------------------------------------------------------------------------------------+
| |void|                                  | :ref:`set_image<class_ImageTexture_method_set_image>`\ (\ image\: :ref:`Image<class_Image>`\ )                          |
+-----------------------------------------+-------------------------------------------------------------------------------------------------------------------------+
| |void|                                  | :ref:`set_size_override<class_ImageTexture_method_set_size_override>`\ (\ size\: :ref:`Vector2i<class_Vector2i>`\ )     |
+-----------------------------------------+-------------------------------------------------------------------------------------------------------------------------+
| |void|                                  | :ref:`update<class_ImageTexture_method_update>`\ (\ image\: :ref:`Image<class_Image>`\ )                                |
+-----------------------------------------+-------------------------------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions





Creates a new **ImageTexture** and initializes it by allocating and setting the data from an [Image](class_image.md).


----



|void| **set_image**\ (\ image\: [Image](class_image.md)\ ) `🔗`

Replaces the texture's data with a new [Image](class_image.md). This will re-allocate new memory for the texture.

If you want to update the image, but don't need to change its parameters (format, size), use `update()` instead for better performance.


----



|void| **set_size_override**\ (\ size\: [Vector2i](class_vector2i.md)\ ) `🔗`

Resizes the texture to the specified dimensions.


----



|void| **update**\ (\ image\: [Image](class_image.md)\ ) `🔗`

Replaces the texture's data with a new [Image](class_image.md).

**Note:** The texture has to be created using `create_from_image()` or initialized first with the `set_image()` method before it can be updated. The new image dimensions, format, and mipmaps configuration should match the existing texture's image configuration.

Use this method over `set_image()` if you need to update the texture frequently, which is faster than allocating additional memory for a new texture each time.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Texture2D](class_texture2d.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Image](class_image.md) · [@GDScript](class_@gdscript.md) · [CompressedTexture2D](class_compressedtexture2d.md) · [EditorImportPlugin](class_editorimportplugin.md) · [bool](class_bool.md) · [Vector2i](class_vector2i.md) · [Importing images](../tutorials/assets_pipeline/importing_images.md)
