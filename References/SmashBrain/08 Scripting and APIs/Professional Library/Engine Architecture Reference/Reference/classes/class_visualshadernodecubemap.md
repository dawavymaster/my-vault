---
title: "Godot 4.7 - VisualShaderNodeCubemap"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_visualshadernodecubemap.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_visualshadernodecubemap.rst) · [Unmodified local source](../../Source%20Files/classes/class_visualshadernodecubemap.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# VisualShaderNodeCubemap


**Inherits:** [VisualShaderNode](class_visualshadernode.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A [Cubemap](class_cubemap.md) sampling node to be used within the visual shader graph.



## Description


Translated to `texture(cubemap, vec3)` in the shader language. Returns a color vector and alpha channel as scalar.



## Properties




```text
+--------------------------------------------------------------+--------------------------------------------------------------------------+-------+
| :ref:`TextureLayered<class_TextureLayered>`                  | :ref:`cube_map<class_VisualShaderNodeCubemap_property_cube_map>`         |       |
+--------------------------------------------------------------+--------------------------------------------------------------------------+-------+
| :ref:`Source<enum_VisualShaderNodeCubemap_Source>`           | :ref:`source<class_VisualShaderNodeCubemap_property_source>`             | ``0`` |
+--------------------------------------------------------------+--------------------------------------------------------------------------+-------+
| :ref:`TextureType<enum_VisualShaderNodeCubemap_TextureType>` | :ref:`texture_type<class_VisualShaderNodeCubemap_property_texture_type>` | ``0`` |
+--------------------------------------------------------------+--------------------------------------------------------------------------+-------+
```



----



## Enumerations




enum **Source**: `🔗`




Use the [Cubemap](class_cubemap.md) set via `cube_map`. If this is set to `source`, the `samplerCube` port is ignored.




Use the [Cubemap](class_cubemap.md) sampler reference passed via the `samplerCube` port. If this is set to `source`, the `cube_map` texture is ignored.




Represents the size of the `Source` enum.


----



enum **TextureType**: `🔗`




No hints are added to the uniform declaration.




Adds `source_color` as hint to the uniform declaration for proper conversion from nonlinear sRGB encoding to linear encoding.




Adds `hint_normal` as hint to the uniform declaration, which internally converts the texture for proper usage as normal map.




Represents the size of the `TextureType` enum.


----



## Property Descriptions






- |void| **set_cube_map**\ (\ value\: [TextureLayered](class_texturelayered.md)\ )
- [TextureLayered](class_texturelayered.md) **get_cube_map**\ (\ )

The [Cubemap](class_cubemap.md) texture to sample when using `SOURCE_TEXTURE` as `source`.


----





- |void| **set_source**\ (\ value\: `Source`\ )
- `Source` **get_source**\ (\ )

Defines which source should be used for the sampling.


----





- |void| **set_texture_type**\ (\ value\: `TextureType`\ )
- `TextureType` **get_texture_type**\ (\ )

Defines the type of data provided by the source texture.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [VisualShaderNode](class_visualshadernode.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Cubemap](class_cubemap.md) · [TextureLayered](class_texturelayered.md)
