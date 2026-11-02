---
title: "Godot 4.7 - Texture2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_texture2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_texture2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_texture2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Texture2D


**Inherits:** [Texture](https://docs.godotengine.org/en/4.7/classes/class_texture.html) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [AnimatedTexture](class_animatedtexture.md), [AtlasTexture](class_atlastexture.md), [CameraTexture](https://docs.godotengine.org/en/4.7/classes/class_cameratexture.html), [CanvasTexture](class_canvastexture.md), [CompressedTexture2D](class_compressedtexture2d.md), [CurveTexture](class_curvetexture.md), [CurveXYZTexture](class_curvexyztexture.md), [DPITexture](class_dpitexture.md), [DrawableTexture2D](class_drawabletexture2d.md), [ExternalTexture](https://docs.godotengine.org/en/4.7/classes/class_externaltexture.html), [GradientTexture1D](https://docs.godotengine.org/en/4.7/classes/class_gradienttexture1d.html), [GradientTexture2D](class_gradienttexture2d.md), [ImageTexture](class_imagetexture.md), [MeshTexture](https://docs.godotengine.org/en/4.7/classes/class_meshtexture.html), [NoiseTexture2D](class_noisetexture2d.md), [PlaceholderTexture2D](https://docs.godotengine.org/en/4.7/classes/class_placeholdertexture2d.html), [PortableCompressedTexture2D](class_portablecompressedtexture2d.md), [Texture2DRD](https://docs.godotengine.org/en/4.7/classes/class_texture2drd.html), [ViewportTexture](class_viewporttexture.md)

Texture for 2D and 3D.



## Description


A texture works by registering an image in the video hardware, which then can be used in 3D models or 2D [Sprite2D](class_sprite2d.md) or GUI [Control](class_control.md).

Textures are often created by loading them from a file. See [@GDScript.load()](class_@gdscript.md).

**Texture2D** is a base for other resources. It cannot be used directly.

**Note:** The maximum texture size is 16384×16384 pixels due to graphics hardware limitations. Larger textures may fail to import.



## Methods




```text
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                           | :ref:`_draw<class_Texture2D_private_method__draw>`\ (\ to_canvas_item\: :ref:`RID<class_RID>`, pos\: :ref:`Vector2<class_Vector2>`, modulate\: :ref:`Color<class_Color>`, transpose\: :ref:`bool<class_bool>`\ ) |virtual| |const|                                                                                                           |
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                           | :ref:`_draw_rect<class_Texture2D_private_method__draw_rect>`\ (\ to_canvas_item\: :ref:`RID<class_RID>`, rect\: :ref:`Rect2<class_Rect2>`, tile\: :ref:`bool<class_bool>`, modulate\: :ref:`Color<class_Color>`, transpose\: :ref:`bool<class_bool>`\ ) |virtual| |const|                                                                    |
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                           | :ref:`_draw_rect_region<class_Texture2D_private_method__draw_rect_region>`\ (\ to_canvas_item\: :ref:`RID<class_RID>`, rect\: :ref:`Rect2<class_Rect2>`, src_rect\: :ref:`Rect2<class_Rect2>`, modulate\: :ref:`Color<class_Color>`, transpose\: :ref:`bool<class_bool>`, clip_uv\: :ref:`bool<class_bool>`\ ) |virtual| |const|             |
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Format<enum_Image_Format>` | :ref:`_get_format<class_Texture2D_private_method__get_format>`\ (\ ) |virtual| |const|                                                                                                                                                                                                                                                       |
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`            | :ref:`_get_height<class_Texture2D_private_method__get_height>`\ (\ ) |virtual| |required| |const|                                                                                                                                                                                                                                            |
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Image<class_Image>`        | :ref:`_get_image<class_Texture2D_private_method__get_image>`\ (\ ) |virtual| |const|                                                                                                                                                                                                                                                         |
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`            | :ref:`_get_mipmap_count<class_Texture2D_private_method__get_mipmap_count>`\ (\ ) |virtual| |const|                                                                                                                                                                                                                                           |
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`            | :ref:`_get_width<class_Texture2D_private_method__get_width>`\ (\ ) |virtual| |required| |const|                                                                                                                                                                                                                                              |
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`          | :ref:`_has_alpha<class_Texture2D_private_method__has_alpha>`\ (\ ) |virtual| |const|                                                                                                                                                                                                                                                         |
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`          | :ref:`_has_mipmaps<class_Texture2D_private_method__has_mipmaps>`\ (\ ) |virtual| |const|                                                                                                                                                                                                                                                     |
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`          | :ref:`_is_pixel_opaque<class_Texture2D_private_method__is_pixel_opaque>`\ (\ x\: :ref:`int<class_int>`, y\: :ref:`int<class_int>`\ ) |virtual| |const|                                                                                                                                                                                       |
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Resource<class_Resource>`  | :ref:`create_placeholder<class_Texture2D_method_create_placeholder>`\ (\ ) |const|                                                                                                                                                                                                                                                           |
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                           | :ref:`draw<class_Texture2D_method_draw>`\ (\ canvas_item\: :ref:`RID<class_RID>`, position\: :ref:`Vector2<class_Vector2>`, modulate\: :ref:`Color<class_Color>` = Color(1, 1, 1, 1), transpose\: :ref:`bool<class_bool>` = false\ ) |const|                                                                                                 |
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                           | :ref:`draw_rect<class_Texture2D_method_draw_rect>`\ (\ canvas_item\: :ref:`RID<class_RID>`, rect\: :ref:`Rect2<class_Rect2>`, tile\: :ref:`bool<class_bool>`, modulate\: :ref:`Color<class_Color>` = Color(1, 1, 1, 1), transpose\: :ref:`bool<class_bool>` = false\ ) |const|                                                               |
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                           | :ref:`draw_rect_region<class_Texture2D_method_draw_rect_region>`\ (\ canvas_item\: :ref:`RID<class_RID>`, rect\: :ref:`Rect2<class_Rect2>`, src_rect\: :ref:`Rect2<class_Rect2>`, modulate\: :ref:`Color<class_Color>` = Color(1, 1, 1, 1), transpose\: :ref:`bool<class_bool>` = false, clip_uv\: :ref:`bool<class_bool>` = true\ ) |const| |
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Format<enum_Image_Format>` | :ref:`get_format<class_Texture2D_method_get_format>`\ (\ ) |const|                                                                                                                                                                                                                                                                           |
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`            | :ref:`get_height<class_Texture2D_method_get_height>`\ (\ ) |const|                                                                                                                                                                                                                                                                           |
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Image<class_Image>`        | :ref:`get_image<class_Texture2D_method_get_image>`\ (\ ) |const|                                                                                                                                                                                                                                                                             |
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`            | :ref:`get_mipmap_count<class_Texture2D_method_get_mipmap_count>`\ (\ ) |const|                                                                                                                                                                                                                                                               |
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`    | :ref:`get_size<class_Texture2D_method_get_size>`\ (\ ) |const|                                                                                                                                                                                                                                                                               |
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`            | :ref:`get_width<class_Texture2D_method_get_width>`\ (\ ) |const|                                                                                                                                                                                                                                                                             |
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`          | :ref:`has_alpha<class_Texture2D_method_has_alpha>`\ (\ ) |const|                                                                                                                                                                                                                                                                             |
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`          | :ref:`has_mipmaps<class_Texture2D_method_has_mipmaps>`\ (\ ) |const|                                                                                                                                                                                                                                                                         |
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions




|void| **_draw**\ (\ to_canvas_item\: [RID](class_rid.md), pos\: [Vector2](class_vector2.md), modulate\: [Color](class_color.md), transpose\: [bool](class_bool.md)\ ) |virtual| |const| `🔗`

Called when the entire **Texture2D** is requested to be drawn over a [CanvasItem](class_canvasitem.md), with the top-left offset specified in `pos`. `modulate` specifies a multiplier for the colors being drawn, while `transpose` specifies whether drawing should be performed in column-major order instead of row-major order (resulting in 90-degree clockwise rotation).

**Note:** This is only used in 2D rendering, not 3D.


----



|void| **_draw_rect**\ (\ to_canvas_item\: [RID](class_rid.md), rect\: [Rect2](class_rect2.md), tile\: [bool](class_bool.md), modulate\: [Color](class_color.md), transpose\: [bool](class_bool.md)\ ) |virtual| |const| `🔗`

Called when the **Texture2D** is requested to be drawn onto [CanvasItem](class_canvasitem.md)'s specified `rect`. `modulate` specifies a multiplier for the colors being drawn, while `transpose` specifies whether drawing should be performed in column-major order instead of row-major order (resulting in 90-degree clockwise rotation).

**Note:** This is only used in 2D rendering, not 3D.


----



|void| **_draw_rect_region**\ (\ to_canvas_item\: [RID](class_rid.md), rect\: [Rect2](class_rect2.md), src_rect\: [Rect2](class_rect2.md), modulate\: [Color](class_color.md), transpose\: [bool](class_bool.md), clip_uv\: [bool](class_bool.md)\ ) |virtual| |const| `🔗`

Called when a part of the **Texture2D** specified by `src_rect`'s coordinates is requested to be drawn onto [CanvasItem](class_canvasitem.md)'s specified `rect`. `modulate` specifies a multiplier for the colors being drawn, while `transpose` specifies whether drawing should be performed in column-major order instead of row-major order (resulting in 90-degree clockwise rotation).

**Note:** This is only used in 2D rendering, not 3D.


----




Called when `get_format()` is called.


----




Called when the **Texture2D**'s height is queried.


----




Called when `get_image()` is called.


----




Called when `get_mipmap_count()` is called.


----




Called when the **Texture2D**'s width is queried.


----




Called when the presence of an alpha channel in the **Texture2D** is queried.


----




Called when `has_mipmaps()` is called.


----




Called when a pixel's opaque state in the **Texture2D** is queried at the specified `(x, y)` position.


----




Creates a placeholder version of this resource ([PlaceholderTexture2D](https://docs.godotengine.org/en/4.7/classes/class_placeholdertexture2d.html)).


----



|void| **draw**\ (\ canvas_item\: [RID](class_rid.md), position\: [Vector2](class_vector2.md), modulate\: [Color](class_color.md) = Color(1, 1, 1, 1), transpose\: [bool](class_bool.md) = false\ ) |const| `🔗`

Draws the texture using a [CanvasItem](class_canvasitem.md) with the [RenderingServer](class_renderingserver.md) API at the specified `position`.


----



|void| **draw_rect**\ (\ canvas_item\: [RID](class_rid.md), rect\: [Rect2](class_rect2.md), tile\: [bool](class_bool.md), modulate\: [Color](class_color.md) = Color(1, 1, 1, 1), transpose\: [bool](class_bool.md) = false\ ) |const| `🔗`

Draws the texture using a [CanvasItem](class_canvasitem.md) with the [RenderingServer](class_renderingserver.md) API.


----



|void| **draw_rect_region**\ (\ canvas_item\: [RID](class_rid.md), rect\: [Rect2](class_rect2.md), src_rect\: [Rect2](class_rect2.md), modulate\: [Color](class_color.md) = Color(1, 1, 1, 1), transpose\: [bool](class_bool.md) = false, clip_uv\: [bool](class_bool.md) = true\ ) |const| `🔗`

Draws a part of the texture using a [CanvasItem](class_canvasitem.md) with the [RenderingServer](class_renderingserver.md) API.


----




Returns the image format of the texture.


----




Returns the texture height in pixels.


----




Returns an [Image](class_image.md) that is a copy of data from this **Texture2D** (a new [Image](class_image.md) is created each time). [Image](class_image.md)\ s can be accessed and manipulated directly.

**Note:** This will return `null` if this **Texture2D** is invalid.

**Note:** This will fetch the texture data from the GPU, which might cause performance problems when overused. Avoid calling `get_image()` every frame, especially on large textures.


----




Returns the number of mipmaps of the texture.


----




Returns the texture size in pixels.


----




Returns the texture width in pixels.


----




Returns `true` if this **Texture2D** has an alpha channel.


----




Returns `true` if the texture has mipmaps.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [AnimatedTexture](class_animatedtexture.md) · [AtlasTexture](class_atlastexture.md) · [CanvasTexture](class_canvastexture.md) · [CompressedTexture2D](class_compressedtexture2d.md) · [CurveTexture](class_curvetexture.md) · [CurveXYZTexture](class_curvexyztexture.md) · [DPITexture](class_dpitexture.md) · [DrawableTexture2D](class_drawabletexture2d.md) · [GradientTexture2D](class_gradienttexture2d.md) · [ImageTexture](class_imagetexture.md) · [NoiseTexture2D](class_noisetexture2d.md) · [PortableCompressedTexture2D](class_portablecompressedtexture2d.md) · [ViewportTexture](class_viewporttexture.md) · [Sprite2D](class_sprite2d.md) · [Control](class_control.md) · [@GDScript](class_@gdscript.md) · [RID](class_rid.md) · [Vector2](class_vector2.md) · [Color](class_color.md) · [bool](class_bool.md) · [Rect2](class_rect2.md)
