---
title: "Godot 4.7 - FontFile"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "data-and-assets"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_fontfile.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_fontfile.rst) · [Unmodified local source](../../Source%20Files/classes/class_fontfile.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# FontFile


**Inherits:** [Font](class_font.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Holds font source data and prerendered glyph cache, imported from a dynamic or a bitmap font.



## Description


**FontFile** contains a set of glyphs to represent Unicode characters imported from a font file, as well as a cache of rasterized glyphs, and a set of fallback [Font](class_font.md)\ s to use.

Use [FontVariation](class_fontvariation.md) to access specific OpenType variation of the font, create simulated bold / slanted version, and draw lines of text.

For more complex text processing, use [FontVariation](class_fontvariation.md) in conjunction with [TextLine](class_textline.md) or [TextParagraph](class_textparagraph.md).

Supported font formats:

- Dynamic font importer: TrueType (.ttf), TrueType collection (.ttc), OpenType (.otf), OpenType collection (.otc), WOFF (.woff), WOFF2 (.woff2), Type 1 (.pfb, .pfm).

- Bitmap font importer: AngelCode BMFont (.fnt, .font), text and binary (version 3) format variants.

- Monospace image font importer: All supported image formats.

**Note:** A character is a symbol that represents an item (letter, digit etc.) in an abstract way.

**Note:** A glyph is a bitmap or a shape used to draw one or more characters in a context-dependent manner. Glyph indices are bound to the specific font data source.

**Note:** If none of the font data sources contain glyphs for a character used in a string, the character in question will be replaced with a box displaying its hexadecimal code.




```gdscript
var f = load("res://BarlowCondensed-Bold.ttf")
$Label.add_theme_font_override("font", f)
$Label.add_theme_font_size_override("font_size", 64)
```


```csharp
var f = ResourceLoader.Load<FontFile>("res://BarlowCondensed-Bold.ttf");
GetNode("Label").AddThemeFontOverride("font", f);
GetNode("Label").AddThemeFontSizeOverride("font_size", 64);
```



## Tutorials


- [Runtime file loading and saving](../tutorials/io/runtime_file_loading_and_saving.md)



## Properties




```text
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                                         | :ref:`allow_system_fallback<class_FontFile_property_allow_system_fallback>`                           | ``true``              |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`FontAntialiasing<enum_TextServer_FontAntialiasing>`       | :ref:`antialiasing<class_FontFile_property_antialiasing>`                                             | ``1``                 |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`PackedByteArray<class_PackedByteArray>`                   | :ref:`data<class_FontFile_property_data>`                                                             | ``PackedByteArray()`` |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                                         | :ref:`disable_embedded_bitmaps<class_FontFile_property_disable_embedded_bitmaps>`                     | ``true``              |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`                                           | :ref:`fixed_size<class_FontFile_property_fixed_size>`                                                 | ``0``                 |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`FixedSizeScaleMode<enum_TextServer_FixedSizeScaleMode>`   | :ref:`fixed_size_scale_mode<class_FontFile_property_fixed_size_scale_mode>`                           | ``0``                 |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`String<class_String>`                                     | :ref:`font_name<class_FontFile_property_font_name>`                                                   | ``""``                |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`                                           | :ref:`font_stretch<class_FontFile_property_font_stretch>`                                             | ``100``               |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+-----------------------+
| |bitfield|\[:ref:`FontStyle<enum_TextServer_FontStyle>`\]       | :ref:`font_style<class_FontFile_property_font_style>`                                                 | ``0``                 |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`                                           | :ref:`font_weight<class_FontFile_property_font_weight>`                                               | ``400``               |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                                         | :ref:`force_autohinter<class_FontFile_property_force_autohinter>`                                     | ``false``             |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                                         | :ref:`generate_mipmaps<class_FontFile_property_generate_mipmaps>`                                     | ``false``             |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`Hinting<enum_TextServer_Hinting>`                         | :ref:`hinting<class_FontFile_property_hinting>`                                                       | ``1``                 |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                                         | :ref:`keep_rounding_remainders<class_FontFile_property_keep_rounding_remainders>`                     | ``true``              |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                                         | :ref:`modulate_color_glyphs<class_FontFile_property_modulate_color_glyphs>`                           | ``false``             |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`                                           | :ref:`msdf_pixel_range<class_FontFile_property_msdf_pixel_range>`                                     | ``16``                |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`                                           | :ref:`msdf_size<class_FontFile_property_msdf_size>`                                                   | ``48``                |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                                         | :ref:`multichannel_signed_distance_field<class_FontFile_property_multichannel_signed_distance_field>` | ``false``             |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`Dictionary<class_Dictionary>`                             | :ref:`opentype_feature_overrides<class_FontFile_property_opentype_feature_overrides>`                 | ``{}``                |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                                       | :ref:`oversampling<class_FontFile_property_oversampling>`                                             | ``0.0``               |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`String<class_String>`                                     | :ref:`style_name<class_FontFile_property_style_name>`                                                 | ``""``                |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`SubpixelPositioning<enum_TextServer_SubpixelPositioning>` | :ref:`subpixel_positioning<class_FontFile_property_subpixel_positioning>`                             | ``1``                 |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+-----------------------+
```




## Methods




```text
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`clear_cache<class_FontFile_method_clear_cache>`\ (\ )                                                                                                                                                                                               |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`clear_glyphs<class_FontFile_method_clear_glyphs>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`Vector2i<class_Vector2i>`\ )                                                                                                                |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`clear_kerning_map<class_FontFile_method_clear_kerning_map>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`int<class_int>`\ )                                                                                                                |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`clear_size_cache<class_FontFile_method_clear_size_cache>`\ (\ cache_index\: :ref:`int<class_int>`\ )                                                                                                                                                |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`clear_textures<class_FontFile_method_clear_textures>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`Vector2i<class_Vector2i>`\ )                                                                                                            |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                    | :ref:`get_cache_ascent<class_FontFile_method_get_cache_ascent>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`int<class_int>`\ ) |const|                                                                                                          |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                        | :ref:`get_cache_count<class_FontFile_method_get_cache_count>`\ (\ ) |const|                                                                                                                                                                               |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                    | :ref:`get_cache_descent<class_FontFile_method_get_cache_descent>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`int<class_int>`\ ) |const|                                                                                                        |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                    | :ref:`get_cache_scale<class_FontFile_method_get_cache_scale>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`int<class_int>`\ ) |const|                                                                                                            |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                    | :ref:`get_cache_underline_position<class_FontFile_method_get_cache_underline_position>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`int<class_int>`\ ) |const|                                                                                  |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                    | :ref:`get_cache_underline_thickness<class_FontFile_method_get_cache_underline_thickness>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`int<class_int>`\ ) |const|                                                                                |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                        | :ref:`get_char_from_glyph_index<class_FontFile_method_get_char_from_glyph_index>`\ (\ size\: :ref:`int<class_int>`, glyph_index\: :ref:`int<class_int>`\ ) |const|                                                                                        |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                    | :ref:`get_embolden<class_FontFile_method_get_embolden>`\ (\ cache_index\: :ref:`int<class_int>`\ ) |const|                                                                                                                                                |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                    | :ref:`get_extra_baseline_offset<class_FontFile_method_get_extra_baseline_offset>`\ (\ cache_index\: :ref:`int<class_int>`\ ) |const|                                                                                                                      |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                        | :ref:`get_extra_spacing<class_FontFile_method_get_extra_spacing>`\ (\ cache_index\: :ref:`int<class_int>`, spacing\: :ref:`SpacingType<enum_TextServer_SpacingType>`\ ) |const|                                                                           |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                        | :ref:`get_face_index<class_FontFile_method_get_face_index>`\ (\ cache_index\: :ref:`int<class_int>`\ ) |const|                                                                                                                                            |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`                                | :ref:`get_glyph_advance<class_FontFile_method_get_glyph_advance>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`int<class_int>`, glyph\: :ref:`int<class_int>`\ ) |const|                                                                         |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                        | :ref:`get_glyph_index<class_FontFile_method_get_glyph_index>`\ (\ size\: :ref:`int<class_int>`, char\: :ref:`int<class_int>`, variation_selector\: :ref:`int<class_int>`\ ) |const|                                                                       |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedInt32Array<class_PackedInt32Array>`              | :ref:`get_glyph_list<class_FontFile_method_get_glyph_list>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`Vector2i<class_Vector2i>`\ ) |const|                                                                                                    |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`                                | :ref:`get_glyph_offset<class_FontFile_method_get_glyph_offset>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`Vector2i<class_Vector2i>`, glyph\: :ref:`int<class_int>`\ ) |const|                                                                 |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`                                | :ref:`get_glyph_size<class_FontFile_method_get_glyph_size>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`Vector2i<class_Vector2i>`, glyph\: :ref:`int<class_int>`\ ) |const|                                                                     |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                        | :ref:`get_glyph_texture_idx<class_FontFile_method_get_glyph_texture_idx>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`Vector2i<class_Vector2i>`, glyph\: :ref:`int<class_int>`\ ) |const|                                                       |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Rect2<class_Rect2>`                                    | :ref:`get_glyph_uv_rect<class_FontFile_method_get_glyph_uv_rect>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`Vector2i<class_Vector2i>`, glyph\: :ref:`int<class_int>`\ ) |const|                                                               |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`                                | :ref:`get_kerning<class_FontFile_method_get_kerning>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`int<class_int>`, glyph_pair\: :ref:`Vector2i<class_Vector2i>`\ ) |const|                                                                      |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Vector2i<class_Vector2i>`\] | :ref:`get_kerning_list<class_FontFile_method_get_kerning_list>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`int<class_int>`\ ) |const|                                                                                                          |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                      | :ref:`get_language_support_override<class_FontFile_method_get_language_support_override>`\ (\ language\: :ref:`String<class_String>`\ ) |const|                                                                                                           |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedStringArray<class_PackedStringArray>`            | :ref:`get_language_support_overrides<class_FontFile_method_get_language_support_overrides>`\ (\ ) |const|                                                                                                                                                 |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                      | :ref:`get_script_support_override<class_FontFile_method_get_script_support_override>`\ (\ script\: :ref:`String<class_String>`\ ) |const|                                                                                                                 |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedStringArray<class_PackedStringArray>`            | :ref:`get_script_support_overrides<class_FontFile_method_get_script_support_overrides>`\ (\ ) |const|                                                                                                                                                     |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Vector2i<class_Vector2i>`\] | :ref:`get_size_cache_list<class_FontFile_method_get_size_cache_list>`\ (\ cache_index\: :ref:`int<class_int>`\ ) |const|                                                                                                                                  |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                        | :ref:`get_texture_count<class_FontFile_method_get_texture_count>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`Vector2i<class_Vector2i>`\ ) |const|                                                                                              |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Image<class_Image>`                                    | :ref:`get_texture_image<class_FontFile_method_get_texture_image>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`Vector2i<class_Vector2i>`, texture_index\: :ref:`int<class_int>`\ ) |const|                                                       |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedInt32Array<class_PackedInt32Array>`              | :ref:`get_texture_offsets<class_FontFile_method_get_texture_offsets>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`Vector2i<class_Vector2i>`, texture_index\: :ref:`int<class_int>`\ ) |const|                                                   |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform2D<class_Transform2D>`                        | :ref:`get_transform<class_FontFile_method_get_transform>`\ (\ cache_index\: :ref:`int<class_int>`\ ) |const|                                                                                                                                              |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Dictionary<class_Dictionary>`                          | :ref:`get_variation_coordinates<class_FontFile_method_get_variation_coordinates>`\ (\ cache_index\: :ref:`int<class_int>`\ ) |const|                                                                                                                      |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`                        | :ref:`load_bitmap_font<class_FontFile_method_load_bitmap_font>`\ (\ path\: :ref:`String<class_String>`\ )                                                                                                                                                 |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`                        | :ref:`load_dynamic_font<class_FontFile_method_load_dynamic_font>`\ (\ path\: :ref:`String<class_String>`\ )                                                                                                                                               |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`remove_cache<class_FontFile_method_remove_cache>`\ (\ cache_index\: :ref:`int<class_int>`\ )                                                                                                                                                        |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`remove_glyph<class_FontFile_method_remove_glyph>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`Vector2i<class_Vector2i>`, glyph\: :ref:`int<class_int>`\ )                                                                                 |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`remove_kerning<class_FontFile_method_remove_kerning>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`int<class_int>`, glyph_pair\: :ref:`Vector2i<class_Vector2i>`\ )                                                                        |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`remove_language_support_override<class_FontFile_method_remove_language_support_override>`\ (\ language\: :ref:`String<class_String>`\ )                                                                                                             |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`remove_script_support_override<class_FontFile_method_remove_script_support_override>`\ (\ script\: :ref:`String<class_String>`\ )                                                                                                                   |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`remove_size_cache<class_FontFile_method_remove_size_cache>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`Vector2i<class_Vector2i>`\ )                                                                                                      |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`remove_texture<class_FontFile_method_remove_texture>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`Vector2i<class_Vector2i>`, texture_index\: :ref:`int<class_int>`\ )                                                                     |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`render_glyph<class_FontFile_method_render_glyph>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`Vector2i<class_Vector2i>`, index\: :ref:`int<class_int>`\ )                                                                                 |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`render_range<class_FontFile_method_render_range>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`Vector2i<class_Vector2i>`, start\: :ref:`int<class_int>`, end\: :ref:`int<class_int>`\ )                                                    |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`set_cache_ascent<class_FontFile_method_set_cache_ascent>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`int<class_int>`, ascent\: :ref:`float<class_float>`\ )                                                                              |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`set_cache_descent<class_FontFile_method_set_cache_descent>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`int<class_int>`, descent\: :ref:`float<class_float>`\ )                                                                           |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`set_cache_scale<class_FontFile_method_set_cache_scale>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`int<class_int>`, scale\: :ref:`float<class_float>`\ )                                                                                 |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`set_cache_underline_position<class_FontFile_method_set_cache_underline_position>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`int<class_int>`, underline_position\: :ref:`float<class_float>`\ )                                          |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`set_cache_underline_thickness<class_FontFile_method_set_cache_underline_thickness>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`int<class_int>`, underline_thickness\: :ref:`float<class_float>`\ )                                       |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`set_embolden<class_FontFile_method_set_embolden>`\ (\ cache_index\: :ref:`int<class_int>`, strength\: :ref:`float<class_float>`\ )                                                                                                                  |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`set_extra_baseline_offset<class_FontFile_method_set_extra_baseline_offset>`\ (\ cache_index\: :ref:`int<class_int>`, baseline_offset\: :ref:`float<class_float>`\ )                                                                                 |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`set_extra_spacing<class_FontFile_method_set_extra_spacing>`\ (\ cache_index\: :ref:`int<class_int>`, spacing\: :ref:`SpacingType<enum_TextServer_SpacingType>`, value\: :ref:`int<class_int>`\ )                                                    |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`set_face_index<class_FontFile_method_set_face_index>`\ (\ cache_index\: :ref:`int<class_int>`, face_index\: :ref:`int<class_int>`\ )                                                                                                                |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`set_glyph_advance<class_FontFile_method_set_glyph_advance>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`int<class_int>`, glyph\: :ref:`int<class_int>`, advance\: :ref:`Vector2<class_Vector2>`\ )                                        |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`set_glyph_offset<class_FontFile_method_set_glyph_offset>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`Vector2i<class_Vector2i>`, glyph\: :ref:`int<class_int>`, offset\: :ref:`Vector2<class_Vector2>`\ )                                 |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`set_glyph_size<class_FontFile_method_set_glyph_size>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`Vector2i<class_Vector2i>`, glyph\: :ref:`int<class_int>`, gl_size\: :ref:`Vector2<class_Vector2>`\ )                                    |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`set_glyph_texture_idx<class_FontFile_method_set_glyph_texture_idx>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`Vector2i<class_Vector2i>`, glyph\: :ref:`int<class_int>`, texture_idx\: :ref:`int<class_int>`\ )                          |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`set_glyph_uv_rect<class_FontFile_method_set_glyph_uv_rect>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`Vector2i<class_Vector2i>`, glyph\: :ref:`int<class_int>`, uv_rect\: :ref:`Rect2<class_Rect2>`\ )                                  |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`set_kerning<class_FontFile_method_set_kerning>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`int<class_int>`, glyph_pair\: :ref:`Vector2i<class_Vector2i>`, kerning\: :ref:`Vector2<class_Vector2>`\ )                                     |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`set_language_support_override<class_FontFile_method_set_language_support_override>`\ (\ language\: :ref:`String<class_String>`, supported\: :ref:`bool<class_bool>`\ )                                                                              |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`set_script_support_override<class_FontFile_method_set_script_support_override>`\ (\ script\: :ref:`String<class_String>`, supported\: :ref:`bool<class_bool>`\ )                                                                                    |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`set_texture_image<class_FontFile_method_set_texture_image>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`Vector2i<class_Vector2i>`, texture_index\: :ref:`int<class_int>`, image\: :ref:`Image<class_Image>`\ )                            |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`set_texture_offsets<class_FontFile_method_set_texture_offsets>`\ (\ cache_index\: :ref:`int<class_int>`, size\: :ref:`Vector2i<class_Vector2i>`, texture_index\: :ref:`int<class_int>`, offset\: :ref:`PackedInt32Array<class_PackedInt32Array>`\ ) |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`set_transform<class_FontFile_method_set_transform>`\ (\ cache_index\: :ref:`int<class_int>`, transform\: :ref:`Transform2D<class_Transform2D>`\ )                                                                                                   |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`set_variation_coordinates<class_FontFile_method_set_variation_coordinates>`\ (\ cache_index\: :ref:`int<class_int>`, variation_coordinates\: :ref:`Dictionary<class_Dictionary>`\ )                                                                 |
+--------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_allow_system_fallback**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_allow_system_fallback**\ (\ )

If set to `true`, system fonts can be automatically used as fallbacks.


----





- |void| **set_antialiasing**\ (\ value\: [FontAntialiasing](class_textserver.md)\ )
- [FontAntialiasing](class_textserver.md) **get_antialiasing**\ (\ )

Font anti-aliasing mode.


----





- |void| **set_data**\ (\ value\: [PackedByteArray](class_packedbytearray.md)\ )
- [PackedByteArray](class_packedbytearray.md) **get_data**\ (\ )

Contents of the dynamic font source file.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedByteArray](class_packedbytearray.md) for more details.


----





- |void| **set_disable_embedded_bitmaps**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_disable_embedded_bitmaps**\ (\ )

If set to `true`, embedded font bitmap loading is disabled (bitmap-only and color fonts ignore this property).


----





- |void| **set_fixed_size**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_fixed_size**\ (\ )

Font size, used only for the bitmap fonts.


----





- |void| **set_fixed_size_scale_mode**\ (\ value\: [FixedSizeScaleMode](class_textserver.md)\ )
- [FixedSizeScaleMode](class_textserver.md) **get_fixed_size_scale_mode**\ (\ )

Scaling mode, used only for the bitmap fonts with `fixed_size` greater than zero.


----





- |void| **set_font_name**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_font_name**\ (\ )

Font family name.


----





- |void| **set_font_stretch**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_font_stretch**\ (\ )

Font stretch amount, compared to a normal width. A percentage value between `50%` and `200%`.


----



|bitfield|\[[FontStyle](class_textserver.md)\] **font_style** = `0` `🔗`


- |void| **set_font_style**\ (\ value\: |bitfield|\[[FontStyle](class_textserver.md)\]\ )
- |bitfield|\[[FontStyle](class_textserver.md)\] **get_font_style**\ (\ )

Font style flags.


----





- |void| **set_font_weight**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_font_weight**\ (\ )

Weight (boldness) of the font. A value in the `100...999` range, normal font weight is `400`, bold font weight is `700`.


----





- |void| **set_force_autohinter**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_force_autohinter**\ (\ )

If set to `true`, auto-hinting is supported and preferred over font built-in hinting. Used by dynamic fonts only (MSDF fonts don't support hinting).


----





- |void| **set_generate_mipmaps**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_generate_mipmaps**\ (\ )

If set to `true`, generate mipmaps for the font textures.


----





- |void| **set_hinting**\ (\ value\: [Hinting](class_textserver.md)\ )
- [Hinting](class_textserver.md) **get_hinting**\ (\ )

Font hinting mode. Used by dynamic fonts only.


----





- |void| **set_keep_rounding_remainders**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_keep_rounding_remainders**\ (\ )

If set to `true`, when aligning glyphs to the pixel boundaries rounding remainders are accumulated to ensure more uniform glyph distribution. This setting has no effect if subpixel positioning is enabled.


----





- |void| **set_modulate_color_glyphs**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_modulate_color_glyphs**\ (\ )

If set to `true`, color modulation is applied when drawing colored glyphs, otherwise it's applied to the monochrome glyphs only.


----





- |void| **set_msdf_pixel_range**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_msdf_pixel_range**\ (\ )

The width of the range around the shape between the minimum and maximum representable signed distance. If using font outlines, `msdf_pixel_range` must be set to at least *twice* the size of the largest font outline. The default `msdf_pixel_range` value of `16` allows outline sizes up to `8` to look correct.


----





- |void| **set_msdf_size**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_msdf_size**\ (\ )

Source font size used to generate MSDF textures. Higher values allow for more precision, but are slower to render and require more memory. Only increase this value if you notice a visible lack of precision in glyph rendering.


----





- |void| **set_multichannel_signed_distance_field**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_multichannel_signed_distance_field**\ (\ )

If set to `true`, glyphs of all sizes are rendered using single multichannel signed distance field (MSDF) generated from the dynamic font vector data. Since this approach does not rely on rasterizing the font every time its size changes, this allows for resizing the font in real-time without any performance penalty. Text will also not look grainy for [Control](class_control.md)\ s that are scaled down (or for [Label3D](class_label3d.md)\ s viewed from a long distance). As a downside, font hinting is not available with MSDF. The lack of font hinting may result in less crisp and less readable fonts at small sizes.

**Note:** If using font outlines, `msdf_pixel_range` must be set to at least *twice* the size of the largest font outline.

**Note:** MSDF font rendering does not render glyphs with overlapping shapes correctly. Overlapping shapes are not valid per the OpenType standard, but are still commonly found in many font files, especially those converted by Google Fonts. To avoid issues with overlapping glyphs, consider downloading the font file directly from the type foundry instead of relying on Google Fonts.


----





- |void| **set_opentype_feature_overrides**\ (\ value\: [Dictionary](class_dictionary.md)\ )
- [Dictionary](class_dictionary.md) **get_opentype_feature_overrides**\ (\ )

Font OpenType feature set override.


----





- |void| **set_oversampling**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_oversampling**\ (\ )

If set to a positive value, overrides the oversampling factor of the viewport this font is used in. See [Viewport.oversampling](class_viewport.md). This value doesn't override the `oversampling` parameter of `draw_*` methods.


----





- |void| **set_font_style_name**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_font_style_name**\ (\ )

Font style name.


----





- |void| **set_subpixel_positioning**\ (\ value\: [SubpixelPositioning](class_textserver.md)\ )
- [SubpixelPositioning](class_textserver.md) **get_subpixel_positioning**\ (\ )

Font glyph subpixel positioning mode. Subpixel positioning provides shaper text and better kerning for smaller font sizes, at the cost of higher memory usage and lower font rasterization speed. Use [TextServer.SUBPIXEL_POSITIONING_AUTO](class_textserver.md) to automatically enable it based on the font size.


----



## Method Descriptions




|void| **clear_cache**\ (\ ) `🔗`

Removes all font cache entries.


----



|void| **clear_glyphs**\ (\ cache_index\: [int](class_int.md), size\: [Vector2i](class_vector2i.md)\ ) `🔗`

Removes all rendered glyph information from the cache entry.

**Note:** This function will not remove textures associated with the glyphs, use `remove_texture()` to remove them manually.


----



|void| **clear_kerning_map**\ (\ cache_index\: [int](class_int.md), size\: [int](class_int.md)\ ) `🔗`

Removes all kerning overrides.


----



|void| **clear_size_cache**\ (\ cache_index\: [int](class_int.md)\ ) `🔗`

Removes all font sizes from the cache entry.


----



|void| **clear_textures**\ (\ cache_index\: [int](class_int.md), size\: [Vector2i](class_vector2i.md)\ ) `🔗`

Removes all textures from font cache entry.

**Note:** This function will not remove glyphs associated with the texture, use `remove_glyph()` to remove them manually.


----




Returns the font ascent (number of pixels above the baseline).


----




Returns number of the font cache entries.


----




Returns the font descent (number of pixels below the baseline).


----




Returns scaling factor of the color bitmap font.


----




Returns pixel offset of the underline below the baseline.


----




Returns thickness of the underline in pixels.


----




Returns character code associated with `glyph_index`, or `0` if `glyph_index` is invalid. See `get_glyph_index()`.


----




Returns embolden strength, if is not equal to zero, emboldens the font outlines. Negative values reduce the outline thickness.


----




Returns extra baseline offset (as a fraction of font height).


----




Returns spacing for `spacing` in pixels (not relative to the font size).


----




Returns an active face index in the TrueType / OpenType collection.


----




Returns glyph advance (offset of the next glyph).

**Note:** Advance for glyphs outlines is the same as the base glyph advance and is not saved.


----




Returns the glyph index of a `char`, optionally modified by the `variation_selector`.


----




Returns list of rendered glyphs in the cache entry.


----




Returns glyph offset from the baseline.


----




Returns glyph size.


----




Returns index of the cache texture containing the glyph.


----




Returns rectangle in the cache texture containing the glyph.


----




Returns kerning for the pair of glyphs.


----




Returns list of the kerning overrides.


----




Returns `true` if support override is enabled for the `language`.


----




Returns list of language support overrides.


----




Returns `true` if support override is enabled for the `script`.


----




Returns list of script support overrides.


----




Returns list of the font sizes in the cache. Each size is [Vector2i](class_vector2i.md) with font size and outline size.


----




Returns number of textures used by font cache entry.


----




Returns a copy of the font cache texture image.


----




Returns a copy of the array containing glyph packing data.


----




Returns 2D transform, applied to the font outlines, can be used for slanting, flipping and rotating glyphs.


----




Returns variation coordinates for the specified font cache entry. See [Font.get_supported_variation_list()](class_font.md) for more info.


----




Loads an AngelCode BMFont (.fnt, .font) bitmap font from file `path`.

**Warning:** This method should only be used in the editor or in cases when you need to load external fonts at run-time, such as fonts located at the `user://` directory.


