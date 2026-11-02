---
title: "Godot 4.7 - FontVariation"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_fontvariation.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_fontvariation.rst) · [Unmodified local source](../../Source%20Files/classes/class_fontvariation.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# FontVariation


**Inherits:** [Font](class_font.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A variation of a font with additional settings.



## Description


Provides OpenType variations, simulated bold / slant, and additional font settings like OpenType features and extra spacing.

To use simulated bold font variant:




```gdscript
var fv = FontVariation.new()
fv.base_font = load("res://BarlowCondensed-Regular.ttf")
fv.variation_embolden = 1.2
$Label.add_theme_font_override("font", fv)
$Label.add_theme_font_size_override("font_size", 64)
```


```csharp
var fv = new FontVariation();
fv.SetBaseFont(ResourceLoader.Load<FontFile>("res://BarlowCondensed-Regular.ttf"));
fv.SetVariationEmbolden(1.2);
GetNode("Label").AddThemeFontOverride("font", fv);
GetNode("Label").AddThemeFontSizeOverride("font_size", 64);
```

To set the coordinate of multiple variation axes:


```text
var fv = FontVariation.new();
var ts = TextServerManager.get_primary_interface()
fv.base_font = load("res://BarlowCondensed-Regular.ttf")
fv.variation_opentype = { ts.name_to_tag("wght"): 900, ts.name_to_tag("custom_hght"): 900 }
```



## Properties




```text
+-------------------------------------------------+----------------------------------------------------------------------------------+-----------------------------------+
| :ref:`Font<class_Font>`                         | :ref:`base_font<class_FontVariation_property_base_font>`                         |                                   |
+-------------------------------------------------+----------------------------------------------------------------------------------+-----------------------------------+
| :ref:`float<class_float>`                       | :ref:`baseline_offset<class_FontVariation_property_baseline_offset>`             | ``0.0``                           |
+-------------------------------------------------+----------------------------------------------------------------------------------+-----------------------------------+
| :ref:`Dictionary<class_Dictionary>`             | :ref:`opentype_features<class_FontVariation_property_opentype_features>`         | ``{}``                            |
+-------------------------------------------------+----------------------------------------------------------------------------------+-----------------------------------+
| :ref:`PackedColorArray<class_PackedColorArray>` | :ref:`palette_custom_colors<class_FontVariation_property_palette_custom_colors>` | ``PackedColorArray()``            |
+-------------------------------------------------+----------------------------------------------------------------------------------+-----------------------------------+
| :ref:`int<class_int>`                           | :ref:`palette_index<class_FontVariation_property_palette_index>`                 | ``0``                             |
+-------------------------------------------------+----------------------------------------------------------------------------------+-----------------------------------+
| :ref:`int<class_int>`                           | :ref:`spacing_bottom<class_FontVariation_property_spacing_bottom>`               | ``0``                             |
+-------------------------------------------------+----------------------------------------------------------------------------------+-----------------------------------+
| :ref:`int<class_int>`                           | :ref:`spacing_glyph<class_FontVariation_property_spacing_glyph>`                 | ``0``                             |
+-------------------------------------------------+----------------------------------------------------------------------------------+-----------------------------------+
| :ref:`int<class_int>`                           | :ref:`spacing_space<class_FontVariation_property_spacing_space>`                 | ``0``                             |
+-------------------------------------------------+----------------------------------------------------------------------------------+-----------------------------------+
| :ref:`int<class_int>`                           | :ref:`spacing_top<class_FontVariation_property_spacing_top>`                     | ``0``                             |
+-------------------------------------------------+----------------------------------------------------------------------------------+-----------------------------------+
| :ref:`float<class_float>`                       | :ref:`variation_embolden<class_FontVariation_property_variation_embolden>`       | ``0.0``                           |
+-------------------------------------------------+----------------------------------------------------------------------------------+-----------------------------------+
| :ref:`int<class_int>`                           | :ref:`variation_face_index<class_FontVariation_property_variation_face_index>`   | ``0``                             |
+-------------------------------------------------+----------------------------------------------------------------------------------+-----------------------------------+
| :ref:`Dictionary<class_Dictionary>`             | :ref:`variation_opentype<class_FontVariation_property_variation_opentype>`       | ``{}``                            |
+-------------------------------------------------+----------------------------------------------------------------------------------+-----------------------------------+
| :ref:`Transform2D<class_Transform2D>`           | :ref:`variation_transform<class_FontVariation_property_variation_transform>`     | ``Transform2D(1, 0, 0, 1, 0, 0)`` |
+-------------------------------------------------+----------------------------------------------------------------------------------+-----------------------------------+
```




## Methods




```text
+--------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`set_spacing<class_FontVariation_method_set_spacing>`\ (\ spacing\: :ref:`SpacingType<enum_TextServer_SpacingType>`, value\: :ref:`int<class_int>`\ ) |
+--------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_base_font**\ (\ value\: [Font](class_font.md)\ )
- [Font](class_font.md) **get_base_font**\ (\ )

Base font used to create a variation. If not set, default [Theme](class_theme.md) font is used.


----





- |void| **set_baseline_offset**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_baseline_offset**\ (\ )

Extra baseline offset (as a fraction of font height).


----





- |void| **set_opentype_features**\ (\ value\: [Dictionary](class_dictionary.md)\ )
- [Dictionary](class_dictionary.md) **get_opentype_features**\ (\ )

A set of OpenType feature tags. More info: [OpenType feature tags](https://docs.microsoft.com/en-us/typography/opentype/spec/featuretags).


----





- |void| **set_palette_custom_colors**\ (\ value\: [PackedColorArray](class_packedcolorarray.md)\ )
- [PackedColorArray](class_packedcolorarray.md) **get_palette_custom_colors**\ (\ )

An array of colors to override predefined palette. Use `Color(0, 0, 0, 0)`, to keep predefined palette color at specific position.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedColorArray](class_packedcolorarray.md) for more details.


----





- |void| **set_palette_index**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_palette_index**\ (\ )

A palette index.


----





- |void| **set_spacing**\ (\ spacing\: [SpacingType](class_textserver.md), value\: [int](class_int.md)\ )
- [int](class_int.md) **get_spacing**\ (\ )

Extra spacing at the bottom of the line in pixels.


----





- |void| **set_spacing**\ (\ spacing\: [SpacingType](class_textserver.md), value\: [int](class_int.md)\ )
- [int](class_int.md) **get_spacing**\ (\ )

Extra spacing between graphical glyphs.


----





- |void| **set_spacing**\ (\ spacing\: [SpacingType](class_textserver.md), value\: [int](class_int.md)\ )
- [int](class_int.md) **get_spacing**\ (\ )

Extra width of the space glyphs.


----





- |void| **set_spacing**\ (\ spacing\: [SpacingType](class_textserver.md), value\: [int](class_int.md)\ )
- [int](class_int.md) **get_spacing**\ (\ )

Extra spacing at the top of the line in pixels.


----





- |void| **set_variation_embolden**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_variation_embolden**\ (\ )

If is not equal to zero, emboldens the font outlines. Negative values reduce the outline thickness.

**Note:** Emboldened fonts might have self-intersecting outlines, which will prevent MSDF fonts and [TextMesh](class_textmesh.md) from working correctly.


----





- |void| **set_variation_face_index**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_variation_face_index**\ (\ )

Active face index in the TrueType / OpenType collection file.


----





- |void| **set_variation_opentype**\ (\ value\: [Dictionary](class_dictionary.md)\ )
- [Dictionary](class_dictionary.md) **get_variation_opentype**\ (\ )

Font OpenType variation coordinates. More info: [OpenType variation tags](https://docs.microsoft.com/en-us/typography/opentype/spec/dvaraxisreg).

**Note:** This [Dictionary](class_dictionary.md) uses OpenType tags as keys. Variation axes can be identified both by tags ([int](class_int.md), e.g. `0x77678674`) and names ([String](class_string.md), e.g. `wght`). Some axes might be accessible by multiple names. For example, `wght` refers to the same axis as `weight`. Tags on the other hand are unique. To convert between names and tags, use [TextServer.name_to_tag()](class_textserver.md) and [TextServer.tag_to_name()](class_textserver.md).

**Note:** To get available variation axes of a font, use [Font.get_supported_variation_list()](class_font.md).


----





- |void| **set_variation_transform**\ (\ value\: [Transform2D](class_transform2d.md)\ )
- [Transform2D](class_transform2d.md) **get_variation_transform**\ (\ )

2D transform, applied to the font outlines, can be used for slanting, flipping and rotating glyphs.

For example, to simulate italic typeface by slanting, apply the following transform `Transform2D(1.0, slant, 0.0, 1.0, 0.0, 0.0)`.


----



## Method Descriptions




|void| **set_spacing**\ (\ spacing\: [SpacingType](class_textserver.md), value\: [int](class_int.md)\ ) `🔗`

Sets the spacing for `spacing` to `value` in pixels (not relative to the font size).

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Font](class_font.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [float](class_float.md) · [Dictionary](class_dictionary.md) · [PackedColorArray](class_packedcolorarray.md) · [int](class_int.md) · [Transform2D](class_transform2d.md) · [TextServer](class_textserver.md) · [Theme](class_theme.md) · [TextMesh](class_textmesh.md) · [String](class_string.md)
