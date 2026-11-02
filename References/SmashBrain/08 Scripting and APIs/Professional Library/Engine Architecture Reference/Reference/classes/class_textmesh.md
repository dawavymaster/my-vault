---
title: "Godot 4.7 - TextMesh"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_textmesh.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_textmesh.rst) · [Unmodified local source](../../Source%20Files/classes/class_textmesh.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# TextMesh


**Inherits:** [PrimitiveMesh](class_primitivemesh.md) **<** [Mesh](class_mesh.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Generate a [PrimitiveMesh](class_primitivemesh.md) from the text.



## Description


Generate a [PrimitiveMesh](class_primitivemesh.md) from the text.

TextMesh can be generated only when using dynamic fonts with vector glyph contours. Bitmap fonts (including bitmap data in the TrueType/OpenType containers, like color emoji fonts) are not supported.

The UV layout is arranged in 4 horizontal strips, top to bottom: 40% of the height for the front face, 40% for the back face, 10% for the outer edges and 10% for the inner edges.



## Tutorials


- [3D text](../tutorials/3d/3d_text.md)



## Properties




```text
+---------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------+-------------------+
| :ref:`AutowrapMode<enum_TextServer_AutowrapMode>`                         | :ref:`autowrap_mode<class_TextMesh_property_autowrap_mode>`                                                 | ``0``             |
+---------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------+-------------------+
| :ref:`float<class_float>`                                                 | :ref:`curve_step<class_TextMesh_property_curve_step>`                                                       | ``0.5``           |
+---------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------+-------------------+
| :ref:`float<class_float>`                                                 | :ref:`depth<class_TextMesh_property_depth>`                                                                 | ``0.05``          |
+---------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------+-------------------+
| :ref:`Font<class_Font>`                                                   | :ref:`font<class_TextMesh_property_font>`                                                                   |                   |
+---------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------+-------------------+
| :ref:`int<class_int>`                                                     | :ref:`font_size<class_TextMesh_property_font_size>`                                                         | ``16``            |
+---------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------+-------------------+
| :ref:`HorizontalAlignment<enum_@GlobalScope_HorizontalAlignment>`         | :ref:`horizontal_alignment<class_TextMesh_property_horizontal_alignment>`                                   | ``1``             |
+---------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------+-------------------+
| |bitfield|\[:ref:`JustificationFlag<enum_TextServer_JustificationFlag>`\] | :ref:`justification_flags<class_TextMesh_property_justification_flags>`                                     | ``163``           |
+---------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------+-------------------+
| :ref:`String<class_String>`                                               | :ref:`language<class_TextMesh_property_language>`                                                           | ``""``            |
+---------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------+-------------------+
| :ref:`float<class_float>`                                                 | :ref:`line_spacing<class_TextMesh_property_line_spacing>`                                                   | ``0.0``           |
+---------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------+-------------------+
| :ref:`Vector2<class_Vector2>`                                             | :ref:`offset<class_TextMesh_property_offset>`                                                               | ``Vector2(0, 0)`` |
+---------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------+-------------------+
| :ref:`float<class_float>`                                                 | :ref:`pixel_size<class_TextMesh_property_pixel_size>`                                                       | ``0.01``          |
+---------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------+-------------------+
| :ref:`StructuredTextParser<enum_TextServer_StructuredTextParser>`         | :ref:`structured_text_bidi_override<class_TextMesh_property_structured_text_bidi_override>`                 | ``0``             |
+---------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------+-------------------+
| :ref:`Array<class_Array>`                                                 | :ref:`structured_text_bidi_override_options<class_TextMesh_property_structured_text_bidi_override_options>` | ``[]``            |
+---------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------+-------------------+
| :ref:`String<class_String>`                                               | :ref:`text<class_TextMesh_property_text>`                                                                   | ``""``            |
+---------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------+-------------------+
| :ref:`Direction<enum_TextServer_Direction>`                               | :ref:`text_direction<class_TextMesh_property_text_direction>`                                               | ``0``             |
+---------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------+-------------------+
| :ref:`bool<class_bool>`                                                   | :ref:`uppercase<class_TextMesh_property_uppercase>`                                                         | ``false``         |
+---------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------+-------------------+
| :ref:`VerticalAlignment<enum_@GlobalScope_VerticalAlignment>`             | :ref:`vertical_alignment<class_TextMesh_property_vertical_alignment>`                                       | ``1``             |
+---------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------+-------------------+
| :ref:`float<class_float>`                                                 | :ref:`width<class_TextMesh_property_width>`                                                                 | ``500.0``         |
+---------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------+-------------------+
```



----



## Property Descriptions






- |void| **set_autowrap_mode**\ (\ value\: [AutowrapMode](class_textserver.md)\ )
- [AutowrapMode](class_textserver.md) **get_autowrap_mode**\ (\ )

If set to something other than [TextServer.AUTOWRAP_OFF](class_textserver.md), the text gets wrapped inside the node's bounding rectangle. If you resize the node, it will change its height automatically to show all the text.


----





- |void| **set_curve_step**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_curve_step**\ (\ )

Step (in pixels) used to approximate Bézier curves. Lower values result in smoother curves, but is slower to generate and render. Consider adjusting this according to the font size and the typical viewing distance.

**Note:** Changing this property will regenerate the mesh, which is a slow operation, especially with large font sizes and long texts.


----





- |void| **set_depth**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_depth**\ (\ )

Depths of the mesh, if set to `0.0` only front surface, is generated, and UV layout is changed to use full texture for the front face only.


----





- |void| **set_font**\ (\ value\: [Font](class_font.md)\ )
- [Font](class_font.md) **get_font**\ (\ )

Font configuration used to display text.


----





- |void| **set_font_size**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_font_size**\ (\ )

Font size of the **TextMesh**'s text. This property works in tandem with `pixel_size`. Higher values will result in a more detailed font, regardless of `curve_step` and `pixel_size`. Consider keeping this value below 63 (inclusive) for good performance, and adjust `pixel_size` as needed to enlarge text.

**Note:** Changing this property will regenerate the mesh, which is a slow operation, especially with large font sizes and long texts. To change the text's size in real-time efficiently, change the node's [Node3D.scale](class_node3d.md) instead.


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





- |void| **set_offset**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_offset**\ (\ )

The text drawing offset (in pixels).

**Note:** Changing this property will regenerate the mesh, which is a slow operation. To change the text's position in real-time efficiently, change the node's [Node3D.position](class_node3d.md) instead.


----





- |void| **set_pixel_size**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_pixel_size**\ (\ )

The size of one pixel's width on the text to scale it in 3D. This property works in tandem with `font_size`.

**Note:** Changing this property will regenerate the mesh, which is a slow operation, especially with large font sizes and long texts. To change the text's size in real-time efficiently, change the node's [Node3D.scale](class_node3d.md) instead.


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

The text to generate mesh from.

**Note:** Due to being a [Resource](class_resource.md), it doesn't follow the rules of [Node.auto_translate_mode](class_node.md). If disabling translation is desired, it should be done manually with [Object.set_message_translation()](class_object.md).


----





- |void| **set_text_direction**\ (\ value\: [Direction](class_textserver.md)\ )
- [Direction](class_textserver.md) **get_text_direction**\ (\ )

Base text writing direction.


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

Text width (in pixels), used for fill alignment.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [PrimitiveMesh](class_primitivemesh.md) · [Mesh](class_mesh.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [TextServer](class_textserver.md) · [float](class_float.md) · [Font](class_font.md) · [int](class_int.md) · [@GlobalScope](class_@globalscope.md) · [String](class_string.md) · [Vector2](class_vector2.md) · [Array](class_array.md) · [bool](class_bool.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [3D text](../tutorials/3d/3d_text.md)