----




Loads a TrueType (.ttf), OpenType (.otf), WOFF (.woff), WOFF2 (.woff2) or Type 1 (.pfb, .pfm) dynamic font from file `path`.

**Warning:** This method should only be used in the editor or in cases when you need to load external fonts at run-time, such as fonts located at the `user://` directory.


----



|void| **remove_cache**\ (\ cache_index\: [int](class_int.md)\ ) `🔗`

Removes specified font cache entry.


----



|void| **remove_glyph**\ (\ cache_index\: [int](class_int.md), size\: [Vector2i](class_vector2i.md), glyph\: [int](class_int.md)\ ) `🔗`

Removes specified rendered glyph information from the cache entry.

**Note:** This function will not remove textures associated with the glyphs, use `remove_texture()` to remove them manually.


----



|void| **remove_kerning**\ (\ cache_index\: [int](class_int.md), size\: [int](class_int.md), glyph_pair\: [Vector2i](class_vector2i.md)\ ) `🔗`

Removes kerning override for the pair of glyphs.


----



|void| **remove_language_support_override**\ (\ language\: [String](class_string.md)\ ) `🔗`

Remove language support override.


----



|void| **remove_script_support_override**\ (\ script\: [String](class_string.md)\ ) `🔗`

Removes script support override.


----



