---
title: "Godot 4.7 - VisualShaderNodeTexture"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_visualshadernodetexture.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_visualshadernodetexture.rst) · [Unmodified local source](../../Source%20Files/classes/class_visualshadernodetexture.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# VisualShaderNodeTexture


**Inherits:** [VisualShaderNode](class_visualshadernode.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Performs a 2D texture lookup within the visual shader graph.



## Description


Performs a lookup operation on the provided texture, with support for multiple texture sources to choose from.



## Properties




```text
+--------------------------------------------------------------+--------------------------------------------------------------------------+-------+
| :ref:`Source<enum_VisualShaderNodeTexture_Source>`           | :ref:`source<class_VisualShaderNodeTexture_property_source>`             | ``0`` |
+--------------------------------------------------------------+--------------------------------------------------------------------------+-------+
| :ref:`Texture2D<class_Texture2D>`                            | :ref:`texture<class_VisualShaderNodeTexture_property_texture>`           |       |
+--------------------------------------------------------------+--------------------------------------------------------------------------+-------+
| :ref:`TextureType<enum_VisualShaderNodeTexture_TextureType>` | :ref:`texture_type<class_VisualShaderNodeTexture_property_texture_type>` | ``0`` |
+--------------------------------------------------------------+--------------------------------------------------------------------------+-------+
```



----



## Enumerations




enum **Source**: `🔗`




Use the texture given as an argument for this function.




Use the current viewport's texture as the source.




Use the texture from this shader's texture built-in (e.g. a texture of a [Sprite2D](class_sprite2d.md)).




Use the texture from this shader's normal map built-in.




Use the depth texture captured during the depth prepass. Only available when the depth prepass is used (i.e. in spatial shaders and in the forward_plus or gl_compatibility renderers).




Use the texture provided in the input port for this function.




Use the normal buffer captured during the depth prepass. Only available when the normal-roughness buffer is available (i.e. in spatial shaders and in the forward_plus renderer).




Use the roughness buffer captured during the depth prepass. Only available when the normal-roughness buffer is available (i.e. in spatial shaders and in the forward_plus renderer).




Represents the size of the `Source` enum.


----



enum **TextureType**: `🔗`




No hints are added to the uniform declaration.




Adds `source_color` as hint to the uniform declaration for proper conversion from nonlinear sRGB encoding to linear encoding.




Adds `hint_normal` as hint to the uniform declaration, which internally converts the texture for proper usage as normal map.




Represents the size of the `TextureType` enum.


----



## Property Descriptions






- |void| **set_source**\ (\ value\: `Source`\ )
- `Source` **get_source**\ (\ )

Determines the source for the lookup.


----





- |void| **set_texture**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_texture**\ (\ )

The source texture, if needed for the selected `source`.


----





- |void| **set_texture_type**\ (\ value\: `TextureType`\ )
- `TextureType` **get_texture_type**\ (\ )

Specifies the type of the texture if `source` is set to `SOURCE_TEXTURE`.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [VisualShaderNode](class_visualshadernode.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Texture2D](class_texture2d.md) · [Sprite2D](class_sprite2d.md)
