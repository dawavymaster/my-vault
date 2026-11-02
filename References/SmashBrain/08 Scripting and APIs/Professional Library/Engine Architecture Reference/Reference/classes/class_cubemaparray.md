---
title: "Godot 4.7 - CubemapArray"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_cubemaparray.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_cubemaparray.rst) · [Unmodified local source](../../Source%20Files/classes/class_cubemaparray.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# CubemapArray


**Inherits:** [ImageTextureLayered](class_imagetexturelayered.md) **<** [TextureLayered](class_texturelayered.md) **<** [Texture](https://docs.godotengine.org/en/4.7/classes/class_texture.html) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

An array of [Cubemap](class_cubemap.md)\ s, stored together and with a single reference.



## Description


**CubemapArray**\ s are made of an array of [Cubemap](class_cubemap.md)\ s. Like [Cubemap](class_cubemap.md)\ s, they are made of multiple textures, the amount of which must be divisible by 6 (one for each face of the cube).

The primary benefit of **CubemapArray**\ s is that they can be accessed in shader code using a single texture reference. In other words, you can pass multiple [Cubemap](class_cubemap.md)\ s into a shader using a single **CubemapArray**. [Cubemap](class_cubemap.md)\ s are allocated in adjacent cache regions on the GPU, which makes **CubemapArray**\ s the most efficient way to store multiple [Cubemap](class_cubemap.md)\ s.

Godot uses **CubemapArray**\ s internally for many effects, including the [Sky](class_sky.md) if you set [ProjectSettings.rendering/reflections/sky_reflections/texture_array_reflections](class_projectsettings.md) to `true`.

To create such a texture file yourself, reimport your image files using the Godot Editor import presets. To create a CubemapArray from code, use [ImageTextureLayered.create_from_images()](class_imagetexturelayered.md) on an instance of the CubemapArray class.

The expected image order is X+, X-, Y+, Y-, Z+, Z- (in Godot's coordinate system, so Y+ is "up" and Z- is "forward"). You can use one of the following templates as a base:

- [2×3 cubemap template (default layout option)](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/assets_pipeline/img/cubemap_template_2x3.webp)\ 

- [3×2 cubemap template](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/assets_pipeline/img/cubemap_template_3x2.webp)\ 

- [1×6 cubemap template](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/assets_pipeline/img/cubemap_template_1x6.webp)\ 

- [6×1 cubemap template](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/assets_pipeline/img/cubemap_template_6x1.webp)\ 

Multiple layers are stacked on top of each other when using the default vertical import option (with the first layer at the top). Alternatively, you can choose a horizontal layout in the import options (with the first layer at the left).

**Note:** **CubemapArray** is not supported in the Compatibility renderer due to graphics API limitations.



## Methods




```text
+---------------------------------+---------------------------------------------------------------------------------------+
| :ref:`Resource<class_Resource>` | :ref:`create_placeholder<class_CubemapArray_method_create_placeholder>`\ (\ ) |const| |
+---------------------------------+---------------------------------------------------------------------------------------+
```



----



## Method Descriptions





Creates a placeholder version of this resource ([PlaceholderCubemapArray](https://docs.godotengine.org/en/4.7/classes/class_placeholdercubemaparray.html)).

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [ImageTextureLayered](class_imagetexturelayered.md) · [TextureLayered](class_texturelayered.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Cubemap](class_cubemap.md) · [Sky](class_sky.md) · [ProjectSettings](class_projectsettings.md)
