---
title: "Godot 4.7 - SpriteBase3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_spritebase3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_spritebase3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_spritebase3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# SpriteBase3D


**Inherits:** [GeometryInstance3D](class_geometryinstance3d.md) **<** [VisualInstance3D](class_visualinstance3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [AnimatedSprite3D](class_animatedsprite3d.md), [Sprite3D](class_sprite3d.md)

2D sprite node in 3D environment.



## Description


A node that displays 2D texture information in a 3D environment. See also [Sprite3D](class_sprite3d.md) where many other properties are defined.



## Properties




```text
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                                       | :ref:`alpha_antialiasing_edge<class_SpriteBase3D_property_alpha_antialiasing_edge>` | ``0.0``               |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------+-----------------------+
| :ref:`AlphaAntiAliasing<enum_BaseMaterial3D_AlphaAntiAliasing>` | :ref:`alpha_antialiasing_mode<class_SpriteBase3D_property_alpha_antialiasing_mode>` | ``0``                 |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------+-----------------------+
| :ref:`AlphaCutMode<enum_SpriteBase3D_AlphaCutMode>`             | :ref:`alpha_cut<class_SpriteBase3D_property_alpha_cut>`                             | ``0``                 |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                                       | :ref:`alpha_hash_scale<class_SpriteBase3D_property_alpha_hash_scale>`               | ``1.0``               |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                                       | :ref:`alpha_scissor_threshold<class_SpriteBase3D_property_alpha_scissor_threshold>` | ``0.5``               |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------+-----------------------+
| :ref:`Axis<enum_Vector3_Axis>`                                  | :ref:`axis<class_SpriteBase3D_property_axis>`                                       | ``2``                 |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------+-----------------------+
| :ref:`BillboardMode<enum_BaseMaterial3D_BillboardMode>`         | :ref:`billboard<class_SpriteBase3D_property_billboard>`                             | ``0``                 |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                                         | :ref:`centered<class_SpriteBase3D_property_centered>`                               | ``true``              |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                                         | :ref:`double_sided<class_SpriteBase3D_property_double_sided>`                       | ``true``              |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                                         | :ref:`fixed_size<class_SpriteBase3D_property_fixed_size>`                           | ``false``             |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                                         | :ref:`flip_h<class_SpriteBase3D_property_flip_h>`                                   | ``false``             |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                                         | :ref:`flip_v<class_SpriteBase3D_property_flip_v>`                                   | ``false``             |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------+-----------------------+
| :ref:`Color<class_Color>`                                       | :ref:`modulate<class_SpriteBase3D_property_modulate>`                               | ``Color(1, 1, 1, 1)`` |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                                         | :ref:`no_depth_test<class_SpriteBase3D_property_no_depth_test>`                     | ``false``             |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------+-----------------------+
| :ref:`Vector2<class_Vector2>`                                   | :ref:`offset<class_SpriteBase3D_property_offset>`                                   | ``Vector2(0, 0)``     |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                                       | :ref:`pixel_size<class_SpriteBase3D_property_pixel_size>`                           | ``0.01``              |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`                                           | :ref:`render_priority<class_SpriteBase3D_property_render_priority>`                 | ``0``                 |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                                         | :ref:`shaded<class_SpriteBase3D_property_shaded>`                                   | ``false``             |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------+-----------------------+
| :ref:`TextureFilter<enum_BaseMaterial3D_TextureFilter>`         | :ref:`texture_filter<class_SpriteBase3D_property_texture_filter>`                   | ``3``                 |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                                         | :ref:`transparent<class_SpriteBase3D_property_transparent>`                         | ``true``              |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------+-----------------------+
```




## Methods




```text
+-----------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`TriangleMesh<class_TriangleMesh>` | :ref:`generate_triangle_mesh<class_SpriteBase3D_method_generate_triangle_mesh>`\ (\ ) |const|                                                                |
+-----------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                 | :ref:`get_draw_flag<class_SpriteBase3D_method_get_draw_flag>`\ (\ flag\: :ref:`DrawFlags<enum_SpriteBase3D_DrawFlags>`\ ) |const|                            |
+-----------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Rect2<class_Rect2>`               | :ref:`get_item_rect<class_SpriteBase3D_method_get_item_rect>`\ (\ ) |const|                                                                                  |
+-----------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                  | :ref:`set_draw_flag<class_SpriteBase3D_method_set_draw_flag>`\ (\ flag\: :ref:`DrawFlags<enum_SpriteBase3D_DrawFlags>`, enabled\: :ref:`bool<class_bool>`\ ) |
+-----------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **DrawFlags**: `🔗`




If set, the texture's transparency and the opacity are used to make those parts of the sprite invisible.




If set, lights in the environment affect the sprite.




If set, texture can be seen from the back as well. If not, the texture is invisible when looking at it from behind.




Disables the depth test, so this object is drawn on top of all others. However, objects drawn after it in the draw order may cover it.




Label is scaled by depth so that it always appears the same size on screen.




Represents the size of the `DrawFlags` enum.


----



enum **AlphaCutMode**: `🔗`




This mode performs standard alpha blending. It can display translucent areas, but transparency sorting issues may be visible when multiple transparent materials are overlapping.




This mode only allows fully transparent or fully opaque pixels. Harsh edges will be visible unless some form of screen-space antialiasing is enabled (see [ProjectSettings.rendering/anti_aliasing/quality/screen_space_aa](class_projectsettings.md)). On the bright side, this mode doesn't suffer from transparency sorting issues when multiple transparent materials are overlapping. This mode is also known as *alpha testing* or *1-bit transparency*.




This mode draws fully opaque pixels in the depth prepass. This is slower than `ALPHA_CUT_DISABLED` or `ALPHA_CUT_DISCARD`, but it allows displaying translucent areas and smooth edges while using proper sorting.




This mode draws cuts off all values below a spatially-deterministic threshold, the rest will remain opaque.


----



## Property Descriptions






- |void| **set_alpha_antialiasing_edge**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_alpha_antialiasing_edge**\ (\ )

Threshold at which antialiasing will be applied on the alpha channel.


----





- |void| **set_alpha_antialiasing**\ (\ value\: [AlphaAntiAliasing](class_basematerial3d.md)\ )
- [AlphaAntiAliasing](class_basematerial3d.md) **get_alpha_antialiasing**\ (\ )

The type of alpha antialiasing to apply.


----





- |void| **set_alpha_cut_mode**\ (\ value\: `AlphaCutMode`\ )
- `AlphaCutMode` **get_alpha_cut_mode**\ (\ )

The alpha cutting mode to use for the sprite.


----





- |void| **set_alpha_hash_scale**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_alpha_hash_scale**\ (\ )

The hashing scale for Alpha Hash. Recommended values between `0` and `2`.


----





- |void| **set_alpha_scissor_threshold**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_alpha_scissor_threshold**\ (\ )

Threshold at which the alpha scissor will discard values.


----





- |void| **set_axis**\ (\ value\: [Axis](class_vector3.md)\ )
- [Axis](class_vector3.md) **get_axis**\ (\ )

The direction in which the front of the texture faces.


----





- |void| **set_billboard_mode**\ (\ value\: [BillboardMode](class_basematerial3d.md)\ )
- [BillboardMode](class_basematerial3d.md) **get_billboard_mode**\ (\ )

The billboard mode to use for the sprite.

**Note:** When billboarding is enabled and the material also casts shadows, billboards will face **the** camera in the scene when rendering shadows. In scenes with multiple cameras, the intended shadow cannot be determined and this will result in undefined behavior. See [GitHub Pull Request #72638](https://github.com/godotengine/godot/pull/72638) for details.


----





- |void| **set_centered**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_centered**\ (\ )

If `true`, texture will be centered.


----





- |void| **set_draw_flag**\ (\ flag\: `DrawFlags`, enabled\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_draw_flag**\ (\ flag\: `DrawFlags`\ ) |const|

If `true`, texture can be seen from the back as well, if `false`, it is invisible when looking at it from behind.


----





- |void| **set_draw_flag**\ (\ flag\: `DrawFlags`, enabled\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_draw_flag**\ (\ flag\: `DrawFlags`\ ) |const|

If `true`, the texture is rendered at the same size regardless of distance. The texture's size on screen is the same as if the camera was `1.0` units away from the texture's origin, regardless of the actual distance from the camera. The [Camera3D](class_camera3d.md)'s field of view (or [Camera3D.size](class_camera3d.md) when in orthogonal/frustum mode) still affects the size the sprite is drawn at.


----





- |void| **set_flip_h**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_flipped_h**\ (\ )

If `true`, texture is flipped horizontally.


----





- |void| **set_flip_v**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_flipped_v**\ (\ )

If `true`, texture is flipped vertically.


----





- |void| **set_modulate**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_modulate**\ (\ )

A color value used to *multiply* the texture's colors. Can be used for mood-coloring or to simulate the color of ambient light.

**Note:** Unlike [CanvasItem.modulate](class_canvasitem.md) for 2D, colors with values above `1.0` (overbright) are not supported.

**Note:** If a [GeometryInstance3D.material_override](class_geometryinstance3d.md) is defined on the **SpriteBase3D**, the material override must be configured to take vertex colors into account for albedo. Otherwise, the color defined in `modulate` will be ignored. For a [BaseMaterial3D](class_basematerial3d.md), [BaseMaterial3D.vertex_color_use_as_albedo](class_basematerial3d.md) must be `true`. For a [ShaderMaterial](class_shadermaterial.md), `ALBEDO *= COLOR.rgb;` must be inserted in the shader's `fragment()` function.


----





- |void| **set_draw_flag**\ (\ flag\: `DrawFlags`, enabled\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_draw_flag**\ (\ flag\: `DrawFlags`\ ) |const|

If `true`, depth testing is disabled and the object will be drawn in render order.


----





- |void| **set_offset**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_offset**\ (\ )

The texture's drawing offset.

**Note:** When you increase `offset`.y in Sprite3D, the sprite moves upward in world space (i.e., +Y is up).


----





- |void| **set_pixel_size**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_pixel_size**\ (\ )

The size of one pixel's width on the sprite to scale it in 3D.


----





- |void| **set_render_priority**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_render_priority**\ (\ )

Sets the render priority for the sprite. Higher priority objects will be sorted in front of lower priority objects.

**Note:** This only applies if `alpha_cut` is set to `ALPHA_CUT_DISABLED` (default value).

**Note:** This only applies to sorting of transparent objects. This will not impact how transparent objects are sorted relative to opaque objects. This is because opaque objects are not sorted, while transparent objects are sorted from back to front (subject to priority).


----





- |void| **set_draw_flag**\ (\ flag\: `DrawFlags`, enabled\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_draw_flag**\ (\ flag\: `DrawFlags`\ ) |const|

If `true`, the [Light3D](class_light3d.md) in the [Environment](class_environment.md) has effects on the sprite.


----





- |void| **set_texture_filter**\ (\ value\: [TextureFilter](class_basematerial3d.md)\ )
- [TextureFilter](class_basematerial3d.md) **get_texture_filter**\ (\ )

Filter flags for the texture.

**Note:** Linear filtering may cause artifacts around the edges, which are especially noticeable on opaque textures. To prevent this, use textures with transparent or identical colors around the edges.


----





- |void| **set_draw_flag**\ (\ flag\: `DrawFlags`, enabled\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_draw_flag**\ (\ flag\: `DrawFlags`\ ) |const|

If `true`, the texture's transparency and the opacity are used to make those parts of the sprite invisible.


----



## Method Descriptions





Returns a [TriangleMesh](class_trianglemesh.md) with the sprite's vertices following its current configuration (such as its `axis` and `pixel_size`).


----




Returns the value of the specified flag.


----




Returns the rectangle representing this sprite.


----



|void| **set_draw_flag**\ (\ flag\: `DrawFlags`, enabled\: [bool](class_bool.md)\ ) `🔗`

If `true`, the specified flag will be enabled.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [GeometryInstance3D](class_geometryinstance3d.md) · [VisualInstance3D](class_visualinstance3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [AnimatedSprite3D](class_animatedsprite3d.md) · [Sprite3D](class_sprite3d.md) · [float](class_float.md) · [BaseMaterial3D](class_basematerial3d.md) · [Vector3](class_vector3.md) · [bool](class_bool.md) · [Color](class_color.md) · [Vector2](class_vector2.md) · [int](class_int.md) · [TriangleMesh](class_trianglemesh.md) · [Rect2](class_rect2.md) · [ProjectSettings](class_projectsettings.md) · [Camera3D](class_camera3d.md) · [CanvasItem](class_canvasitem.md) · [ShaderMaterial](class_shadermaterial.md) · [Light3D](class_light3d.md) · [Environment](class_environment.md)
