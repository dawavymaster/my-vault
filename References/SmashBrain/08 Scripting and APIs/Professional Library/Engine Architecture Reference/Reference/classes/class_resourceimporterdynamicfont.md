---
title: "Godot 4.7 - ResourceImporterDynamicFont"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "data-and-assets"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_resourceimporterdynamicfont.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_resourceimporterdynamicfont.rst) · [Unmodified local source](../../Source%20Files/classes/class_resourceimporterdynamicfont.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ResourceImporterDynamicFont


**Inherits:** [ResourceImporter](class_resourceimporter.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Imports a TTF, TTC, OTF, OTC, WOFF or WOFF2 font file for font rendering that adapts to any size.



## Description


Unlike bitmap fonts, dynamic fonts can be resized to any size and still look crisp. Dynamic fonts also optionally support MSDF font rendering, which allows for run-time scale changes with no re-rasterization cost.

While WOFF and especially WOFF2 tend to result in smaller file sizes, there is no universally "better" font format. In most situations, it's recommended to use the font format that was shipped on the font developer's website.

See also [ResourceImporterBMFont](https://docs.godotengine.org/en/4.7/classes/class_resourceimporterbmfont.html) and [ResourceImporterImageFont](class_resourceimporterimagefont.md).



## Tutorials


- `Dynamic fonts - Using fonts <../tutorials/ui/gui_using_fonts.html#dynamic-fonts>`__



## Properties




```text
+-------------------------------------+--------------------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`             | :ref:`allow_system_fallback<class_ResourceImporterDynamicFont_property_allow_system_fallback>`                           | ``true``  |
+-------------------------------------+--------------------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`               | :ref:`antialiasing<class_ResourceImporterDynamicFont_property_antialiasing>`                                             | ``1``     |
+-------------------------------------+--------------------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`             | :ref:`compress<class_ResourceImporterDynamicFont_property_compress>`                                                     | ``true``  |
+-------------------------------------+--------------------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`             | :ref:`disable_embedded_bitmaps<class_ResourceImporterDynamicFont_property_disable_embedded_bitmaps>`                     | ``true``  |
+-------------------------------------+--------------------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`Array<class_Array>`           | :ref:`fallbacks<class_ResourceImporterDynamicFont_property_fallbacks>`                                                   | ``[]``    |
+-------------------------------------+--------------------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`             | :ref:`force_autohinter<class_ResourceImporterDynamicFont_property_force_autohinter>`                                     | ``false`` |
+-------------------------------------+--------------------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`             | :ref:`generate_mipmaps<class_ResourceImporterDynamicFont_property_generate_mipmaps>`                                     | ``false`` |
+-------------------------------------+--------------------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`               | :ref:`hinting<class_ResourceImporterDynamicFont_property_hinting>`                                                       | ``3``     |
+-------------------------------------+--------------------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`             | :ref:`keep_rounding_remainders<class_ResourceImporterDynamicFont_property_keep_rounding_remainders>`                     | ``true``  |
+-------------------------------------+--------------------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`Dictionary<class_Dictionary>` | :ref:`language_support<class_ResourceImporterDynamicFont_property_language_support>`                                     | ``{}``    |
+-------------------------------------+--------------------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`             | :ref:`modulate_color_glyphs<class_ResourceImporterDynamicFont_property_modulate_color_glyphs>`                           | ``false`` |
+-------------------------------------+--------------------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`               | :ref:`msdf_pixel_range<class_ResourceImporterDynamicFont_property_msdf_pixel_range>`                                     | ``8``     |
+-------------------------------------+--------------------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`               | :ref:`msdf_size<class_ResourceImporterDynamicFont_property_msdf_size>`                                                   | ``48``    |
+-------------------------------------+--------------------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`             | :ref:`multichannel_signed_distance_field<class_ResourceImporterDynamicFont_property_multichannel_signed_distance_field>` | ``false`` |
+-------------------------------------+--------------------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`Dictionary<class_Dictionary>` | :ref:`opentype_features<class_ResourceImporterDynamicFont_property_opentype_features>`                                   | ``{}``    |
+-------------------------------------+--------------------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`           | :ref:`oversampling<class_ResourceImporterDynamicFont_property_oversampling>`                                             | ``0.0``   |
+-------------------------------------+--------------------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`Array<class_Array>`           | :ref:`preload<class_ResourceImporterDynamicFont_property_preload>`                                                       | ``[]``    |
+-------------------------------------+--------------------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`Dictionary<class_Dictionary>` | :ref:`script_support<class_ResourceImporterDynamicFont_property_script_support>`                                         | ``{}``    |
+-------------------------------------+--------------------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`               | :ref:`subpixel_positioning<class_ResourceImporterDynamicFont_property_subpixel_positioning>`                             | ``4``     |
+-------------------------------------+--------------------------------------------------------------------------------------------------------------------------+-----------+
```



----



## Property Descriptions





If `true`, automatically use system fonts as a fallback if a glyph isn't found in this dynamic font. This makes supporting CJK characters or emoji more straightforward, as you don't need to include a CJK/emoji font in your project. See also `fallbacks`.

**Note:** The appearance of system fonts varies across platforms. Loading system fonts is only supported on Windows, macOS, Linux, Android and iOS.


----




The font antialiasing method to use.

**Disabled:** Most suited for pixel art fonts, although you do not *have* to change the antialiasing from the default **Grayscale** if the font file was well-created and the font is used at an integer multiple of its intended size. If pixel art fonts have a bad appearance at their intended size, try setting `subpixel_positioning` to **Disabled** instead.

**Grayscale:** Use grayscale antialiasing. This is the approach used by the operating system on macOS, Android and iOS.

**LCD Subpixel:** Use antialiasing with subpixel patterns to make fonts sharper on LCD displays. This is the approach used by the operating system on Windows and most Linux distributions. The downside is that this can introduce "fringing" on edges, especially on display technologies that don't use standard RGB subpixels (such as OLED displays). The LCD subpixel layout is globally controlled by [ProjectSettings.gui/theme/lcd_subpixel_layout](class_projectsettings.md), which also allows falling back to grayscale antialiasing.


----




If `true`, uses lossless compression for the resulting font.


----




If set to `true`, embedded font bitmap loading is disabled (bitmap-only and color fonts ignore this property).


----




List of font fallbacks to use if a glyph isn't found in this dynamic font. Fonts at the beginning of the array are attempted first, but fallback fonts that don't support the glyph's language and script are attempted last (see `language_support` and `script_support`). See also `allow_system_fallback`.


----




If `true`, forces generation of hinting data for the font using [FreeType](https://freetype.org/)'s autohinter. This will make `hinting` effective with fonts that don't include hinting data.


----




If `true`, this font will have mipmaps generated. This prevents text from looking grainy when a [Control](class_control.md) is scaled down, or when a [Label3D](class_label3d.md) is viewed from a long distance (if [Label3D.texture_filter](class_label3d.md) is set to a mode that displays mipmaps).

Enabling `generate_mipmaps` increases font generation time and memory usage. Only enable this setting if you actually need it.


----




The hinting mode to use. This controls how aggressively glyph edges should be snapped to pixels when rasterizing the font. Depending on personal preference, you may prefer using one hinting mode over the other. Hinting modes other than **None** are only effective if the font contains hinting data (see `force_autohinter`).

**None:** Smoothest appearance, which can make the font look blurry at small sizes.

**Light:** Sharp result by snapping glyph edges to pixels on the Y axis only.

**Normal:** Sharpest by snapping glyph edges to pixels on both X and Y axes.

**Light (Except Pixel Fonts):** **Disabled** for pixel style fonts (each glyph's contours contain only straight horizontal and vertical lines), **Light** for other fonts.

**Normal (Except Pixel Fonts):** **Disabled** for pixel style fonts (each glyph's contours contain only straight horizontal and vertical lines), **Normal** for other fonts.


----




If set to `true`, when aligning glyphs to the pixel boundaries rounding remainders are accumulated to ensure more uniform glyph distribution. This setting has no effect if subpixel positioning is enabled.


----




Override the list of languages supported by this font. If left empty, this is supplied by the font metadata. There is usually no need to change this. See also `script_support`.


----




If set to `true`, color modulation is applied when drawing colored glyphs, otherwise it's applied to the monochrome glyphs only.


----




The width of the range around the shape between the minimum and maximum representable signed distance. If using font outlines, `msdf_pixel_range` must be set to at least *twice* the size of the largest font outline. The default `msdf_pixel_range` value of `8` allows outline sizes up to `4` to look correct.


----




Source font size used to generate MSDF textures. Higher values allow for more precision, but are slower to render and require more memory. Only increase this value if you notice a visible lack of precision in glyph rendering. Only effective if `multichannel_signed_distance_field` is `true`.


----




If set to `true`, the font will use multichannel signed distance field (MSDF) for crisp rendering at any size. Since this approach does not rely on rasterizing the font every time its size changes, this allows for resizing the font in real-time without any performance penalty. Text will also not look grainy for [Control](class_control.md)\ s that are scaled down (or for [Label3D](class_label3d.md)\ s viewed from a long distance).

MSDF font rendering can be combined with `generate_mipmaps` to further improve font rendering quality when scaled down.


----




The OpenType features to enable, disable or set a value for this font. This can be used to enable optional features provided by the font, such as ligatures or alternative glyphs. The list of supported OpenType features varies on a per-font basis.


----




If set to a positive value, overrides the oversampling factor of the viewport this font is used in. See [Viewport.oversampling](class_viewport.md). This value doesn't override the `oversampling` parameter of `draw_*` methods.


----




The glyph ranges to prerender. This can avoid stuttering during gameplay when new characters need to be rendered, especially if `subpixel_positioning` is enabled. The downside of using preloading is that initial project load times will increase, as well as memory usage.


----




Override the list of language scripts supported by this font. If left empty, this is supplied by the font metadata. There is usually no need to change this. See also `language_support`.


----




Subpixel positioning improves font rendering appearance, especially at smaller font sizes. The downside is that it takes more time to initially render the font, which can cause stuttering during gameplay, especially if used with large font sizes. This should be set to **Disabled** for fonts with a pixel art appearance.

**Disabled:** No subpixel positioning. Lowest quality, fastest rendering.

**Auto:** Use subpixel positioning at small font sizes (the chosen quality varies depending on font size). Large fonts will not use subpixel positioning. This is a good tradeoff between performance and quality.

**One Half of a Pixel:** Always perform intermediate subpixel positioning regardless of font size. High quality, slow rendering.

**One Quarter of a Pixel:** Always perform precise subpixel positioning regardless of font size. Highest quality, slowest rendering.

**Auto (Except Pixel Fonts):** **Disabled** for pixel style fonts (each glyph's contours contain only straight horizontal and vertical lines), **Auto** for other fonts.

Related: [Data and Assets hub](../../Topic%20Hubs/Data%20and%20Assets.md) · [Library index](../../INDEX.md) · [ResourceImporter](class_resourceimporter.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [ResourceImporterImageFont](class_resourceimporterimagefont.md) · [bool](class_bool.md) · [int](class_int.md) · [Array](class_array.md) · [Dictionary](class_dictionary.md) · [float](class_float.md) · [ProjectSettings](class_projectsettings.md) · [Control](class_control.md) · [Label3D](class_label3d.md) · [Viewport](class_viewport.md)