|void| **remove_size_cache**\ (\ cache_index\: [int](class_int.md), size\: [Vector2i](class_vector2i.md)\ ) `🔗`

Removes specified font size from the cache entry.


----



|void| **remove_texture**\ (\ cache_index\: [int](class_int.md), size\: [Vector2i](class_vector2i.md), texture_index\: [int](class_int.md)\ ) `🔗`

Removes specified texture from the cache entry.

**Note:** This function will not remove glyphs associated with the texture. Remove them manually using `remove_glyph()`.


----



|void| **render_glyph**\ (\ cache_index\: [int](class_int.md), size\: [Vector2i](class_vector2i.md), index\: [int](class_int.md)\ ) `🔗`

Renders specified glyph to the font cache texture.


----



|void| **render_range**\ (\ cache_index\: [int](class_int.md), size\: [Vector2i](class_vector2i.md), start\: [int](class_int.md), end\: [int](class_int.md)\ ) `🔗`

Renders the range of characters to the font cache texture.


----



|void| **set_cache_ascent**\ (\ cache_index\: [int](class_int.md), size\: [int](class_int.md), ascent\: [float](class_float.md)\ ) `🔗`

Sets the font ascent (number of pixels above the baseline).


----



|void| **set_cache_descent**\ (\ cache_index\: [int](class_int.md), size\: [int](class_int.md), descent\: [float](class_float.md)\ ) `🔗`

