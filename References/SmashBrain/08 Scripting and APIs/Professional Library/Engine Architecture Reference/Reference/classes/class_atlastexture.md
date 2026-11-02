---
title: "Godot 4.7 - AtlasTexture"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_atlastexture.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_atlastexture.rst) · [Unmodified local source](../../Source%20Files/classes/class_atlastexture.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AtlasTexture


**Inherits:** [Texture2D](class_texture2d.md) **<** [Texture](https://docs.godotengine.org/en/4.7/classes/class_texture.html) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A texture that crops out part of another Texture2D.



## Description



Multiple **AtlasTexture** resources can be cropped from the same `atlas`. Packing many smaller textures into a singular large texture helps to optimize video memory costs and render calls.

**Note:** **AtlasTexture** cannot be used in an [AnimatedTexture](class_animatedtexture.md), and will not tile properly in nodes such as [TextureRect](class_texturerect.md) or [Sprite2D](class_sprite2d.md). To tile an **AtlasTexture**, modify its `region` instead.



## Properties




```text
+-----------------------------------+-------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`atlas<class_AtlasTexture_property_atlas>`             |                                                                                        |
+-----------------------------------+-------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`           | :ref:`filter_clip<class_AtlasTexture_property_filter_clip>` | ``false``                                                                              |
+-----------------------------------+-------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`Rect2<class_Rect2>`         | :ref:`margin<class_AtlasTexture_property_margin>`           | ``Rect2(0, 0, 0, 0)``                                                                  |
+-----------------------------------+-------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`Rect2<class_Rect2>`         | :ref:`region<class_AtlasTexture_property_region>`           | ``Rect2(0, 0, 0, 0)``                                                                  |
+-----------------------------------+-------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`           | resource_local_to_scene                                     | ``false`` (overrides :ref:`Resource<class_Resource_property_resource_local_to_scene>`) |
+-----------------------------------+-------------------------------------------------------------+----------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_atlas**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_atlas**\ (\ )

The texture that contains the atlas. Can be any type inheriting from [Texture2D](class_texture2d.md), including another **AtlasTexture**.


----





- |void| **set_filter_clip**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **has_filter_clip**\ (\ )

If `true`, the area outside of the `region` is clipped to avoid bleeding of the surrounding texture pixels.


----





- |void| **set_margin**\ (\ value\: [Rect2](class_rect2.md)\ )
- [Rect2](class_rect2.md) **get_margin**\ (\ )

The margin around the `region`. Useful for small adjustments. If the [Rect2.size](class_rect2.md) of this property ("w" and "h" in the editor) is set, the drawn texture is resized to fit within the margin.


----





- |void| **set_region**\ (\ value\: [Rect2](class_rect2.md)\ )
- [Rect2](class_rect2.md) **get_region**\ (\ )

The region used to draw the `atlas`. If either dimension of the region's size is `0`, the value from `atlas` size will be used for that axis instead.

**Note:** The image size is always an integer, so the actual region size is rounded down.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Texture2D](class_texture2d.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [AnimatedTexture](class_animatedtexture.md) · [TextureRect](class_texturerect.md) · [Sprite2D](class_sprite2d.md) · [bool](class_bool.md) · [Rect2](class_rect2.md)
