---
title: "Godot 4.7 - NinePatchRect"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "mathematics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_ninepatchrect.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_ninepatchrect.rst) · [Unmodified local source](../../Source%20Files/classes/class_ninepatchrect.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# NinePatchRect


**Inherits:** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A control that displays a texture by keeping its corners intact, but tiling its edges and center.



## Description


Also known as 9-slice panels, **NinePatchRect** produces clean panels of any size based on a small texture. To do so, it splits the texture in a 3×3 grid. When you scale the node, it tiles the texture's edges horizontally or vertically, tiles the center on both axes, and leaves the corners unchanged.



## Properties




```text
+------------------------------------------------------------+--------------------------------------------------------------------------------------+-----------------------------------------------------------------------+
| :ref:`AxisStretchMode<enum_NinePatchRect_AxisStretchMode>` | :ref:`axis_stretch_horizontal<class_NinePatchRect_property_axis_stretch_horizontal>` | ``0``                                                                 |
+------------------------------------------------------------+--------------------------------------------------------------------------------------+-----------------------------------------------------------------------+
| :ref:`AxisStretchMode<enum_NinePatchRect_AxisStretchMode>` | :ref:`axis_stretch_vertical<class_NinePatchRect_property_axis_stretch_vertical>`     | ``0``                                                                 |
+------------------------------------------------------------+--------------------------------------------------------------------------------------+-----------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                    | :ref:`draw_center<class_NinePatchRect_property_draw_center>`                         | ``true``                                                              |
+------------------------------------------------------------+--------------------------------------------------------------------------------------+-----------------------------------------------------------------------+
| :ref:`MouseFilter<enum_Control_MouseFilter>`               | mouse_filter                                                                         | ``2`` (overrides :ref:`Control<class_Control_property_mouse_filter>`) |
+------------------------------------------------------------+--------------------------------------------------------------------------------------+-----------------------------------------------------------------------+
| :ref:`int<class_int>`                                      | :ref:`patch_margin_bottom<class_NinePatchRect_property_patch_margin_bottom>`         | ``0``                                                                 |
+------------------------------------------------------------+--------------------------------------------------------------------------------------+-----------------------------------------------------------------------+
| :ref:`int<class_int>`                                      | :ref:`patch_margin_left<class_NinePatchRect_property_patch_margin_left>`             | ``0``                                                                 |
+------------------------------------------------------------+--------------------------------------------------------------------------------------+-----------------------------------------------------------------------+
| :ref:`int<class_int>`                                      | :ref:`patch_margin_right<class_NinePatchRect_property_patch_margin_right>`           | ``0``                                                                 |
+------------------------------------------------------------+--------------------------------------------------------------------------------------+-----------------------------------------------------------------------+
| :ref:`int<class_int>`                                      | :ref:`patch_margin_top<class_NinePatchRect_property_patch_margin_top>`               | ``0``                                                                 |
+------------------------------------------------------------+--------------------------------------------------------------------------------------+-----------------------------------------------------------------------+
| :ref:`Rect2<class_Rect2>`                                  | :ref:`region_rect<class_NinePatchRect_property_region_rect>`                         | ``Rect2(0, 0, 0, 0)``                                                 |
+------------------------------------------------------------+--------------------------------------------------------------------------------------+-----------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>`                          | :ref:`texture<class_NinePatchRect_property_texture>`                                 |                                                                       |
+------------------------------------------------------------+--------------------------------------------------------------------------------------+-----------------------------------------------------------------------+
```




## Methods




```text
+-----------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>` | :ref:`get_patch_margin<class_NinePatchRect_method_get_patch_margin>`\ (\ margin\: :ref:`Side<enum_@GlobalScope_Side>`\ ) |const|                        |
+-----------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                | :ref:`set_patch_margin<class_NinePatchRect_method_set_patch_margin>`\ (\ margin\: :ref:`Side<enum_@GlobalScope_Side>`, value\: :ref:`int<class_int>`\ ) |
+-----------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**texture_changed**\ (\ ) `🔗`

Emitted when the node's texture changes.


----



## Enumerations




enum **AxisStretchMode**: `🔗`




Stretches the center texture across the NinePatchRect. This may cause the texture to be distorted.




Repeats the center texture across the NinePatchRect. This won't cause any visible distortion. The texture must be seamless for this to work without displaying artifacts between edges.




Repeats the center texture across the NinePatchRect, but will also stretch the texture to make sure each tile is visible in full. This may cause the texture to be distorted, but less than `AXIS_STRETCH_MODE_STRETCH`. The texture must be seamless for this to work without displaying artifacts between edges.


----



## Property Descriptions






- |void| **set_h_axis_stretch_mode**\ (\ value\: `AxisStretchMode`\ )
- `AxisStretchMode` **get_h_axis_stretch_mode**\ (\ )

The stretch mode to use for horizontal stretching/tiling.


----





- |void| **set_v_axis_stretch_mode**\ (\ value\: `AxisStretchMode`\ )
- `AxisStretchMode` **get_v_axis_stretch_mode**\ (\ )

The stretch mode to use for vertical stretching/tiling.


----





- |void| **set_draw_center**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_draw_center_enabled**\ (\ )

If `true`, draw the panel's center. Else, only draw the 9-slice's borders.


----





- |void| **set_patch_margin**\ (\ margin\: [Side](class_@globalscope.md), value\: [int](class_int.md)\ )
- [int](class_int.md) **get_patch_margin**\ (\ margin\: [Side](class_@globalscope.md)\ ) |const|

The height of the 9-slice's bottom row. A margin of 16 means the 9-slice's bottom corners and side will have a height of 16 pixels. You can set all 4 margin values individually to create panels with non-uniform borders.


----





- |void| **set_patch_margin**\ (\ margin\: [Side](class_@globalscope.md), value\: [int](class_int.md)\ )
- [int](class_int.md) **get_patch_margin**\ (\ margin\: [Side](class_@globalscope.md)\ ) |const|

The width of the 9-slice's left column. A margin of 16 means the 9-slice's left corners and side will have a width of 16 pixels. You can set all 4 margin values individually to create panels with non-uniform borders.


----





- |void| **set_patch_margin**\ (\ margin\: [Side](class_@globalscope.md), value\: [int](class_int.md)\ )
- [int](class_int.md) **get_patch_margin**\ (\ margin\: [Side](class_@globalscope.md)\ ) |const|

The width of the 9-slice's right column. A margin of 16 means the 9-slice's right corners and side will have a width of 16 pixels. You can set all 4 margin values individually to create panels with non-uniform borders.


----





- |void| **set_patch_margin**\ (\ margin\: [Side](class_@globalscope.md), value\: [int](class_int.md)\ )
- [int](class_int.md) **get_patch_margin**\ (\ margin\: [Side](class_@globalscope.md)\ ) |const|

The height of the 9-slice's top row. A margin of 16 means the 9-slice's top corners and side will have a height of 16 pixels. You can set all 4 margin values individually to create panels with non-uniform borders.


----





- |void| **set_region_rect**\ (\ value\: [Rect2](class_rect2.md)\ )
- [Rect2](class_rect2.md) **get_region_rect**\ (\ )

Rectangular region of the texture to sample from. If you're working with an atlas, use this property to define the area the 9-slice should use. All other properties are relative to this one. If the rect is empty, NinePatchRect will use the whole texture.


----





- |void| **set_texture**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_texture**\ (\ )

The node's texture resource.


----



## Method Descriptions





Returns the size of the margin on the specified [Side](class_@globalscope.md).


----



|void| **set_patch_margin**\ (\ margin\: [Side](class_@globalscope.md), value\: [int](class_int.md)\ ) `🔗`

Sets the size of the margin on the specified [Side](class_@globalscope.md) to `value` pixels.

Related: [Mathematics hub](../../Topic%20Hubs/Mathematics.md) · [Library index](../../INDEX.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [bool](class_bool.md) · [int](class_int.md) · [Rect2](class_rect2.md) · [Texture2D](class_texture2d.md) · [@GlobalScope](class_@globalscope.md)