Sets the font descent (number of pixels below the baseline).


----



|void| **set_cache_scale**\ (\ cache_index\: [int](class_int.md), size\: [int](class_int.md), scale\: [float](class_float.md)\ ) `🔗`

Sets scaling factor of the color bitmap font.


----



|void| **set_cache_underline_position**\ (\ cache_index\: [int](class_int.md), size\: [int](class_int.md), underline_position\: [float](class_float.md)\ ) `🔗`

Sets pixel offset of the underline below the baseline.


----



|void| **set_cache_underline_thickness**\ (\ cache_index\: [int](class_int.md), size\: [int](class_int.md), underline_thickness\: [float](class_float.md)\ ) `🔗`

Sets thickness of the underline in pixels.


----



|void| **set_embolden**\ (\ cache_index\: [int](class_int.md), strength\: [float](class_float.md)\ ) `🔗`

Sets embolden strength, if is not equal to zero, emboldens the font outlines. Negative values reduce the outline thickness.


----



|void| **set_extra_baseline_offset**\ (\ cache_index\: [int](class_int.md), baseline_offset\: [float](class_float.md)\ ) `🔗`

Sets extra baseline offset (as a fraction of font height).


----



|void| **set_extra_spacing**\ (\ cache_index\: [int](class_int.md), spacing\: [SpacingType](class_textserver.md), value\: [int](class_int.md)\ ) `🔗`

