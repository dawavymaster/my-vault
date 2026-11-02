---
title: "Godot 4.7 - VisualShaderNodeTextureParameter"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_visualshadernodetextureparameter.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_visualshadernodetextureparameter.rst) · [Unmodified local source](../../Source%20Files/classes/class_visualshadernodetextureparameter.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# VisualShaderNodeTextureParameter


**Inherits:** [VisualShaderNodeParameter](class_visualshadernodeparameter.md) **<** [VisualShaderNode](class_visualshadernode.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [VisualShaderNodeCubemapParameter](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodecubemapparameter.html), [VisualShaderNodeTexture2DArrayParameter](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodetexture2darrayparameter.html), [VisualShaderNodeTexture2DParameter](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodetexture2dparameter.html), [VisualShaderNodeTexture3DParameter](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodetexture3dparameter.html), [VisualShaderNodeTextureParameterTriplanar](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodetextureparametertriplanar.html)

Performs a uniform texture lookup within the visual shader graph.



## Description


Performs a lookup operation on the texture provided as a uniform for the shader.



## Properties




```text
+---------------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------+
| :ref:`ColorDefault<enum_VisualShaderNodeTextureParameter_ColorDefault>`   | :ref:`color_default<class_VisualShaderNodeTextureParameter_property_color_default>`   | ``0`` |
+---------------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------+
| :ref:`TextureFilter<enum_VisualShaderNodeTextureParameter_TextureFilter>` | :ref:`texture_filter<class_VisualShaderNodeTextureParameter_property_texture_filter>` | ``0`` |
+---------------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------+
| :ref:`TextureRepeat<enum_VisualShaderNodeTextureParameter_TextureRepeat>` | :ref:`texture_repeat<class_VisualShaderNodeTextureParameter_property_texture_repeat>` | ``0`` |
+---------------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------+
| :ref:`TextureSource<enum_VisualShaderNodeTextureParameter_TextureSource>` | :ref:`texture_source<class_VisualShaderNodeTextureParameter_property_texture_source>` | ``0`` |
+---------------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------+
| :ref:`TextureType<enum_VisualShaderNodeTextureParameter_TextureType>`     | :ref:`texture_type<class_VisualShaderNodeTextureParameter_property_texture_type>`     | ``0`` |
+---------------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------+
```



----



## Enumerations




enum **TextureType**: `🔗`




No hints are added to the uniform declaration.




Adds `source_color` as hint to the uniform declaration for proper conversion from nonlinear sRGB encoding to linear encoding.




Adds `hint_normal` as hint to the uniform declaration, which internally converts the texture for proper usage as normal map.




Adds `hint_anisotropy` as hint to the uniform declaration to use for a flowmap.




Represents the size of the `TextureType` enum.


----



enum **ColorDefault**: `🔗`




Defaults to fully opaque white color.




Defaults to fully opaque black color.




Defaults to fully transparent black color.




Represents the size of the `ColorDefault` enum.


----



enum **TextureFilter**: `🔗`




Sample the texture using the filter determined by the node this shader is attached to.




The texture filter reads from the nearest pixel only. This makes the texture look pixelated from up close, and grainy from a distance (due to mipmaps not being sampled).




The texture filter blends between the nearest 4 pixels. This makes the texture look smooth from up close, and grainy from a distance (due to mipmaps not being sampled).




The texture filter reads from the nearest pixel and blends between the nearest 2 mipmaps (or uses the nearest mipmap if [ProjectSettings.rendering/textures/default_filters/use_nearest_mipmap_filter](class_projectsettings.md) is `true`). This makes the texture look pixelated from up close, and smooth from a distance.

Use this for non-pixel art textures that may be viewed at a low scale (e.g. due to [Camera2D](class_camera2d.md) zoom or sprite scaling), as mipmaps are important to smooth out pixels that are smaller than on-screen pixels.




The texture filter blends between the nearest 4 pixels and between the nearest 2 mipmaps (or uses the nearest mipmap if [ProjectSettings.rendering/textures/default_filters/use_nearest_mipmap_filter](class_projectsettings.md) is `true`). This makes the texture look smooth from up close, and smooth from a distance.

Use this for non-pixel art textures that may be viewed at a low scale (e.g. due to [Camera2D](class_camera2d.md) zoom or sprite scaling), as mipmaps are important to smooth out pixels that are smaller than on-screen pixels.




The texture filter reads from the nearest pixel and blends between 2 mipmaps (or uses the nearest mipmap if [ProjectSettings.rendering/textures/default_filters/use_nearest_mipmap_filter](class_projectsettings.md) is `true`) based on the angle between the surface and the camera view. This makes the texture look pixelated from up close, and smooth from a distance. Anisotropic filtering improves texture quality on surfaces that are almost in line with the camera, but is slightly slower. The anisotropic filtering level can be changed by adjusting [ProjectSettings.rendering/textures/default_filters/anisotropic_filtering_level](class_projectsettings.md).

**Note:** This texture filter is rarely useful in 2D projects. `FILTER_NEAREST_MIPMAP` is usually more appropriate in this case.




The texture filter blends between the nearest 4 pixels and blends between 2 mipmaps (or uses the nearest mipmap if [ProjectSettings.rendering/textures/default_filters/use_nearest_mipmap_filter](class_projectsettings.md) is `true`) based on the angle between the surface and the camera view. This makes the texture look smooth from up close, and smooth from a distance. Anisotropic filtering improves texture quality on surfaces that are almost in line with the camera, but is slightly slower. The anisotropic filtering level can be changed by adjusting [ProjectSettings.rendering/textures/default_filters/anisotropic_filtering_level](class_projectsettings.md).

**Note:** This texture filter is rarely useful in 2D projects. `FILTER_LINEAR_MIPMAP` is usually more appropriate in this case.




Represents the size of the `TextureFilter` enum.


----



enum **TextureRepeat**: `🔗`




Sample the texture using the repeat mode determined by the node this shader is attached to.




Texture will repeat normally.




Texture will not repeat.




Represents the size of the `TextureRepeat` enum.


----



enum **TextureSource**: `🔗`




The texture source is not specified in the shader.




The texture source is the screen texture which captures all opaque objects drawn this frame.




The texture source is the depth texture from the depth prepass.




The texture source is the normal-roughness buffer from the depth prepass.




Represents the size of the `TextureSource` enum.


----



## Property Descriptions






- |void| **set_color_default**\ (\ value\: `ColorDefault`\ )
- `ColorDefault` **get_color_default**\ (\ )

Sets the default color if no texture is assigned to the uniform.


----





- |void| **set_texture_filter**\ (\ value\: `TextureFilter`\ )
- `TextureFilter` **get_texture_filter**\ (\ )

Sets the texture filtering mode.


----





- |void| **set_texture_repeat**\ (\ value\: `TextureRepeat`\ )
- `TextureRepeat` **get_texture_repeat**\ (\ )

Sets the texture repeating mode.


----





- |void| **set_texture_source**\ (\ value\: `TextureSource`\ )
- `TextureSource` **get_texture_source**\ (\ )

Sets the texture source mode. Used for reading from the screen, depth, or normal_roughness texture.


----





- |void| **set_texture_type**\ (\ value\: `TextureType`\ )
- `TextureType` **get_texture_type**\ (\ )

Defines the type of data provided by the source texture.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [VisualShaderNodeParameter](class_visualshadernodeparameter.md) · [VisualShaderNode](class_visualshadernode.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [ProjectSettings](class_projectsettings.md) · [Camera2D](class_camera2d.md)
