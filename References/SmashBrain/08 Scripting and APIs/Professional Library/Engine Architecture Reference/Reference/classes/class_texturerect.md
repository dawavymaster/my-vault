---
title: "Godot 4.7 - TextureRect"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_texturerect.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_texturerect.rst) · [Unmodified local source](../../Source%20Files/classes/class_texturerect.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# TextureRect


**Inherits:** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A control that displays a texture.



## Description


A control that displays a texture, for example an icon inside a GUI. The texture's placement can be controlled with the `stretch_mode` property. It can scale, tile, or stay centered inside its bounding rectangle.



## Tutorials


- [3D Voxel Demo](https://godotengine.org/asset-library/asset/2755)



## Properties




```text
+--------------------------------------------------+--------------------------------------------------------------+-----------------------------------------------------------------------+
| :ref:`ExpandMode<enum_TextureRect_ExpandMode>`   | :ref:`expand_mode<class_TextureRect_property_expand_mode>`   | ``0``                                                                 |
+--------------------------------------------------+--------------------------------------------------------------+-----------------------------------------------------------------------+
| :ref:`bool<class_bool>`                          | :ref:`flip_h<class_TextureRect_property_flip_h>`             | ``false``                                                             |
+--------------------------------------------------+--------------------------------------------------------------+-----------------------------------------------------------------------+
| :ref:`bool<class_bool>`                          | :ref:`flip_v<class_TextureRect_property_flip_v>`             | ``false``                                                             |
+--------------------------------------------------+--------------------------------------------------------------+-----------------------------------------------------------------------+
| :ref:`MouseFilter<enum_Control_MouseFilter>`     | mouse_filter                                                 | ``1`` (overrides :ref:`Control<class_Control_property_mouse_filter>`) |
+--------------------------------------------------+--------------------------------------------------------------+-----------------------------------------------------------------------+
| :ref:`StretchMode<enum_TextureRect_StretchMode>` | :ref:`stretch_mode<class_TextureRect_property_stretch_mode>` | ``0``                                                                 |
+--------------------------------------------------+--------------------------------------------------------------+-----------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>`                | :ref:`texture<class_TextureRect_property_texture>`           |                                                                       |
+--------------------------------------------------+--------------------------------------------------------------+-----------------------------------------------------------------------+
```



----



## Enumerations




enum **ExpandMode**: `🔗`




The minimum size will be equal to texture size, i.e. **TextureRect** can't be smaller than the texture.




The size of the texture won't be considered for minimum size calculation, so the **TextureRect** can be shrunk down past the texture size.




The height of the texture will be ignored. Minimum width will be equal to the current height. Useful for horizontal layouts, e.g. inside [HBoxContainer](https://docs.godotengine.org/en/4.7/classes/class_hboxcontainer.html).




Same as `EXPAND_FIT_WIDTH`, but keeps texture's aspect ratio.




The width of the texture will be ignored. Minimum height will be equal to the current width. Useful for vertical layouts, e.g. inside [VBoxContainer](https://docs.godotengine.org/en/4.7/classes/class_vboxcontainer.html).




Same as `EXPAND_FIT_HEIGHT`, but keeps texture's aspect ratio.


----



enum **StretchMode**: `🔗`




Scale to fit the node's bounding rectangle.




Tile inside the node's bounding rectangle.

**Note:** `STRETCH_TILE` mode is not supported for `texture` set to an [AtlasTexture](class_atlastexture.md) with non-zero [AtlasTexture.margin](class_atlastexture.md).




The texture keeps its original size and stays in the bounding rectangle's top-left corner.




The texture keeps its original size and stays centered in the node's bounding rectangle.




Scale the texture to fit the node's bounding rectangle, but maintain the texture's aspect ratio.




Scale the texture to fit the node's bounding rectangle, center it and maintain its aspect ratio.




Scale the texture so that the shorter side fits the bounding rectangle. The other side clips to the node's limits.


----



## Property Descriptions






- |void| **set_expand_mode**\ (\ value\: `ExpandMode`\ )
- `ExpandMode` **get_expand_mode**\ (\ )

**Experimental:** Using `EXPAND_FIT_WIDTH`, `EXPAND_FIT_WIDTH_PROPORTIONAL`, `EXPAND_FIT_HEIGHT`, or `EXPAND_FIT_HEIGHT_PROPORTIONAL` may result in unstable behavior in some [Container](class_container.md) controls. This behavior may be re-evaluated and changed in the future.

Defines how minimum size is determined based on the texture's size.


----





- |void| **set_flip_h**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_flipped_h**\ (\ )

If `true`, texture is flipped horizontally.


----





- |void| **set_flip_v**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_flipped_v**\ (\ )

If `true`, texture is flipped vertically.


----





- |void| **set_stretch_mode**\ (\ value\: `StretchMode`\ )
- `StretchMode` **get_stretch_mode**\ (\ )

Controls the texture's behavior when resizing the node's bounding rectangle.


----





- |void| **set_texture**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_texture**\ (\ )

The node's [Texture2D](class_texture2d.md) resource.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [bool](class_bool.md) · [Texture2D](class_texture2d.md) · [AtlasTexture](class_atlastexture.md) · [Container](class_container.md)
