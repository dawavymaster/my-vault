---
title: "Godot 4.7 - Sprite3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_sprite3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_sprite3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_sprite3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Sprite3D


**Inherits:** [SpriteBase3D](class_spritebase3d.md) **<** [GeometryInstance3D](class_geometryinstance3d.md) **<** [VisualInstance3D](class_visualinstance3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

2D sprite node in a 3D world.



## Description


A node that displays a 2D texture in a 3D environment. The texture displayed can be a region from a larger atlas texture, or a frame from a sprite sheet animation. See also [SpriteBase3D](class_spritebase3d.md) where properties such as the billboard mode are defined.



## Properties




```text
+-----------------------------------+---------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`             | :ref:`frame<class_Sprite3D_property_frame>`                   | ``0``                 |
+-----------------------------------+---------------------------------------------------------------+-----------------------+
| :ref:`Vector2i<class_Vector2i>`   | :ref:`frame_coords<class_Sprite3D_property_frame_coords>`     | ``Vector2i(0, 0)``    |
+-----------------------------------+---------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`             | :ref:`hframes<class_Sprite3D_property_hframes>`               | ``1``                 |
+-----------------------------------+---------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`           | :ref:`region_enabled<class_Sprite3D_property_region_enabled>` | ``false``             |
+-----------------------------------+---------------------------------------------------------------+-----------------------+
| :ref:`Rect2<class_Rect2>`         | :ref:`region_rect<class_Sprite3D_property_region_rect>`       | ``Rect2(0, 0, 0, 0)`` |
+-----------------------------------+---------------------------------------------------------------+-----------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`texture<class_Sprite3D_property_texture>`               |                       |
+-----------------------------------+---------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`             | :ref:`vframes<class_Sprite3D_property_vframes>`               | ``1``                 |
+-----------------------------------+---------------------------------------------------------------+-----------------------+
```



----



## Signals




**frame_changed**\ (\ ) `🔗`

Emitted when the `frame` changes.


----



**texture_changed**\ (\ ) `🔗`

Emitted when the `texture` changes.


----



## Property Descriptions






- |void| **set_frame**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_frame**\ (\ )

Current frame to display from sprite sheet. `hframes` or `vframes` must be greater than 1. This property is automatically adjusted when `hframes` or `vframes` are changed to keep pointing to the same visual frame (same column and row). If that's impossible, this value is reset to `0`.


----





- |void| **set_frame_coords**\ (\ value\: [Vector2i](class_vector2i.md)\ )
- [Vector2i](class_vector2i.md) **get_frame_coords**\ (\ )

Coordinates of the frame to display from sprite sheet. This is as an alias for the `frame` property. `hframes` or `vframes` must be greater than 1.


----





- |void| **set_hframes**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_hframes**\ (\ )

The number of columns in the sprite sheet. When this property is changed, `frame` is adjusted so that the same visual frame is maintained (same row and column). If that's impossible, `frame` is reset to `0`.


----





- |void| **set_region_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_region_enabled**\ (\ )

If `true`, the sprite will use `region_rect` and display only the specified part of its texture.


----





- |void| **set_region_rect**\ (\ value\: [Rect2](class_rect2.md)\ )
- [Rect2](class_rect2.md) **get_region_rect**\ (\ )

The region of the atlas texture to display. `region_enabled` must be `true`.


----





- |void| **set_texture**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_texture**\ (\ )



----





- |void| **set_vframes**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_vframes**\ (\ )

The number of rows in the sprite sheet. When this property is changed, `frame` is adjusted so that the same visual frame is maintained (same row and column). If that's impossible, `frame` is reset to `0`.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [SpriteBase3D](class_spritebase3d.md) · [GeometryInstance3D](class_geometryinstance3d.md) · [VisualInstance3D](class_visualinstance3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [int](class_int.md) · [Vector2i](class_vector2i.md) · [bool](class_bool.md) · [Rect2](class_rect2.md) · [Texture2D](class_texture2d.md)