Sets the spacing for `spacing` to `value` in pixels (not relative to the font size).


----



|void| **set_face_index**\ (\ cache_index\: [int](class_int.md), face_index\: [int](class_int.md)\ ) `🔗`

Sets an active face index in the TrueType / OpenType collection.


----



|void| **set_glyph_advance**\ (\ cache_index\: [int](class_int.md), size\: [int](class_int.md), glyph\: [int](class_int.md), advance\: [Vector2](class_vector2.md)\ ) `🔗`

Sets glyph advance (offset of the next glyph).

**Note:** Advance for glyphs outlines is the same as the base glyph advance and is not saved.


----



|void| **set_glyph_offset**\ (\ cache_index\: [int](class_int.md), size\: [Vector2i](class_vector2i.md), glyph\: [int](class_int.md), offset\: [Vector2](class_vector2.md)\ ) `🔗`

Sets glyph offset from the baseline.


----



|void| **set_glyph_size**\ (\ cache_index\: [int](class_int.md), size\: [Vector2i](class_vector2i.md), glyph\: [int](class_int.md), gl_size\: [Vector2](class_vector2.md)\ ) `🔗`

Sets glyph size.


----



|void| **set_glyph_texture_idx**\ (\ cache_index\: [int](class_int.md), size\: [Vector2i](class_vector2i.md), glyph\: [int](class_int.md), texture_idx\: [int](class_int.md)\ ) `🔗`

