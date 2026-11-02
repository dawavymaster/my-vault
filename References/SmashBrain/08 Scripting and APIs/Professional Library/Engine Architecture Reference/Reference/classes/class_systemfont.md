---
title: "Godot 4.7 - SystemFont"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_systemfont.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_systemfont.rst) · [Unmodified local source](../../Source%20Files/classes/class_systemfont.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# SystemFont


**Inherits:** [Font](class_font.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A font loaded from a system font. Falls back to a default theme font if not implemented on the host OS.



## Description


**SystemFont** loads a font from a system font with the first matching name from `font_names`.

It will attempt to match font style, but it's not guaranteed.

The returned font might be part of a font collection or be a variable font with OpenType "weight", "width" and/or "italic" features set.

You can create [FontVariation](class_fontvariation.md) of the system font for precise control over its features.

**Note:** This class is implemented on iOS, Linux, macOS and Windows, on other platforms it will fallback to default theme font.



## Properties




```text
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`bool<class_bool>`                                         | :ref:`allow_system_fallback<class_SystemFont_property_allow_system_fallback>`                           | ``true``                |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`FontAntialiasing<enum_TextServer_FontAntialiasing>`       | :ref:`antialiasing<class_SystemFont_property_antialiasing>`                                             | ``1``                   |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`bool<class_bool>`                                         | :ref:`disable_embedded_bitmaps<class_SystemFont_property_disable_embedded_bitmaps>`                     | ``true``                |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`bool<class_bool>`                                         | :ref:`font_italic<class_SystemFont_property_font_italic>`                                               | ``false``               |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`PackedStringArray<class_PackedStringArray>`               | :ref:`font_names<class_SystemFont_property_font_names>`                                                 | ``PackedStringArray()`` |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`int<class_int>`                                           | :ref:`font_stretch<class_SystemFont_property_font_stretch>`                                             | ``100``                 |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`int<class_int>`                                           | :ref:`font_weight<class_SystemFont_property_font_weight>`                                               | ``400``                 |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`bool<class_bool>`                                         | :ref:`force_autohinter<class_SystemFont_property_force_autohinter>`                                     | ``false``               |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`bool<class_bool>`                                         | :ref:`generate_mipmaps<class_SystemFont_property_generate_mipmaps>`                                     | ``false``               |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Hinting<enum_TextServer_Hinting>`                         | :ref:`hinting<class_SystemFont_property_hinting>`                                                       | ``1``                   |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`bool<class_bool>`                                         | :ref:`keep_rounding_remainders<class_SystemFont_property_keep_rounding_remainders>`                     | ``true``                |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`bool<class_bool>`                                         | :ref:`modulate_color_glyphs<class_SystemFont_property_modulate_color_glyphs>`                           | ``false``               |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`int<class_int>`                                           | :ref:`msdf_pixel_range<class_SystemFont_property_msdf_pixel_range>`                                     | ``16``                  |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`int<class_int>`                                           | :ref:`msdf_size<class_SystemFont_property_msdf_size>`                                                   | ``48``                  |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`bool<class_bool>`                                         | :ref:`multichannel_signed_distance_field<class_SystemFont_property_multichannel_signed_distance_field>` | ``false``               |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                       | :ref:`oversampling<class_SystemFont_property_oversampling>`                                             | ``0.0``                 |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`SubpixelPositioning<enum_TextServer_SubpixelPositioning>` | :ref:`subpixel_positioning<class_SystemFont_property_subpixel_positioning>`                             | ``1``                   |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------+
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





- |void| **set_disable_embedded_bitmaps**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_disable_embedded_bitmaps**\ (\ )

If set to `true`, embedded font bitmap loading is disabled (bitmap-only and color fonts ignore this property).


----





- |void| **set_font_italic**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_font_italic**\ (\ )

If set to `true`, italic or oblique font is preferred.


----





- |void| **set_font_names**\ (\ value\: [PackedStringArray](class_packedstringarray.md)\ )
- [PackedStringArray](class_packedstringarray.md) **get_font_names**\ (\ )

Array of font family names to search, first matching font found is used.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedStringArray](class_packedstringarray.md) for more details.


----





- |void| **set_font_stretch**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_font_stretch**\ (\ )

Preferred font stretch amount, compared to a normal width. A percentage value between `50%` and `200%`.


----





- |void| **set_font_weight**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_font_weight**\ (\ )

Preferred weight (boldness) of the font. A value in the `100...999` range, normal font weight is `400`, bold font weight is `700`.


----





- |void| **set_force_autohinter**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_force_autohinter**\ (\ )

If set to `true`, auto-hinting is supported and preferred over font built-in hinting.


----





- |void| **set_generate_mipmaps**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_generate_mipmaps**\ (\ )

If set to `true`, generate mipmaps for the font textures.


----





- |void| **set_hinting**\ (\ value\: [Hinting](class_textserver.md)\ )
- [Hinting](class_textserver.md) **get_hinting**\ (\ )

Font hinting mode.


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

If set to `true`, glyphs of all sizes are rendered using single multichannel signed distance field generated from the dynamic font vector data.


----





- |void| **set_oversampling**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_oversampling**\ (\ )

If set to a positive value, overrides the oversampling factor of the viewport this font is used in. See [Viewport.oversampling](class_viewport.md). This value doesn't override the `oversampling` parameter of `draw_*` methods.


----





- |void| **set_subpixel_positioning**\ (\ value\: [SubpixelPositioning](class_textserver.md)\ )
- [SubpixelPositioning](class_textserver.md) **get_subpixel_positioning**\ (\ )

Font glyph subpixel positioning mode. Subpixel positioning provides shaper text and better kerning for smaller font sizes, at the cost of memory usage and font rasterization speed. Use [TextServer.SUBPIXEL_POSITIONING_AUTO](class_textserver.md) to automatically enable it based on the font size.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Font](class_font.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [FontVariation](class_fontvariation.md) · [bool](class_bool.md) · [TextServer](class_textserver.md) · [PackedStringArray](class_packedstringarray.md) · [int](class_int.md) · [float](class_float.md) · [Viewport](class_viewport.md)
