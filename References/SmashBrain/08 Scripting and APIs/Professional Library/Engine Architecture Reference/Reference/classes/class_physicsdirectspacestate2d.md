---
title: "Godot 4.7 - PhysicsDirectSpaceState2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_physicsdirectspacestate2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_physicsdirectspacestate2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_physicsdirectspacestate2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# PhysicsDirectSpaceState2D


**Inherits:** [Object](class_object.md)

**Inherited By:** [PhysicsDirectSpaceState2DExtension](class_physicsdirectspacestate2dextension.md)

Provides direct access to a physics space in the [PhysicsServer2D](class_physicsserver2d.md).



## Description


Provides direct access to a physics space in the [PhysicsServer2D](class_physicsserver2d.md). It's used mainly to do queries against objects and areas residing in a given space.

**Note:** This class is not meant to be instantiated directly. Use [World2D.direct_space_state](https://docs.godotengine.org/en/4.7/classes/class_world2d.html) to get the world's physics 2D space state.



## Tutorials


- [Physics introduction](../tutorials/physics/physics_introduction.md)

- [Ray-casting](../tutorials/physics/ray-casting.md)



## Methods




```text
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedFloat32Array<class_PackedFloat32Array>`              | :ref:`cast_motion<class_PhysicsDirectSpaceState2D_method_cast_motion>`\ (\ parameters\: :ref:`PhysicsShapeQueryParameters2D<class_PhysicsShapeQueryParameters2D>`\ )                                                   |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Vector2<class_Vector2>`\]       | :ref:`collide_shape<class_PhysicsDirectSpaceState2D_method_collide_shape>`\ (\ parameters\: :ref:`PhysicsShapeQueryParameters2D<class_PhysicsShapeQueryParameters2D>`, max_results\: :ref:`int<class_int>` = 32\ )     |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Dictionary<class_Dictionary>`                              | :ref:`get_rest_info<class_PhysicsDirectSpaceState2D_method_get_rest_info>`\ (\ parameters\: :ref:`PhysicsShapeQueryParameters2D<class_PhysicsShapeQueryParameters2D>`\ )                                               |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Dictionary<class_Dictionary>`\] | :ref:`intersect_point<class_PhysicsDirectSpaceState2D_method_intersect_point>`\ (\ parameters\: :ref:`PhysicsPointQueryParameters2D<class_PhysicsPointQueryParameters2D>`, max_results\: :ref:`int<class_int>` = 32\ ) |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Dictionary<class_Dictionary>`                              | :ref:`intersect_ray<class_PhysicsDirectSpaceState2D_method_intersect_ray>`\ (\ parameters\: :ref:`PhysicsRayQueryParameters2D<class_PhysicsRayQueryParameters2D>`\ )                                                   |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Dictionary<class_Dictionary>`\] | :ref:`intersect_shape<class_PhysicsDirectSpaceState2D_method_intersect_shape>`\ (\ parameters\: :ref:`PhysicsShapeQueryParameters2D<class_PhysicsShapeQueryParameters2D>`, max_results\: :ref:`int<class_int>` = 32\ ) |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions





Checks how far a [Shape2D](class_shape2d.md) can move without colliding. All the parameters for the query, including the shape and the motion, are supplied through a [PhysicsShapeQueryParameters2D](class_physicsshapequeryparameters2d.md) object.

Returns an array with the safe and unsafe proportions (between 0 and 1) of the motion. The safe proportion is the maximum fraction of the motion that can be made without a collision. The unsafe proportion is the minimum fraction of the distance that must be moved for a collision. If no collision is detected a result of `[1.0, 1.0]` will be returned.

**Note:** Any [Shape2D](class_shape2d.md)\ s that the shape is already colliding with e.g. inside of, will be ignored. Use `collide_shape()` to determine the [Shape2D](class_shape2d.md)\ s that the shape is already colliding with.


----




Checks the intersections of a shape, given through a [PhysicsShapeQueryParameters2D](class_physicsshapequeryparameters2d.md) object, against the space. The resulting array contains a list of points where the shape intersects another. Like with `intersect_shape()`, the number of returned results can be limited to save processing time.

Returned points are a list of pairs of contact points. For each pair the first one is in the shape passed in [PhysicsShapeQueryParameters2D](class_physicsshapequeryparameters2d.md) object, second one is in the collided shape from the physics space.


----




Checks the intersections of a shape, given through a [PhysicsShapeQueryParameters2D](class_physicsshapequeryparameters2d.md) object, against the space. If it collides with more than one shape, the nearest one is selected. The returned object is a dictionary containing the following fields:

\ `collider_id`: The colliding object's ID.

\ `linear_velocity`: The colliding object's velocity [Vector2](class_vector2.md). If the object is an [Area2D](class_area2d.md), the result is `(0, 0)`.

\ `normal`: The collision normal of the query shape at the intersection point, pointing away from the intersecting object.

\ `point`: The intersection point.

\ `rid`: The intersecting object's [RID](class_rid.md).

\ `shape`: The shape index of the colliding shape.

If the shape did not intersect anything, then an empty dictionary is returned instead.


----




Checks whether a point is inside any solid shape. Position and other parameters are defined through [PhysicsPointQueryParameters2D](class_physicspointqueryparameters2d.md). The shapes the point is inside of are returned in an array containing dictionaries with the following fields:

\ `collider`: The colliding object.

\ `collider_id`: The colliding object's ID.

\ `rid`: The intersecting object's [RID](class_rid.md).

\ `shape`: The shape index of the colliding shape.

The number of intersections can be limited with the `max_results` parameter, to reduce the processing time.

**Note:** [ConcavePolygonShape2D](class_concavepolygonshape2d.md)\ s and [CollisionPolygon2D](class_collisionpolygon2d.md)\ s in `Segments` build mode are not solid shapes. Therefore, they will not be detected.


----




Intersects a ray in a given space. Ray position and other parameters are defined through [PhysicsRayQueryParameters2D](class_physicsrayqueryparameters2d.md). The returned object is a dictionary with the following fields:

\ `collider`: The colliding object.

\ `collider_id`: The colliding object's ID.

\ `normal`: The object's surface normal at the intersection point, or `Vector2(0, 0)` if the ray starts inside the shape and [PhysicsRayQueryParameters2D.hit_from_inside](class_physicsrayqueryparameters2d.md) is `true`.

\ `position`: The intersection point.

\ `rid`: The intersecting object's [RID](class_rid.md).

\ `shape`: The shape index of the colliding shape.

If the ray did not intersect anything, then an empty dictionary is returned instead.


----




Checks the intersections of a shape, given through a [PhysicsShapeQueryParameters2D](class_physicsshapequeryparameters2d.md) object, against the space. The intersected shapes are returned in an array containing dictionaries with the following fields:

\ `collider`: The colliding object.

\ `collider_id`: The colliding object's ID.

\ `rid`: The intersecting object's [RID](class_rid.md).

\ `shape`: The shape index of the colliding shape.

The number of intersections can be limited with the `max_results` parameter, to reduce the processing time.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [Object](class_object.md) · [PhysicsDirectSpaceState2DExtension](class_physicsdirectspacestate2dextension.md) · [PhysicsServer2D](class_physicsserver2d.md) · [PackedFloat32Array](class_packedfloat32array.md) · [PhysicsShapeQueryParameters2D](class_physicsshapequeryparameters2d.md) · [Array](class_array.md) · [Vector2](class_vector2.md) · [int](class_int.md) · [Dictionary](class_dictionary.md) · [PhysicsPointQueryParameters2D](class_physicspointqueryparameters2d.md) · [PhysicsRayQueryParameters2D](class_physicsrayqueryparameters2d.md) · [Shape2D](class_shape2d.md) · [Area2D](class_area2d.md) · [RID](class_rid.md) · [ConcavePolygonShape2D](class_concavepolygonshape2d.md) · [CollisionPolygon2D](class_collisionpolygon2d.md) · [Physics introduction](../tutorials/physics/physics_introduction.md) · [Ray-casting](../tutorials/physics/ray-casting.md)