Sets index of the cache texture containing the glyph.


----



|void| **set_glyph_uv_rect**\ (\ cache_index\: [int](class_int.md), size\: [Vector2i](class_vector2i.md), glyph\: [int](class_int.md), uv_rect\: [Rect2](class_rect2.md)\ ) `🔗`

Sets rectangle in the cache texture containing the glyph.


----



|void| **set_kerning**\ (\ cache_index\: [int](class_int.md), size\: [int](class_int.md), glyph_pair\: [Vector2i](class_vector2i.md), kerning\: [Vector2](class_vector2.md)\ ) `🔗`

Sets kerning for the pair of glyphs.


----



|void| **set_language_support_override**\ (\ language\: [String](class_string.md), supported\: [bool](class_bool.md)\ ) `🔗`

Adds override for [Font.is_language_supported()](class_font.md).


----



|void| **set_script_support_override**\ (\ script\: [String](class_string.md), supported\: [bool](class_bool.md)\ ) `🔗`

Adds override for [Font.is_script_supported()](class_font.md).


----



|void| **set_texture_image**\ (\ cache_index\: [int](class_int.md), size\: [Vector2i](class_vector2i.md), texture_index\: [int](class_int.md), image\: [Image](class_image.md)\ ) `🔗`

Sets font cache texture image.


