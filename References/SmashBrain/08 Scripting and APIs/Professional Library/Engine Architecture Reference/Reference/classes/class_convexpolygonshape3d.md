---
title: "Godot 4.7 - ConvexPolygonShape3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_convexpolygonshape3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_convexpolygonshape3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_convexpolygonshape3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ConvexPolygonShape3D


**Inherits:** [Shape3D](class_shape3d.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A 3D convex polyhedron shape used for physics collision.



## Description


A 3D convex polyhedron shape, intended for use in physics. Usually used to provide a shape for a [CollisionShape3D](class_collisionshape3d.md).

**ConvexPolygonShape3D** is *solid*, which means it detects collisions from objects that are fully inside it, unlike [ConcavePolygonShape3D](class_concavepolygonshape3d.md) which is hollow. This makes it more suitable for both detection and physics.

**Convex decomposition:** A concave polyhedron can be split up into several convex polyhedra. This allows dynamic physics bodies to have complex concave collisions (at a performance cost) and can be achieved by using several **ConvexPolygonShape3D** nodes. To generate a convex decomposition from a mesh, select the [MeshInstance3D](class_meshinstance3d.md) node, go to the **Mesh** menu that appears above the viewport, and choose **Create Multiple Convex Collision Siblings**. Alternatively, [MeshInstance3D.create_multiple_convex_collisions()](class_meshinstance3d.md) can be called in a script to perform this decomposition at run-time.

**Performance:** **ConvexPolygonShape3D** is faster to check collisions against compared to [ConcavePolygonShape3D](class_concavepolygonshape3d.md), but it is slower than primitive collision shapes such as [SphereShape3D](https://docs.godotengine.org/en/4.7/classes/class_sphereshape3d.html) and [BoxShape3D](https://docs.godotengine.org/en/4.7/classes/class_boxshape3d.html). Its use should generally be limited to medium-sized objects that cannot have their collision accurately represented by primitive shapes.



## Tutorials


- [3D Physics Tests Demo](https://godotengine.org/asset-library/asset/2747)



## Properties




```text
+-----------------------------------------------------+-----------------------------------------------------------+--------------------------+
| :ref:`PackedVector3Array<class_PackedVector3Array>` | :ref:`points<class_ConvexPolygonShape3D_property_points>` | ``PackedVector3Array()`` |
+-----------------------------------------------------+-----------------------------------------------------------+--------------------------+
```



----



## Property Descriptions






- |void| **set_points**\ (\ value\: [PackedVector3Array](class_packedvector3array.md)\ )
- [PackedVector3Array](class_packedvector3array.md) **get_points**\ (\ )

The list of 3D points forming the convex polygon shape.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedVector3Array](class_packedvector3array.md) for more details.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [Shape3D](class_shape3d.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [CollisionShape3D](class_collisionshape3d.md) · [ConcavePolygonShape3D](class_concavepolygonshape3d.md) · [MeshInstance3D](class_meshinstance3d.md) · [PackedVector3Array](class_packedvector3array.md)
