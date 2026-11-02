---
title: "Godot 4.7 - ConvexPolygonShape2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_convexpolygonshape2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_convexpolygonshape2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_convexpolygonshape2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ConvexPolygonShape2D


**Inherits:** [Shape2D](class_shape2d.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A 2D convex polygon shape used for physics collision.



## Description


A 2D convex polygon shape, intended for use in physics. Used internally in [CollisionPolygon2D](class_collisionpolygon2d.md) when it's in [CollisionPolygon2D.BUILD_SOLIDS](class_collisionpolygon2d.md) mode.

**ConvexPolygonShape2D** is *solid*, which means it detects collisions from objects that are fully inside it, unlike [ConcavePolygonShape2D](class_concavepolygonshape2d.md) which is hollow. This makes it more suitable for both detection and physics.

**Convex decomposition:** A concave polygon can be split up into several convex polygons. This allows dynamic physics bodies to have complex concave collisions (at a performance cost) and can be achieved by using several **ConvexPolygonShape2D** nodes or by using the [CollisionPolygon2D](class_collisionpolygon2d.md) node in [CollisionPolygon2D.BUILD_SOLIDS](class_collisionpolygon2d.md) mode. To generate a collision polygon from a sprite, select the [Sprite2D](class_sprite2d.md) node, go to the **Sprite2D** menu that appears above the viewport, and choose **Create Polygon2D Sibling**.

**Performance:** **ConvexPolygonShape2D** is faster to check collisions against compared to [ConcavePolygonShape2D](class_concavepolygonshape2d.md), but it is slower than primitive collision shapes such as [CircleShape2D](https://docs.godotengine.org/en/4.7/classes/class_circleshape2d.html) and [RectangleShape2D](https://docs.godotengine.org/en/4.7/classes/class_rectangleshape2d.html). Its use should generally be limited to medium-sized objects that cannot have their collision accurately represented by primitive shapes.



## Properties




```text
+-----------------------------------------------------+-----------------------------------------------------------+--------------------------+
| :ref:`PackedVector2Array<class_PackedVector2Array>` | :ref:`points<class_ConvexPolygonShape2D_property_points>` | ``PackedVector2Array()`` |
+-----------------------------------------------------+-----------------------------------------------------------+--------------------------+
```




## Methods




```text
+--------+----------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`set_point_cloud<class_ConvexPolygonShape2D_method_set_point_cloud>`\ (\ point_cloud\: :ref:`PackedVector2Array<class_PackedVector2Array>`\ ) |
+--------+----------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_points**\ (\ value\: [PackedVector2Array](class_packedvector2array.md)\ )
- [PackedVector2Array](class_packedvector2array.md) **get_points**\ (\ )

The polygon's list of vertices that form a convex hull. Can be in either clockwise or counterclockwise order.

**Warning:** Only set this property to a list of points that actually form a convex hull. Use `set_point_cloud()` to generate the convex hull of an arbitrary set of points.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedVector2Array](class_packedvector2array.md) for more details.


----



## Method Descriptions




|void| **set_point_cloud**\ (\ point_cloud\: [PackedVector2Array](class_packedvector2array.md)\ ) `🔗`

Based on the set of points provided, this assigns the `points` property using the convex hull algorithm, removing all unneeded points. See [Geometry2D.convex_hull()](class_geometry2d.md) for details.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [Shape2D](class_shape2d.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [CollisionPolygon2D](class_collisionpolygon2d.md) · [ConcavePolygonShape2D](class_concavepolygonshape2d.md) · [Sprite2D](class_sprite2d.md) · [PackedVector2Array](class_packedvector2array.md) · [Geometry2D](class_geometry2d.md)