----



|void| **set_texture_offsets**\ (\ cache_index\: [int](class_int.md), size\: [Vector2i](class_vector2i.md), texture_index\: [int](class_int.md), offset\: [PackedInt32Array](class_packedint32array.md)\ ) `🔗`

Sets array containing glyph packing data.


----



|void| **set_transform**\ (\ cache_index\: [int](class_int.md), transform\: [Transform2D](class_transform2d.md)\ ) `🔗`

Sets 2D transform, applied to the font outlines, can be used for slanting, flipping, and rotating glyphs.


----



|void| **set_variation_coordinates**\ (\ cache_index\: [int](class_int.md), variation_coordinates\: [Dictionary](class_dictionary.md)\ ) `🔗`

Sets variation coordinates for the specified font cache entry. See [Font.get_supported_variation_list()](class_font.md) for more info.

Related: [Data and Assets hub](../../Topic%20Hubs/Data%20and%20Assets.md) · [Library index](../../INDEX.md) · [Font](class_font.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [FontVariation](class_fontvariation.md) · [TextLine](class_textline.md) · [TextParagraph](class_textparagraph.md) · [bool](class_bool.md) · [TextServer](class_textserver.md) · [PackedByteArray](class_packedbytearray.md) · [int](class_int.md) · [String](class_string.md) · [Dictionary](class_dictionary.md) · [float](class_float.md) · [Vector2i](class_vector2i.md) · [Vector2](class_vector2.md) · [PackedInt32Array](class_packedint32array.md) · [Rect2](class_rect2.md) · [Array](class_array.md) · [PackedStringArray](class_packedstringarray.md) · [Image](class_image.md) · [Transform2D](class_transform2d.md) · [@GlobalScope](class_@globalscope.md) · [Control](class_control.md)
