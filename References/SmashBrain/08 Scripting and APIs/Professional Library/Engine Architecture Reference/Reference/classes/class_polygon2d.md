---
title: "Godot 4.7 - Polygon2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_polygon2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_polygon2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_polygon2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Polygon2D


**Inherits:** [Node2D](class_node2d.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A 2D polygon.



## Description


A Polygon2D is defined by a set of points. Each point is connected to the next, with the final point being connected to the first, resulting in a closed polygon. Polygon2Ds can be filled with color (solid or gradient) or filled with a given texture.



## Properties




```text
+-----------------------------------------------------+------------------------------------------------------------------------------+--------------------------+
| :ref:`bool<class_bool>`                             | :ref:`antialiased<class_Polygon2D_property_antialiased>`                     | ``false``                |
+-----------------------------------------------------+------------------------------------------------------------------------------+--------------------------+
| :ref:`Color<class_Color>`                           | :ref:`color<class_Polygon2D_property_color>`                                 | ``Color(1, 1, 1, 1)``    |
+-----------------------------------------------------+------------------------------------------------------------------------------+--------------------------+
| :ref:`int<class_int>`                               | :ref:`internal_vertex_count<class_Polygon2D_property_internal_vertex_count>` | ``0``                    |
+-----------------------------------------------------+------------------------------------------------------------------------------+--------------------------+
| :ref:`float<class_float>`                           | :ref:`invert_border<class_Polygon2D_property_invert_border>`                 | ``100.0``                |
+-----------------------------------------------------+------------------------------------------------------------------------------+--------------------------+
| :ref:`bool<class_bool>`                             | :ref:`invert_enabled<class_Polygon2D_property_invert_enabled>`               | ``false``                |
+-----------------------------------------------------+------------------------------------------------------------------------------+--------------------------+
| :ref:`Vector2<class_Vector2>`                       | :ref:`offset<class_Polygon2D_property_offset>`                               | ``Vector2(0, 0)``        |
+-----------------------------------------------------+------------------------------------------------------------------------------+--------------------------+
| :ref:`PackedVector2Array<class_PackedVector2Array>` | :ref:`polygon<class_Polygon2D_property_polygon>`                             | ``PackedVector2Array()`` |
+-----------------------------------------------------+------------------------------------------------------------------------------+--------------------------+
| :ref:`Array<class_Array>`                           | :ref:`polygons<class_Polygon2D_property_polygons>`                           | ``[]``                   |
+-----------------------------------------------------+------------------------------------------------------------------------------+--------------------------+
| :ref:`NodePath<class_NodePath>`                     | :ref:`skeleton<class_Polygon2D_property_skeleton>`                           | ``NodePath("")``         |
+-----------------------------------------------------+------------------------------------------------------------------------------+--------------------------+
| :ref:`Texture2D<class_Texture2D>`                   | :ref:`texture<class_Polygon2D_property_texture>`                             |                          |
+-----------------------------------------------------+------------------------------------------------------------------------------+--------------------------+
| :ref:`Vector2<class_Vector2>`                       | :ref:`texture_offset<class_Polygon2D_property_texture_offset>`               | ``Vector2(0, 0)``        |
+-----------------------------------------------------+------------------------------------------------------------------------------+--------------------------+
| :ref:`float<class_float>`                           | :ref:`texture_rotation<class_Polygon2D_property_texture_rotation>`           | ``0.0``                  |
+-----------------------------------------------------+------------------------------------------------------------------------------+--------------------------+
| :ref:`Vector2<class_Vector2>`                       | :ref:`texture_scale<class_Polygon2D_property_texture_scale>`                 | ``Vector2(1, 1)``        |
+-----------------------------------------------------+------------------------------------------------------------------------------+--------------------------+
| :ref:`PackedVector2Array<class_PackedVector2Array>` | :ref:`uv<class_Polygon2D_property_uv>`                                       | ``PackedVector2Array()`` |
+-----------------------------------------------------+------------------------------------------------------------------------------+--------------------------+
| :ref:`PackedColorArray<class_PackedColorArray>`     | :ref:`vertex_colors<class_Polygon2D_property_vertex_colors>`                 | ``PackedColorArray()``   |
+-----------------------------------------------------+------------------------------------------------------------------------------+--------------------------+
```




## Methods




```text
+-----------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`add_bone<class_Polygon2D_method_add_bone>`\ (\ path\: :ref:`NodePath<class_NodePath>`, weights\: :ref:`PackedFloat32Array<class_PackedFloat32Array>`\ )        |
+-----------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`clear_bones<class_Polygon2D_method_clear_bones>`\ (\ )                                                                                                         |
+-----------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`erase_bone<class_Polygon2D_method_erase_bone>`\ (\ index\: :ref:`int<class_int>`\ )                                                                            |
+-----------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                               | :ref:`get_bone_count<class_Polygon2D_method_get_bone_count>`\ (\ ) |const|                                                                                           |
+-----------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`NodePath<class_NodePath>`                     | :ref:`get_bone_path<class_Polygon2D_method_get_bone_path>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                              |
+-----------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedFloat32Array<class_PackedFloat32Array>` | :ref:`get_bone_weights<class_Polygon2D_method_get_bone_weights>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                        |
+-----------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`set_bone_path<class_Polygon2D_method_set_bone_path>`\ (\ index\: :ref:`int<class_int>`, path\: :ref:`NodePath<class_NodePath>`\ )                              |
+-----------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`set_bone_weights<class_Polygon2D_method_set_bone_weights>`\ (\ index\: :ref:`int<class_int>`, weights\: :ref:`PackedFloat32Array<class_PackedFloat32Array>`\ ) |
+-----------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_antialiased**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_antialiased**\ (\ )

If `true`, polygon edges will be anti-aliased.


----





- |void| **set_color**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_color**\ (\ )

The polygon's fill color. If `texture` is set, it will be multiplied by this color. It will also be the default color for vertices not set in `vertex_colors`.


----





- |void| **set_internal_vertex_count**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_internal_vertex_count**\ (\ )

Number of internal vertices, used for UV mapping.


----





- |void| **set_invert_border**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_invert_border**\ (\ )

Added padding applied to the bounding box when `invert_enabled` is set to `true`. Setting this value too small may result in a "Bad Polygon" error.


----





- |void| **set_invert_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_invert_enabled**\ (\ )

If `true`, the polygon will be inverted, containing the area outside the defined points and extending to the `invert_border`.


----





- |void| **set_offset**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_offset**\ (\ )

The offset applied to each vertex.


----





- |void| **set_polygon**\ (\ value\: [PackedVector2Array](class_packedvector2array.md)\ )
- [PackedVector2Array](class_packedvector2array.md) **get_polygon**\ (\ )

The polygon's list of vertices. The final point will be connected to the first.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedVector2Array](class_packedvector2array.md) for more details.


----





- |void| **set_polygons**\ (\ value\: [Array](class_array.md)\ )
- [Array](class_array.md) **get_polygons**\ (\ )

The list of polygons, in case more than one is being represented. Every individual polygon is stored as a [PackedInt32Array](class_packedint32array.md) where each [int](class_int.md) is an index to a point in `polygon`. If empty, this property will be ignored, and the resulting single polygon will be composed of all points in `polygon`, using the order they are stored in.


----





- |void| **set_skeleton**\ (\ value\: [NodePath](class_nodepath.md)\ )
- [NodePath](class_nodepath.md) **get_skeleton**\ (\ )

Path to a [Skeleton2D](class_skeleton2d.md) node used for skeleton-based deformations of this polygon. If empty or invalid, skeletal deformations will not be used.


----





- |void| **set_texture**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_texture**\ (\ )

The polygon's fill texture. Use `uv` to set texture coordinates.


----





- |void| **set_texture_offset**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_texture_offset**\ (\ )

Amount to offset the polygon's `texture`. If set to `Vector2(0, 0)`, the texture's origin (its top-left corner) will be placed at the polygon's position.


----





- |void| **set_texture_rotation**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_texture_rotation**\ (\ )

The texture's rotation in radians.


----





- |void| **set_texture_scale**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_texture_scale**\ (\ )

Amount to multiply the `uv` coordinates when using `texture`. Larger values make the texture smaller, and vice versa.


----





- |void| **set_uv**\ (\ value\: [PackedVector2Array](class_packedvector2array.md)\ )
- [PackedVector2Array](class_packedvector2array.md) **get_uv**\ (\ )

Texture coordinates for each vertex of the polygon. There should be one UV value per polygon vertex. If there are fewer, undefined vertices will use `Vector2(0, 0)`.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedVector2Array](class_packedvector2array.md) for more details.


