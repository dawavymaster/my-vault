---
title: "Godot 4.7 - CollisionPolygon2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_collisionpolygon2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_collisionpolygon2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_collisionpolygon2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# CollisionPolygon2D


**Inherits:** [Node2D](class_node2d.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A node that provides a polygon shape to a [CollisionObject2D](class_collisionobject2d.md) parent.



## Description


A node that provides a polygon shape to a [CollisionObject2D](class_collisionobject2d.md) parent and allows it to be edited. The polygon can be concave or convex. This can give a detection shape to an [Area2D](class_area2d.md), turn a [PhysicsBody2D](class_physicsbody2d.md) into a solid object, or give a hollow shape to a [StaticBody2D](class_staticbody2d.md).

**Warning:** A non-uniformly scaled **CollisionPolygon2D** will likely not behave as expected. Make sure to keep its scale the same on all axes and adjust its polygon instead.



## Properties




```text
+-----------------------------------------------------+---------------------------------------------------------------------------------------------------+--------------------------+
| :ref:`BuildMode<enum_CollisionPolygon2D_BuildMode>` | :ref:`build_mode<class_CollisionPolygon2D_property_build_mode>`                                   | ``0``                    |
+-----------------------------------------------------+---------------------------------------------------------------------------------------------------+--------------------------+
| :ref:`bool<class_bool>`                             | :ref:`disabled<class_CollisionPolygon2D_property_disabled>`                                       | ``false``                |
+-----------------------------------------------------+---------------------------------------------------------------------------------------------------+--------------------------+
| :ref:`bool<class_bool>`                             | :ref:`one_way_collision<class_CollisionPolygon2D_property_one_way_collision>`                     | ``false``                |
+-----------------------------------------------------+---------------------------------------------------------------------------------------------------+--------------------------+
| :ref:`Vector2<class_Vector2>`                       | :ref:`one_way_collision_direction<class_CollisionPolygon2D_property_one_way_collision_direction>` | ``Vector2(0, 1)``        |
+-----------------------------------------------------+---------------------------------------------------------------------------------------------------+--------------------------+
| :ref:`float<class_float>`                           | :ref:`one_way_collision_margin<class_CollisionPolygon2D_property_one_way_collision_margin>`       | ``1.0``                  |
+-----------------------------------------------------+---------------------------------------------------------------------------------------------------+--------------------------+
| :ref:`PackedVector2Array<class_PackedVector2Array>` | :ref:`polygon<class_CollisionPolygon2D_property_polygon>`                                         | ``PackedVector2Array()`` |
+-----------------------------------------------------+---------------------------------------------------------------------------------------------------+--------------------------+
```



----



## Enumerations




enum **BuildMode**: `🔗`




Collisions will include the polygon and its contained area. In this mode the node has the same effect as several [ConvexPolygonShape2D](class_convexpolygonshape2d.md) nodes, one for each convex shape in the convex decomposition of the polygon (but without the overhead of multiple nodes).




Collisions will only include the polygon edges. In this mode the node has the same effect as a single [ConcavePolygonShape2D](class_concavepolygonshape2d.md) made of segments, with the restriction that each segment (after the first one) starts where the previous one ends, and the last one ends where the first one starts (forming a closed but hollow polygon).


----



## Property Descriptions






- |void| **set_build_mode**\ (\ value\: `BuildMode`\ )
- `BuildMode` **get_build_mode**\ (\ )

Collision build mode.


----





- |void| **set_disabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_disabled**\ (\ )

If `true`, no collisions will be detected. This property should be changed with [Object.set_deferred()](class_object.md).


----





- |void| **set_one_way_collision**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_one_way_collision_enabled**\ (\ )

If `true`, only edges that face up, relative to **CollisionPolygon2D**'s rotation, will collide with other objects.

**Note:** This property has no effect if this **CollisionPolygon2D** is a child of an [Area2D](class_area2d.md) node.

**Note:** The one way collision direction can be configured by setting `one_way_collision_direction`.


----





- |void| **set_one_way_collision_direction**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_one_way_collision_direction**\ (\ )

The direction used for one-way collision.


----





- |void| **set_one_way_collision_margin**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_one_way_collision_margin**\ (\ )

The margin used for one-way collision (in pixels). Higher values will make the shape thicker, and work better for colliders that enter the polygon at a high velocity.


----





- |void| **set_polygon**\ (\ value\: [PackedVector2Array](class_packedvector2array.md)\ )
- [PackedVector2Array](class_packedvector2array.md) **get_polygon**\ (\ )

The polygon's list of vertices. Each point will be connected to the next, and the final point will be connected to the first.

**Note:** The returned vertices are in the local coordinate space of the given **CollisionPolygon2D**.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedVector2Array](class_packedvector2array.md) for more details.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [Node2D](class_node2d.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [CollisionObject2D](class_collisionobject2d.md) · [Area2D](class_area2d.md) · [PhysicsBody2D](class_physicsbody2d.md) · [StaticBody2D](class_staticbody2d.md) · [bool](class_bool.md) · [Vector2](class_vector2.md) · [float](class_float.md) · [PackedVector2Array](class_packedvector2array.md) · [ConvexPolygonShape2D](class_convexpolygonshape2d.md) · [ConcavePolygonShape2D](class_concavepolygonshape2d.md)
