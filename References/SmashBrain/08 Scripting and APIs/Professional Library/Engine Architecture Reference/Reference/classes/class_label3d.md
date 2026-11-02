---
title: "Godot 4.7 - Label3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_label3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_label3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_label3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Label3D


**Inherits:** [GeometryInstance3D](class_geometryinstance3d.md) **<** [VisualInstance3D](class_visualinstance3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A node for displaying plain text in 3D space.



## Description


A node for displaying plain text in 3D space. By adjusting various properties of this node, you can configure things such as the text's appearance and whether it always faces the camera.



## Tutorials


- [3D text](../tutorials/3d/3d_text.md)



## Properties




```text
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                                 | :ref:`alpha_antialiasing_edge<class_Label3D_property_alpha_antialiasing_edge>`                             | ``0.0``                                                                                    |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| :ref:`AlphaAntiAliasing<enum_BaseMaterial3D_AlphaAntiAliasing>`           | :ref:`alpha_antialiasing_mode<class_Label3D_property_alpha_antialiasing_mode>`                             | ``0``                                                                                      |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| :ref:`AlphaCutMode<enum_Label3D_AlphaCutMode>`                            | :ref:`alpha_cut<class_Label3D_property_alpha_cut>`                                                         | ``0``                                                                                      |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                                 | :ref:`alpha_hash_scale<class_Label3D_property_alpha_hash_scale>`                                           | ``1.0``                                                                                    |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                                 | :ref:`alpha_scissor_threshold<class_Label3D_property_alpha_scissor_threshold>`                             | ``0.5``                                                                                    |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| :ref:`AutowrapMode<enum_TextServer_AutowrapMode>`                         | :ref:`autowrap_mode<class_Label3D_property_autowrap_mode>`                                                 | ``0``                                                                                      |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| |bitfield|\[:ref:`LineBreakFlag<enum_TextServer_LineBreakFlag>`\]         | :ref:`autowrap_trim_flags<class_Label3D_property_autowrap_trim_flags>`                                     | ``192``                                                                                    |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| :ref:`BillboardMode<enum_BaseMaterial3D_BillboardMode>`                   | :ref:`billboard<class_Label3D_property_billboard>`                                                         | ``0``                                                                                      |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| :ref:`ShadowCastingSetting<enum_GeometryInstance3D_ShadowCastingSetting>` | cast_shadow                                                                                                | ``0`` (overrides :ref:`GeometryInstance3D<class_GeometryInstance3D_property_cast_shadow>`) |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                   | :ref:`double_sided<class_Label3D_property_double_sided>`                                                   | ``true``                                                                                   |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                   | :ref:`fixed_size<class_Label3D_property_fixed_size>`                                                       | ``false``                                                                                  |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| :ref:`Font<class_Font>`                                                   | :ref:`font<class_Label3D_property_font>`                                                                   |                                                                                            |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                                     | :ref:`font_size<class_Label3D_property_font_size>`                                                         | ``32``                                                                                     |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| :ref:`GIMode<enum_GeometryInstance3D_GIMode>`                             | gi_mode                                                                                                    | ``0`` (overrides :ref:`GeometryInstance3D<class_GeometryInstance3D_property_gi_mode>`)     |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| :ref:`HorizontalAlignment<enum_@GlobalScope_HorizontalAlignment>`         | :ref:`horizontal_alignment<class_Label3D_property_horizontal_alignment>`                                   | ``1``                                                                                      |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| |bitfield|\[:ref:`JustificationFlag<enum_TextServer_JustificationFlag>`\] | :ref:`justification_flags<class_Label3D_property_justification_flags>`                                     | ``163``                                                                                    |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                               | :ref:`language<class_Label3D_property_language>`                                                           | ``""``                                                                                     |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                                 | :ref:`line_spacing<class_Label3D_property_line_spacing>`                                                   | ``0.0``                                                                                    |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| :ref:`Color<class_Color>`                                                 | :ref:`modulate<class_Label3D_property_modulate>`                                                           | ``Color(1, 1, 1, 1)``                                                                      |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                   | :ref:`no_depth_test<class_Label3D_property_no_depth_test>`                                                 | ``false``                                                                                  |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`                                             | :ref:`offset<class_Label3D_property_offset>`                                                               | ``Vector2(0, 0)``                                                                          |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| :ref:`Color<class_Color>`                                                 | :ref:`outline_modulate<class_Label3D_property_outline_modulate>`                                           | ``Color(0, 0, 0, 1)``                                                                      |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                                     | :ref:`outline_render_priority<class_Label3D_property_outline_render_priority>`                             | ``-1``                                                                                     |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                                     | :ref:`outline_size<class_Label3D_property_outline_size>`                                                   | ``12``                                                                                     |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                                 | :ref:`pixel_size<class_Label3D_property_pixel_size>`                                                       | ``0.005``                                                                                  |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                                     | :ref:`render_priority<class_Label3D_property_render_priority>`                                             | ``0``                                                                                      |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                   | :ref:`shaded<class_Label3D_property_shaded>`                                                               | ``false``                                                                                  |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| :ref:`StructuredTextParser<enum_TextServer_StructuredTextParser>`         | :ref:`structured_text_bidi_override<class_Label3D_property_structured_text_bidi_override>`                 | ``0``                                                                                      |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`                                                 | :ref:`structured_text_bidi_override_options<class_Label3D_property_structured_text_bidi_override_options>` | ``[]``                                                                                     |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                               | :ref:`text<class_Label3D_property_text>`                                                                   | ``""``                                                                                     |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| :ref:`Direction<enum_TextServer_Direction>`                               | :ref:`text_direction<class_Label3D_property_text_direction>`                                               | ``0``                                                                                      |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| :ref:`TextureFilter<enum_BaseMaterial3D_TextureFilter>`                   | :ref:`texture_filter<class_Label3D_property_texture_filter>`                                               | ``3``                                                                                      |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                   | :ref:`uppercase<class_Label3D_property_uppercase>`                                                         | ``false``                                                                                  |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| :ref:`VerticalAlignment<enum_@GlobalScope_VerticalAlignment>`             | :ref:`vertical_alignment<class_Label3D_property_vertical_alignment>`                                       | ``1``                                                                                      |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                                 | :ref:`width<class_Label3D_property_width>`                                                                 | ``500.0``                                                                                  |
+---------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
```




## Methods




```text
+-----------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`TriangleMesh<class_TriangleMesh>` | :ref:`generate_triangle_mesh<class_Label3D_method_generate_triangle_mesh>`\ (\ ) |const|                                                           |
+-----------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                 | :ref:`get_draw_flag<class_Label3D_method_get_draw_flag>`\ (\ flag\: :ref:`DrawFlags<enum_Label3D_DrawFlags>`\ ) |const|                            |
+-----------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                  | :ref:`set_draw_flag<class_Label3D_method_set_draw_flag>`\ (\ flag\: :ref:`DrawFlags<enum_Label3D_DrawFlags>`, enabled\: :ref:`bool<class_bool>`\ ) |
+-----------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **DrawFlags**: `🔗`




If set, lights in the environment affect the label.




If set, text can be seen from the back as well. If not, the text is invisible when looking at it from behind.




Disables the depth test, so this object is drawn on top of all others. However, objects drawn after it in the draw order may cover it.




Label is scaled by depth so that it always appears the same size on screen.




Represents the size of the `DrawFlags` enum.


----



enum **AlphaCutMode**: `🔗`




This mode performs standard alpha blending. It can display translucent areas, but transparency sorting issues may be visible when multiple transparent materials are overlapping. [GeometryInstance3D.cast_shadow](class_geometryinstance3d.md) has no effect when this transparency mode is used; the **Label3D** will never cast shadows.




This mode only allows fully transparent or fully opaque pixels. Harsh edges will be visible unless some form of screen-space antialiasing is enabled (see [ProjectSettings.rendering/anti_aliasing/quality/screen_space_aa](class_projectsettings.md)). This mode is also known as *alpha testing* or *1-bit transparency*.

**Note:** This mode might have issues with anti-aliased fonts and outlines, try adjusting `alpha_scissor_threshold` or using MSDF font.

**Note:** When using text with overlapping glyphs (e.g., cursive scripts), this mode might have transparency sorting issues between the main text and the outline.




This mode draws fully opaque pixels in the depth prepass. This is slower than `ALPHA_CUT_DISABLED` or `ALPHA_CUT_DISCARD`, but it allows displaying translucent areas and smooth edges while using proper sorting.

**Note:** When using text with overlapping glyphs (e.g., cursive scripts), this mode might have transparency sorting issues between the main text and the outline.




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





- |void| **set_autowrap_mode**\ (\ value\: [AutowrapMode](class_textserver.md)\ )
- [AutowrapMode](class_textserver.md) **get_autowrap_mode**\ (\ )

If set to something other than [TextServer.AUTOWRAP_OFF](class_textserver.md), the text gets wrapped inside the node's bounding rectangle. If you resize the node, it will change its height automatically to show all the text.


----



|bitfield|\[[LineBreakFlag](class_textserver.md)\] **autowrap_trim_flags** = `192` `🔗`


- |void| **set_autowrap_trim_flags**\ (\ value\: |bitfield|\[[LineBreakFlag](class_textserver.md)\]\ )
- |bitfield|\[[LineBreakFlag](class_textserver.md)\] **get_autowrap_trim_flags**\ (\ )

Autowrap space trimming flags. See [TextServer.BREAK_TRIM_START_EDGE_SPACES](class_textserver.md) and [TextServer.BREAK_TRIM_END_EDGE_SPACES](class_textserver.md) for more info.


----





- |void| **set_billboard_mode**\ (\ value\: [BillboardMode](class_basematerial3d.md)\ )
- [BillboardMode](class_basematerial3d.md) **get_billboard_mode**\ (\ )

The billboard mode to use for the label.


----





- |void| **set_draw_flag**\ (\ flag\: `DrawFlags`, enabled\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_draw_flag**\ (\ flag\: `DrawFlags`\ ) |const|

If `true`, text can be seen from the back as well, if `false`, it is invisible when looking at it from behind.


----





- |void| **set_draw_flag**\ (\ flag\: `DrawFlags`, enabled\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_draw_flag**\ (\ flag\: `DrawFlags`\ ) |const|

If `true`, the label is rendered at the same size regardless of distance. The label's size on screen is the same as if the camera was `1.0` units away from the label's origin, regardless of the actual distance from the camera. The [Camera3D](class_camera3d.md)'s field of view (or [Camera3D.size](class_camera3d.md) when in orthogonal/frustum mode) still affects the size the label is drawn at.


----





- |void| **set_font**\ (\ value\: [Font](class_font.md)\ )
- [Font](class_font.md) **get_font**\ (\ )

Font configuration used to display text.


----





- |void| **set_font_size**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_font_size**\ (\ )

Font size of the **Label3D**'s text. To make the font look more detailed when up close, increase `font_size` while decreasing `pixel_size` at the same time.

Higher font sizes require more time to render new characters, which can cause stuttering during gameplay.


----





- |void| **set_horizontal_alignment**\ (\ value\: [HorizontalAlignment](class_@globalscope.md)\ )
- [HorizontalAlignment](class_@globalscope.md) **get_horizontal_alignment**\ (\ )

Controls the text's horizontal alignment. Supports left, center, right, and fill (also known as justify).


----



|bitfield|\[[JustificationFlag](class_textserver.md)\] **justification_flags** = `163` `🔗`


- |void| **set_justification_flags**\ (\ value\: |bitfield|\[[JustificationFlag](class_textserver.md)\]\ )
- |bitfield|\[[JustificationFlag](class_textserver.md)\] **get_justification_flags**\ (\ )

Line fill alignment rules.


----





- |void| **set_language**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_language**\ (\ )

Language code used for line-breaking and text shaping algorithms. If left empty, the current locale is used instead.


----





- |void| **set_line_spacing**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_line_spacing**\ (\ )

Additional vertical spacing between lines (in pixels), spacing is added to line descent. This value can be negative.


----





- |void| **set_modulate**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_modulate**\ (\ )

Text [Color](class_color.md) of the **Label3D**.


----





- |void| **set_draw_flag**\ (\ flag\: `DrawFlags`, enabled\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_draw_flag**\ (\ flag\: `DrawFlags`\ ) |const|

If `true`, depth testing is disabled and the object will be drawn in render order.


----





- |void| **set_offset**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_offset**\ (\ )

The text drawing offset (in pixels).


----





- |void| **set_outline_modulate**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_outline_modulate**\ (\ )

The tint of text outline.


----





- |void| **set_outline_render_priority**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_outline_render_priority**\ (\ )

Sets the render priority for the text outline. Higher priority objects will be sorted in front of lower priority objects.

**Note:** This only applies if `alpha_cut` is set to `ALPHA_CUT_DISABLED` (default value).

**Note:** This only applies to sorting of transparent objects. This will not impact how transparent objects are sorted relative to opaque objects. This is because opaque objects are not sorted, while transparent objects are sorted from back to front (subject to priority).


----





- |void| **set_outline_size**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_outline_size**\ (\ )

Text outline size.


----





- |void| **set_pixel_size**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_pixel_size**\ (\ )

The size of one pixel's width on the label to scale it in 3D. To make the font look more detailed when up close, increase `font_size` while decreasing `pixel_size` at the same time.


----





- |void| **set_render_priority**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_render_priority**\ (\ )

Sets the render priority for the text. Higher priority objects will be sorted in front of lower priority objects.

**Note:** This only applies if `alpha_cut` is set to `ALPHA_CUT_DISABLED` (default value).

**Note:** This only applies to sorting of transparent objects. This will not impact how transparent objects are sorted relative to opaque objects. This is because opaque objects are not sorted, while transparent objects are sorted from back to front (subject to priority).


----





- |void| **set_draw_flag**\ (\ flag\: `DrawFlags`, enabled\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_draw_flag**\ (\ flag\: `DrawFlags`\ ) |const|

If `true`, the [Light3D](class_light3d.md) in the [Environment](class_environment.md) has effects on the label.


----





- |void| **set_structured_text_bidi_override**\ (\ value\: [StructuredTextParser](class_textserver.md)\ )
- [StructuredTextParser](class_textserver.md) **get_structured_text_bidi_override**\ (\ )

Set BiDi algorithm override for the structured text.


----





- |void| **set_structured_text_bidi_override_options**\ (\ value\: [Array](class_array.md)\ )
- [Array](class_array.md) **get_structured_text_bidi_override_options**\ (\ )

Set additional options for BiDi override.


----





- |void| **set_text**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_text**\ (\ )

The text to display on screen.


----





- |void| **set_text_direction**\ (\ value\: [Direction](class_textserver.md)\ )
- [Direction](class_textserver.md) **get_text_direction**\ (\ )

Base text writing direction.


----





- |void| **set_texture_filter**\ (\ value\: [TextureFilter](class_basematerial3d.md)\ )
- [TextureFilter](class_basematerial3d.md) **get_texture_filter**\ (\ )

Filter flags for the texture.


----





- |void| **set_uppercase**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_uppercase**\ (\ )

If `true`, all the text displays as UPPERCASE.


----





- |void| **set_vertical_alignment**\ (\ value\: [VerticalAlignment](class_@globalscope.md)\ )
- [VerticalAlignment](class_@globalscope.md) **get_vertical_alignment**\ (\ )

Controls the text's vertical alignment. Supports top, center, and bottom.


----





- |void| **set_width**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_width**\ (\ )

Text width (in pixels), used for autowrap and fill alignment.


----



## Method Descriptions





Returns a [TriangleMesh](class_trianglemesh.md) with the label's vertices following its current configuration (such as its `pixel_size`).


----




Returns the value of the specified flag.


----



|void| **set_draw_flag**\ (\ flag\: `DrawFlags`, enabled\: [bool](class_bool.md)\ ) `🔗`

If `true`, the specified `flag` will be enabled.

Related: [UI hub](../../Topic%20Hubs/UI.md) · [Library index](../../INDEX.md) · [GeometryInstance3D](class_geometryinstance3d.md) · [VisualInstance3D](class_visualinstance3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [float](class_float.md) · [BaseMaterial3D](class_basematerial3d.md) · [TextServer](class_textserver.md) · [bool](class_bool.md) · [Font](class_font.md) · [int](class_int.md) · [@GlobalScope](class_@globalscope.md) · [String](class_string.md) · [Color](class_color.md) · [Vector2](class_vector2.md) · [Array](class_array.md) · [TriangleMesh](class_trianglemesh.md) · [ProjectSettings](class_projectsettings.md) · [Camera3D](class_camera3d.md) · [Light3D](class_light3d.md) · [Environment](class_environment.md) · [3D text](../tutorials/3d/3d_text.md)
