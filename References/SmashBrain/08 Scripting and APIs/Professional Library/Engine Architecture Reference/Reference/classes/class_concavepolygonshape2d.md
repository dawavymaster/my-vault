---
title: "Godot 4.7 - ConcavePolygonShape2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_concavepolygonshape2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_concavepolygonshape2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_concavepolygonshape2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ConcavePolygonShape2D


**Inherits:** [Shape2D](class_shape2d.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A 2D polyline shape used for physics collision.



## Description


A 2D polyline shape, intended for use in physics. Used internally in [CollisionPolygon2D](class_collisionpolygon2d.md) when it's in [CollisionPolygon2D.BUILD_SEGMENTS](class_collisionpolygon2d.md) mode.

Being just a collection of interconnected line segments, **ConcavePolygonShape2D** is the most freely configurable single 2D shape. It can be used to form polygons of any nature, or even shapes that don't enclose an area. However, **ConcavePolygonShape2D** is *hollow* even if the interconnected line segments do enclose an area, which often makes it unsuitable for physics or detection.

**Note:** When used for collision, **ConcavePolygonShape2D** is intended to work with static [CollisionShape2D](class_collisionshape2d.md) nodes like [StaticBody2D](class_staticbody2d.md) and will likely not behave well for [CharacterBody2D](class_characterbody2d.md)\ s or [RigidBody2D](class_rigidbody2d.md)\ s in a mode other than Static.

**Warning:** Physics bodies that are small have a chance to clip through this shape when moving fast. This happens because on one frame, the physics body may be on the "outside" of the shape, and on the next frame it may be "inside" it. **ConcavePolygonShape2D** is hollow, so it won't detect a collision.

**Performance:** Due to its complexity, **ConcavePolygonShape2D** is the slowest 2D collision shape to check collisions against. Its use should generally be limited to level geometry. If the polyline is closed, [CollisionPolygon2D](class_collisionpolygon2d.md)'s [CollisionPolygon2D.BUILD_SOLIDS](class_collisionpolygon2d.md) mode can be used, which decomposes the polygon into convex ones; see [ConvexPolygonShape2D](class_convexpolygonshape2d.md)'s documentation for instructions.



## Properties




```text
+-----------------------------------------------------+----------------------------------------------------------------+--------------------------+
| :ref:`PackedVector2Array<class_PackedVector2Array>` | :ref:`segments<class_ConcavePolygonShape2D_property_segments>` | ``PackedVector2Array()`` |
+-----------------------------------------------------+----------------------------------------------------------------+--------------------------+
```



----



## Property Descriptions






- |void| **set_segments**\ (\ value\: [PackedVector2Array](class_packedvector2array.md)\ )
- [PackedVector2Array](class_packedvector2array.md) **get_segments**\ (\ )

The array of points that make up the **ConcavePolygonShape2D**'s line segments. The array (of length divisible by two) is naturally divided into pairs (one pair for each segment); each pair consists of the starting point of a segment and the endpoint of a segment.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedVector2Array](class_packedvector2array.md) for more details.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [Shape2D](class_shape2d.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [CollisionPolygon2D](class_collisionpolygon2d.md) · [CollisionShape2D](class_collisionshape2d.md) · [StaticBody2D](class_staticbody2d.md) · [CharacterBody2D](class_characterbody2d.md) · [RigidBody2D](class_rigidbody2d.md) · [ConvexPolygonShape2D](class_convexpolygonshape2d.md) · [PackedVector2Array](class_packedvector2array.md)
