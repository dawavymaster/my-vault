---
title: "Godot 4.7 - Line2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_line2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_line2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_line2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Line2D


**Inherits:** [Node2D](class_node2d.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A 2D polyline that can optionally be textured.



## Description


This node draws a 2D polyline, i.e. a shape consisting of several points connected by segments. **Line2D** is not a mathematical polyline, i.e. the segments are not infinitely thin. It is intended for rendering and it can be colored and optionally textured.

**Warning:** Certain configurations may be impossible to draw nicely, such as very sharp angles. In these situations, the node uses fallback drawing logic to look decent.

**Note:** **Line2D** is drawn using a 2D mesh.



## Tutorials


- [Matrix Transform Demo](https://godotengine.org/asset-library/asset/2787)

- [2.5D Game Demo](https://godotengine.org/asset-library/asset/2783)



## Properties




```text
+-----------------------------------------------------+---------------------------------------------------------------+--------------------------+
| :ref:`bool<class_bool>`                             | :ref:`antialiased<class_Line2D_property_antialiased>`         | ``false``                |
+-----------------------------------------------------+---------------------------------------------------------------+--------------------------+
| :ref:`LineCapMode<enum_Line2D_LineCapMode>`         | :ref:`begin_cap_mode<class_Line2D_property_begin_cap_mode>`   | ``0``                    |
+-----------------------------------------------------+---------------------------------------------------------------+--------------------------+
| :ref:`bool<class_bool>`                             | :ref:`closed<class_Line2D_property_closed>`                   | ``false``                |
+-----------------------------------------------------+---------------------------------------------------------------+--------------------------+
| :ref:`Color<class_Color>`                           | :ref:`default_color<class_Line2D_property_default_color>`     | ``Color(1, 1, 1, 1)``    |
+-----------------------------------------------------+---------------------------------------------------------------+--------------------------+
| :ref:`LineCapMode<enum_Line2D_LineCapMode>`         | :ref:`end_cap_mode<class_Line2D_property_end_cap_mode>`       | ``0``                    |
+-----------------------------------------------------+---------------------------------------------------------------+--------------------------+
| :ref:`Gradient<class_Gradient>`                     | :ref:`gradient<class_Line2D_property_gradient>`               |                          |
+-----------------------------------------------------+---------------------------------------------------------------+--------------------------+
| :ref:`LineJointMode<enum_Line2D_LineJointMode>`     | :ref:`joint_mode<class_Line2D_property_joint_mode>`           | ``0``                    |
+-----------------------------------------------------+---------------------------------------------------------------+--------------------------+
| :ref:`PackedVector2Array<class_PackedVector2Array>` | :ref:`points<class_Line2D_property_points>`                   | ``PackedVector2Array()`` |
+-----------------------------------------------------+---------------------------------------------------------------+--------------------------+
| :ref:`int<class_int>`                               | :ref:`round_precision<class_Line2D_property_round_precision>` | ``8``                    |
+-----------------------------------------------------+---------------------------------------------------------------+--------------------------+
| :ref:`float<class_float>`                           | :ref:`sharp_limit<class_Line2D_property_sharp_limit>`         | ``2.0``                  |
+-----------------------------------------------------+---------------------------------------------------------------+--------------------------+
| :ref:`Texture2D<class_Texture2D>`                   | :ref:`texture<class_Line2D_property_texture>`                 |                          |
+-----------------------------------------------------+---------------------------------------------------------------+--------------------------+
| :ref:`LineTextureMode<enum_Line2D_LineTextureMode>` | :ref:`texture_mode<class_Line2D_property_texture_mode>`       | ``0``                    |
+-----------------------------------------------------+---------------------------------------------------------------+--------------------------+
| :ref:`float<class_float>`                           | :ref:`width<class_Line2D_property_width>`                     | ``10.0``                 |
+-----------------------------------------------------+---------------------------------------------------------------+--------------------------+
| :ref:`Curve<class_Curve>`                           | :ref:`width_curve<class_Line2D_property_width_curve>`         |                          |
+-----------------------------------------------------+---------------------------------------------------------------+--------------------------+
```




## Methods




```text
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`add_point<class_Line2D_method_add_point>`\ (\ position\: :ref:`Vector2<class_Vector2>`, index\: :ref:`int<class_int>` = -1\ )              |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`clear_points<class_Line2D_method_clear_points>`\ (\ )                                                                                      |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`         | :ref:`get_point_count<class_Line2D_method_get_point_count>`\ (\ ) |const|                                                                        |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`get_point_position<class_Line2D_method_get_point_position>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                   |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`remove_point<class_Line2D_method_remove_point>`\ (\ index\: :ref:`int<class_int>`\ )                                                       |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`set_point_position<class_Line2D_method_set_point_position>`\ (\ index\: :ref:`int<class_int>`, position\: :ref:`Vector2<class_Vector2>`\ ) |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **LineJointMode**: `🔗`




Makes the polyline's joints pointy, connecting the sides of the two segments by extending them until they intersect. If the rotation of a joint is too big (based on `sharp_limit`), the joint falls back to `LINE_JOINT_BEVEL` to prevent very long miters.




Makes the polyline's joints bevelled/chamfered, connecting the sides of the two segments with a simple line.




Makes the polyline's joints rounded, connecting the sides of the two segments with an arc. The detail of this arc depends on `round_precision`.


----



enum **LineCapMode**: `🔗`




Draws no line cap.




Draws the line cap as a box, slightly extending the first/last segment.




Draws the line cap as a semicircle attached to the first/last segment.


----



enum **LineTextureMode**: `🔗`




Takes the left pixels of the texture and renders them over the whole polyline.




Tiles the texture over the polyline. [CanvasItem.texture_repeat](class_canvasitem.md) of the **Line2D** node must be [CanvasItem.TEXTURE_REPEAT_ENABLED](class_canvasitem.md) or [CanvasItem.TEXTURE_REPEAT_MIRROR](class_canvasitem.md) for it to work properly.




Stretches the texture across the polyline. [CanvasItem.texture_repeat](class_canvasitem.md) of the **Line2D** node must be [CanvasItem.TEXTURE_REPEAT_DISABLED](class_canvasitem.md) for best results.


----



## Property Descriptions






- |void| **set_antialiased**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_antialiased**\ (\ )

If `true`, the polyline's border will be anti-aliased.

**Note:** **Line2D** is not accelerated by batching when being anti-aliased.


----





- |void| **set_begin_cap_mode**\ (\ value\: `LineCapMode`\ )
- `LineCapMode` **get_begin_cap_mode**\ (\ )

The style of the beginning of the polyline, if `closed` is `false`.


----





- |void| **set_closed**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_closed**\ (\ )

If `true` and the polyline has more than 2 points, the last point and the first one will be connected by a segment.

**Note:** The shape of the closing segment is not guaranteed to be seamless if a `width_curve` is provided.

**Note:** The joint between the closing segment and the first segment is drawn first and it samples the `gradient` and the `width_curve` at the beginning. This is an implementation detail that might change in a future version.


----





- |void| **set_default_color**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_default_color**\ (\ )

The color of the polyline. Will not be used if a gradient is set.


----





- |void| **set_end_cap_mode**\ (\ value\: `LineCapMode`\ )
- `LineCapMode` **get_end_cap_mode**\ (\ )

The style of the end of the polyline, if `closed` is `false`.


----





- |void| **set_gradient**\ (\ value\: [Gradient](class_gradient.md)\ )
- [Gradient](class_gradient.md) **get_gradient**\ (\ )

The gradient is drawn through the whole line from start to finish. The `default_color` will not be used if this property is set.


----





- |void| **set_joint_mode**\ (\ value\: `LineJointMode`\ )
- `LineJointMode` **get_joint_mode**\ (\ )

The style of the connections between segments of the polyline.


----





- |void| **set_points**\ (\ value\: [PackedVector2Array](class_packedvector2array.md)\ )
- [PackedVector2Array](class_packedvector2array.md) **get_points**\ (\ )

The points of the polyline, interpreted in local 2D coordinates. Segments are drawn between the adjacent points in this array.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedVector2Array](class_packedvector2array.md) for more details.


----





- |void| **set_round_precision**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_round_precision**\ (\ )

The smoothness used for rounded joints and caps. Higher values result in smoother corners, but are more demanding to render and update.


----





- |void| **set_sharp_limit**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_sharp_limit**\ (\ )

Determines the miter limit of the polyline. Normally, when `joint_mode` is set to `LINE_JOINT_SHARP`, sharp angles fall back to using the logic of `LINE_JOINT_BEVEL` joints to prevent very long miters. Higher values of this property mean that the fallback to a bevel joint will happen at sharper angles.


----





- |void| **set_texture**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_texture**\ (\ )

The texture used for the polyline. Uses `texture_mode` for drawing style.


----





- |void| **set_texture_mode**\ (\ value\: `LineTextureMode`\ )
- `LineTextureMode` **get_texture_mode**\ (\ )

The style to render the `texture` of the polyline.


----





- |void| **set_width**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_width**\ (\ )

The polyline's width.


----





- |void| **set_curve**\ (\ value\: [Curve](class_curve.md)\ )
- [Curve](class_curve.md) **get_curve**\ (\ )

The polyline's width curve. The width of the polyline over its length will be equivalent to the value of the width curve over its domain. The width curve should be a unit [Curve](class_curve.md).


----



## Method Descriptions




|void| **add_point**\ (\ position\: [Vector2](class_vector2.md), index\: [int](class_int.md) = -1\ ) `🔗`

Adds a point with the specified `position` relative to the polyline's own position. If no `index` is provided, the new point will be added to the end of the points array.

If `index` is given, the new point is inserted before the existing point identified by index `index`. The indices of the points after the new point get increased by 1. The provided `index` must not exceed the number of existing points in the polyline. See `get_point_count()`.


----



|void| **clear_points**\ (\ ) `🔗`

Removes all points from the polyline, making it empty.


----




Returns the number of points in the polyline.


----




Returns the position of the point at index `index`.


----



|void| **remove_point**\ (\ index\: [int](class_int.md)\ ) `🔗`

Removes the point at index `index` from the polyline.


----



|void| **set_point_position**\ (\ index\: [int](class_int.md), position\: [Vector2](class_vector2.md)\ ) `🔗`

Overwrites the position of the point at the given `index` with the supplied `position`.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Node2D](class_node2d.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [bool](class_bool.md) · [Color](class_color.md) · [Gradient](class_gradient.md) · [PackedVector2Array](class_packedvector2array.md) · [int](class_int.md) · [float](class_float.md) · [Texture2D](class_texture2d.md) · [Curve](class_curve.md) · [Vector2](class_vector2.md)