----





- |void| **set_vertex_colors**\ (\ value\: [PackedColorArray](class_packedcolorarray.md)\ )
- [PackedColorArray](class_packedcolorarray.md) **get_vertex_colors**\ (\ )

Color for each vertex. Colors are interpolated between vertices, resulting in smooth gradients. There should be one per polygon vertex. If there are fewer, undefined vertices will use `color`.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedColorArray](class_packedcolorarray.md) for more details.


----



## Method Descriptions




|void| **add_bone**\ (\ path\: [NodePath](class_nodepath.md), weights\: [PackedFloat32Array](class_packedfloat32array.md)\ ) `🔗`

Adds a bone with the specified `path` and `weights`.


----



|void| **clear_bones**\ (\ ) `🔗`

Removes all bones from this **Polygon2D**.


----



|void| **erase_bone**\ (\ index\: [int](class_int.md)\ ) `🔗`

Removes the specified bone from this **Polygon2D**.


----




Returns the number of bones in this **Polygon2D**.


----




Returns the path to the node associated with the specified bone.


----




Returns the weight values of the specified bone.


----



|void| **set_bone_path**\ (\ index\: [int](class_int.md), path\: [NodePath](class_nodepath.md)\ ) `🔗`

Sets the path to the node associated with the specified bone.


----



|void| **set_bone_weights**\ (\ index\: [int](class_int.md), weights\: [PackedFloat32Array](class_packedfloat32array.md)\ ) `🔗`

Sets the weight values for the specified bone.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Node2D](class_node2d.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [bool](class_bool.md) · [Color](class_color.md) · [int](class_int.md) · [float](class_float.md) · [Vector2](class_vector2.md) · [PackedVector2Array](class_packedvector2array.md) · [Array](class_array.md) · [NodePath](class_nodepath.md) · [Texture2D](class_texture2d.md) · [PackedColorArray](class_packedcolorarray.md) · [PackedFloat32Array](class_packedfloat32array.md) · [PackedInt32Array](class_packedint32array.md) · [Skeleton2D](class_skeleton2d.md)
