---
title: "Godot 4.7 - RDTextureFormat"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_rdtextureformat.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_rdtextureformat.rst) · [Unmodified local source](../../Source%20Files/classes/class_rdtextureformat.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# RDTextureFormat


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Texture format (used by [RenderingDevice](class_renderingdevice.md)).



## Description


This object is used by [RenderingDevice](class_renderingdevice.md).



## Properties




```text
+------------------------------------------------------------------------------+----------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`                                                        | :ref:`array_layers<class_RDTextureFormat_property_array_layers>`           | ``1``     |
+------------------------------------------------------------------------------+----------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`                                                        | :ref:`depth<class_RDTextureFormat_property_depth>`                         | ``1``     |
+------------------------------------------------------------------------------+----------------------------------------------------------------------------+-----------+
| :ref:`DataFormat<enum_RenderingDevice_DataFormat>`                           | :ref:`format<class_RDTextureFormat_property_format>`                       | ``8``     |
+------------------------------------------------------------------------------+----------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`                                                        | :ref:`height<class_RDTextureFormat_property_height>`                       | ``1``     |
+------------------------------------------------------------------------------+----------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                                      | :ref:`is_discardable<class_RDTextureFormat_property_is_discardable>`       | ``false`` |
+------------------------------------------------------------------------------+----------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                                      | :ref:`is_resolve_buffer<class_RDTextureFormat_property_is_resolve_buffer>` | ``false`` |
+------------------------------------------------------------------------------+----------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`                                                        | :ref:`mipmaps<class_RDTextureFormat_property_mipmaps>`                     | ``1``     |
+------------------------------------------------------------------------------+----------------------------------------------------------------------------+-----------+
| :ref:`TextureSamples<enum_RenderingDevice_TextureSamples>`                   | :ref:`samples<class_RDTextureFormat_property_samples>`                     | ``0``     |
+------------------------------------------------------------------------------+----------------------------------------------------------------------------+-----------+
| :ref:`TextureType<enum_RenderingDevice_TextureType>`                         | :ref:`texture_type<class_RDTextureFormat_property_texture_type>`           | ``1``     |
+------------------------------------------------------------------------------+----------------------------------------------------------------------------+-----------+
| |bitfield|\[:ref:`TextureUsageBits<enum_RenderingDevice_TextureUsageBits>`\] | :ref:`usage_bits<class_RDTextureFormat_property_usage_bits>`               | ``0``     |
+------------------------------------------------------------------------------+----------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`                                                        | :ref:`width<class_RDTextureFormat_property_width>`                         | ``1``     |
+------------------------------------------------------------------------------+----------------------------------------------------------------------------+-----------+
```




## Methods




```text
+--------+---------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`add_shareable_format<class_RDTextureFormat_method_add_shareable_format>`\ (\ format\: :ref:`DataFormat<enum_RenderingDevice_DataFormat>`\ )       |
+--------+---------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`remove_shareable_format<class_RDTextureFormat_method_remove_shareable_format>`\ (\ format\: :ref:`DataFormat<enum_RenderingDevice_DataFormat>`\ ) |
+--------+---------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_array_layers**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_array_layers**\ (\ )

The number of layers in the texture. Only relevant for 2D texture arrays.


----





- |void| **set_depth**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_depth**\ (\ )

The texture's depth (in pixels). This is always `1` for 2D textures.


----





- |void| **set_format**\ (\ value\: [DataFormat](class_renderingdevice.md)\ )
- [DataFormat](class_renderingdevice.md) **get_format**\ (\ )

The texture's pixel data format.


----





- |void| **set_height**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_height**\ (\ )

The texture's height (in pixels).


----





- |void| **set_is_discardable**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_is_discardable**\ (\ )

If a texture is discardable, its contents do not need to be preserved between frames. This flag is only relevant when the texture is used as target in a draw list.

This information is used by [RenderingDevice](class_renderingdevice.md) to figure out if a texture's contents can be discarded, eliminating unnecessary writes to memory and boosting performance.


----





- |void| **set_is_resolve_buffer**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_is_resolve_buffer**\ (\ )

The texture will be used as the destination of a resolve operation.


----





- |void| **set_mipmaps**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_mipmaps**\ (\ )

The number of mipmaps available in the texture.


----





- |void| **set_samples**\ (\ value\: [TextureSamples](class_renderingdevice.md)\ )
- [TextureSamples](class_renderingdevice.md) **get_samples**\ (\ )

The number of samples used when sampling the texture.


----





- |void| **set_texture_type**\ (\ value\: [TextureType](class_renderingdevice.md)\ )
- [TextureType](class_renderingdevice.md) **get_texture_type**\ (\ )

The texture type.


----



|bitfield|\[[TextureUsageBits](class_renderingdevice.md)\] **usage_bits** = `0` `🔗`


- |void| **set_usage_bits**\ (\ value\: |bitfield|\[[TextureUsageBits](class_renderingdevice.md)\]\ )
- |bitfield|\[[TextureUsageBits](class_renderingdevice.md)\] **get_usage_bits**\ (\ )

The texture's usage bits, which determine what can be done using the texture.


----





- |void| **set_width**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_width**\ (\ )

The texture's width (in pixels).


----



## Method Descriptions




|void| **add_shareable_format**\ (\ format\: [DataFormat](class_renderingdevice.md)\ ) `🔗`

Adds `format` as a valid format for the corresponding [RDTextureView](https://docs.godotengine.org/en/4.7/classes/class_rdtextureview.html)'s [RDTextureView.format_override](https://docs.godotengine.org/en/4.7/classes/class_rdtextureview.html) property. If any format is added as shareable, then the main `format` must also be added.


----



|void| **remove_shareable_format**\ (\ format\: [DataFormat](class_renderingdevice.md)\ ) `🔗`

Removes `format` from the list of valid formats that the corresponding [RDTextureView](https://docs.godotengine.org/en/4.7/classes/class_rdtextureview.html)'s [RDTextureView.format_override](https://docs.godotengine.org/en/4.7/classes/class_rdtextureview.html) property can be set to.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [RenderingDevice](class_renderingdevice.md) · [int](class_int.md) · [bool](class_bool.md)
