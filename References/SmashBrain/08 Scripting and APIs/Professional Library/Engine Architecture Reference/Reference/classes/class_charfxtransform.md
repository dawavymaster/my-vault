---
title: "Godot 4.7 - CharFXTransform"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "mathematics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_charfxtransform.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_charfxtransform.rst) · [Unmodified local source](../../Source%20Files/classes/class_charfxtransform.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# CharFXTransform


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Controls how an individual character will be displayed in a [RichTextEffect](https://docs.godotengine.org/en/4.7/classes/class_richtexteffect.html).



## Description


By setting various properties on this object, you can control how individual characters will be displayed in a [RichTextEffect](https://docs.godotengine.org/en/4.7/classes/class_richtexteffect.html).



## Tutorials


- [BBCode in RichTextLabel](../tutorials/ui/bbcode_in_richtextlabel.md)



## Properties




```text
+---------------------------------------+----------------------------------------------------------------------+-----------------------------------+
| :ref:`Color<class_Color>`             | :ref:`color<class_CharFXTransform_property_color>`                   | ``Color(0, 0, 0, 1)``             |
+---------------------------------------+----------------------------------------------------------------------+-----------------------------------+
| :ref:`float<class_float>`             | :ref:`elapsed_time<class_CharFXTransform_property_elapsed_time>`     | ``0.0``                           |
+---------------------------------------+----------------------------------------------------------------------+-----------------------------------+
| :ref:`Dictionary<class_Dictionary>`   | :ref:`env<class_CharFXTransform_property_env>`                       | ``{}``                            |
+---------------------------------------+----------------------------------------------------------------------+-----------------------------------+
| :ref:`RID<class_RID>`                 | :ref:`font<class_CharFXTransform_property_font>`                     | ``RID()``                         |
+---------------------------------------+----------------------------------------------------------------------+-----------------------------------+
| :ref:`int<class_int>`                 | :ref:`glyph_count<class_CharFXTransform_property_glyph_count>`       | ``0``                             |
+---------------------------------------+----------------------------------------------------------------------+-----------------------------------+
| :ref:`int<class_int>`                 | :ref:`glyph_flags<class_CharFXTransform_property_glyph_flags>`       | ``0``                             |
+---------------------------------------+----------------------------------------------------------------------+-----------------------------------+
| :ref:`int<class_int>`                 | :ref:`glyph_index<class_CharFXTransform_property_glyph_index>`       | ``0``                             |
+---------------------------------------+----------------------------------------------------------------------+-----------------------------------+
| :ref:`Vector2<class_Vector2>`         | :ref:`offset<class_CharFXTransform_property_offset>`                 | ``Vector2(0, 0)``                 |
+---------------------------------------+----------------------------------------------------------------------+-----------------------------------+
| :ref:`bool<class_bool>`               | :ref:`outline<class_CharFXTransform_property_outline>`               | ``false``                         |
+---------------------------------------+----------------------------------------------------------------------+-----------------------------------+
| :ref:`Vector2i<class_Vector2i>`       | :ref:`range<class_CharFXTransform_property_range>`                   | ``Vector2i(0, 0)``                |
+---------------------------------------+----------------------------------------------------------------------+-----------------------------------+
| :ref:`int<class_int>`                 | :ref:`relative_index<class_CharFXTransform_property_relative_index>` | ``0``                             |
+---------------------------------------+----------------------------------------------------------------------+-----------------------------------+
| :ref:`Transform2D<class_Transform2D>` | :ref:`transform<class_CharFXTransform_property_transform>`           | ``Transform2D(1, 0, 0, 1, 0, 0)`` |
+---------------------------------------+----------------------------------------------------------------------+-----------------------------------+
| :ref:`bool<class_bool>`               | :ref:`visible<class_CharFXTransform_property_visible>`               | ``true``                          |
+---------------------------------------+----------------------------------------------------------------------+-----------------------------------+
```



----



## Property Descriptions






- |void| **set_color**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_color**\ (\ )

The color the character will be drawn with.


----





- |void| **set_elapsed_time**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_elapsed_time**\ (\ )

The time elapsed since the [RichTextLabel](class_richtextlabel.md) was added to the scene tree (in seconds). Time stops when the [RichTextLabel](class_richtextlabel.md) is paused (see [Node.process_mode](class_node.md)). Resets when the text in the [RichTextLabel](class_richtextlabel.md) is changed.

**Note:** Time still passes while the [RichTextLabel](class_richtextlabel.md) is hidden.


----





- |void| **set_environment**\ (\ value\: [Dictionary](class_dictionary.md)\ )
- [Dictionary](class_dictionary.md) **get_environment**\ (\ )

Contains the arguments passed in the opening BBCode tag. By default, arguments are strings; if their contents match a type such as [bool](class_bool.md), [int](class_int.md) or [float](class_float.md), they will be converted automatically. Color codes in the form `#rrggbb` or `#rgb` will be converted to an opaque [Color](class_color.md). String arguments may not contain spaces, even if they're quoted. If present, quotes will also be present in the final string.

For example, the opening BBCode tag `[example foo=hello bar=true baz=42 color=#ffffff]` will map to the following [Dictionary](class_dictionary.md):


```text
{"foo": "hello", "bar": true, "baz": 42, "color": Color(1, 1, 1, 1)}
```


----





- |void| **set_font**\ (\ value\: [RID](class_rid.md)\ )
- [RID](class_rid.md) **get_font**\ (\ )


**Note:** Read-only. Setting this property won't affect drawing.


----





- |void| **set_glyph_count**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_glyph_count**\ (\ )

Number of glyphs in the grapheme cluster. This value is set in the first glyph of a cluster.

**Note:** Read-only. Setting this property won't affect drawing.


----





- |void| **set_glyph_flags**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_glyph_flags**\ (\ )

Glyph flags. See [GraphemeFlag](class_textserver.md) for more info.

**Note:** Read-only. Setting this property won't affect drawing.


----





- |void| **set_glyph_index**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_glyph_index**\ (\ )

Glyph index specific to the `font`. If you want to replace this glyph, use [TextServer.font_get_glyph_index()](class_textserver.md) with `font` to get a new glyph index for a single character.


----





- |void| **set_offset**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_offset**\ (\ )

The position offset the character will be drawn with (in pixels).


----





- |void| **set_outline**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_outline**\ (\ )

If `true`, FX transform is called for outline drawing.

**Note:** Read-only. Setting this property won't affect drawing.


----





- |void| **set_range**\ (\ value\: [Vector2i](class_vector2i.md)\ )
- [Vector2i](class_vector2i.md) **get_range**\ (\ )

Absolute character range in the string, corresponding to the glyph.

**Note:** Read-only. Setting this property won't affect drawing.


----





- |void| **set_relative_index**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_relative_index**\ (\ )

The character offset of the glyph, relative to the current [RichTextEffect](https://docs.godotengine.org/en/4.7/classes/class_richtexteffect.html) custom block.

**Note:** Read-only. Setting this property won't affect drawing.


----





- |void| **set_transform**\ (\ value\: [Transform2D](class_transform2d.md)\ )
- [Transform2D](class_transform2d.md) **get_transform**\ (\ )

The current transform of the current glyph. It can be overridden (for example, by driving the position and rotation from a curve). You can also alter the existing value to apply transforms on top of other effects.


----





- |void| **set_visibility**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_visible**\ (\ )

If `true`, the character will be drawn. If `false`, the character will be hidden. Characters around hidden characters will reflow to take the space of hidden characters. If this is not desired, set their `color` to `Color(1, 1, 1, 0)` instead.

Related: [Mathematics hub](../../Topic%20Hubs/Mathematics.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Color](class_color.md) · [float](class_float.md) · [Dictionary](class_dictionary.md) · [RID](class_rid.md) · [int](class_int.md) · [Vector2](class_vector2.md) · [bool](class_bool.md) · [Vector2i](class_vector2i.md) · [Transform2D](class_transform2d.md) · [RichTextLabel](class_richtextlabel.md) · [Node](class_node.md) · [TextServer](class_textserver.md) · [BBCode in RichTextLabel](../tutorials/ui/bbcode_in_richtextlabel.md)
