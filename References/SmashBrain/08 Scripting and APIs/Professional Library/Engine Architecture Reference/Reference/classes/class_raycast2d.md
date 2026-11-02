---
title: "Godot 4.7 - RayCast2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_raycast2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_raycast2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_raycast2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# RayCast2D


**Inherits:** [Node2D](class_node2d.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A ray in 2D space, used to find the first collision object it intersects.



## Description


A raycast represents a ray from its origin to its `target_position` that finds the closest object along its path, if it intersects any.

**RayCast2D** can ignore some objects by adding them to an exception list, by making its detection reporting ignore [Area2D](class_area2d.md)\ s (`collide_with_areas`) or [PhysicsBody2D](class_physicsbody2d.md)\ s (`collide_with_bodies`), or by configuring physics layers.

**RayCast2D** calculates intersection every physics frame, and it holds the result until the next physics frame. For an immediate raycast, or if you want to configure a **RayCast2D** multiple times within the same physics frame, use `force_raycast_update()`.

To sweep over a region of 2D space, you can approximate the region with multiple **RayCast2D**\ s or use [ShapeCast2D](class_shapecast2d.md).



## Tutorials


- [Ray-casting](../tutorials/physics/ray-casting.md)



## Properties




```text
+-------------------------------+--------------------------------------------------------------------------+--------------------+
| :ref:`bool<class_bool>`       | :ref:`collide_with_areas<class_RayCast2D_property_collide_with_areas>`   | ``false``          |
+-------------------------------+--------------------------------------------------------------------------+--------------------+
| :ref:`bool<class_bool>`       | :ref:`collide_with_bodies<class_RayCast2D_property_collide_with_bodies>` | ``true``           |
+-------------------------------+--------------------------------------------------------------------------+--------------------+
| :ref:`int<class_int>`         | :ref:`collision_mask<class_RayCast2D_property_collision_mask>`           | ``1``              |
+-------------------------------+--------------------------------------------------------------------------+--------------------+
| :ref:`bool<class_bool>`       | :ref:`enabled<class_RayCast2D_property_enabled>`                         | ``true``           |
+-------------------------------+--------------------------------------------------------------------------+--------------------+
| :ref:`bool<class_bool>`       | :ref:`exclude_parent<class_RayCast2D_property_exclude_parent>`           | ``true``           |
+-------------------------------+--------------------------------------------------------------------------+--------------------+
| :ref:`bool<class_bool>`       | :ref:`hit_from_inside<class_RayCast2D_property_hit_from_inside>`         | ``false``          |
+-------------------------------+--------------------------------------------------------------------------+--------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`target_position<class_RayCast2D_property_target_position>`         | ``Vector2(0, 50)`` |
+-------------------------------+--------------------------------------------------------------------------+--------------------+
```




## Methods




```text
+-------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`add_exception<class_RayCast2D_method_add_exception>`\ (\ node\: :ref:`CollisionObject2D<class_CollisionObject2D>`\ )                                    |
+-------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`add_exception_rid<class_RayCast2D_method_add_exception_rid>`\ (\ rid\: :ref:`RID<class_RID>`\ )                                                         |
+-------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`clear_exceptions<class_RayCast2D_method_clear_exceptions>`\ (\ )                                                                                        |
+-------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`force_raycast_update<class_RayCast2D_method_force_raycast_update>`\ (\ )                                                                                |
+-------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Object<class_Object>`   | :ref:`get_collider<class_RayCast2D_method_get_collider>`\ (\ ) |const|                                                                                        |
+-------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`RID<class_RID>`         | :ref:`get_collider_rid<class_RayCast2D_method_get_collider_rid>`\ (\ ) |const|                                                                                |
+-------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`         | :ref:`get_collider_shape<class_RayCast2D_method_get_collider_shape>`\ (\ ) |const|                                                                            |
+-------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`       | :ref:`get_collision_mask_value<class_RayCast2D_method_get_collision_mask_value>`\ (\ layer_number\: :ref:`int<class_int>`\ ) |const|                          |
+-------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`get_collision_normal<class_RayCast2D_method_get_collision_normal>`\ (\ ) |const|                                                                        |
+-------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`get_collision_point<class_RayCast2D_method_get_collision_point>`\ (\ ) |const|                                                                          |
+-------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`       | :ref:`is_colliding<class_RayCast2D_method_is_colliding>`\ (\ ) |const|                                                                                        |
+-------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`remove_exception<class_RayCast2D_method_remove_exception>`\ (\ node\: :ref:`CollisionObject2D<class_CollisionObject2D>`\ )                              |
+-------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`remove_exception_rid<class_RayCast2D_method_remove_exception_rid>`\ (\ rid\: :ref:`RID<class_RID>`\ )                                                   |
+-------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`set_collision_mask_value<class_RayCast2D_method_set_collision_mask_value>`\ (\ layer_number\: :ref:`int<class_int>`, value\: :ref:`bool<class_bool>`\ ) |
+-------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_collide_with_areas**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_collide_with_areas_enabled**\ (\ )

If `true`, collisions with [Area2D](class_area2d.md)\ s will be reported.


----





- |void| **set_collide_with_bodies**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_collide_with_bodies_enabled**\ (\ )

If `true`, collisions with [PhysicsBody2D](class_physicsbody2d.md)\ s will be reported.


----





- |void| **set_collision_mask**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_collision_mask**\ (\ )

The ray's collision mask. Only objects in at least one collision layer enabled in the mask will be detected. See `Collision layers and masks <../tutorials/physics/physics_introduction.html#collision-layers-and-masks>`__ in the documentation for more information.


----





- |void| **set_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_enabled**\ (\ )

If `true`, collisions will be reported.


----





- |void| **set_exclude_parent_body**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_exclude_parent_body**\ (\ )

If `true`, this raycast will not report collisions with its parent node. This property only has an effect if the parent node is a [CollisionObject2D](class_collisionobject2d.md). See also [Node.get_parent()](class_node.md) and `add_exception()`.


----





- |void| **set_hit_from_inside**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_hit_from_inside_enabled**\ (\ )

If `true`, the ray will detect a hit when starting inside shapes. In this case the collision normal will be `Vector2(0, 0)`. Does not affect concave polygon shapes.


----





- |void| **set_target_position**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_target_position**\ (\ )

The ray's destination point, relative to this raycast's [Node2D.position](class_node2d.md).


----



## Method Descriptions




|void| **add_exception**\ (\ node\: [CollisionObject2D](class_collisionobject2d.md)\ ) `🔗`

Adds a collision exception so the ray does not report collisions with the specified `node`.


----



|void| **add_exception_rid**\ (\ rid\: [RID](class_rid.md)\ ) `🔗`

Adds a collision exception so the ray does not report collisions with the specified [RID](class_rid.md).


----



|void| **clear_exceptions**\ (\ ) `🔗`

Removes all collision exceptions for this ray.


----



|void| **force_raycast_update**\ (\ ) `🔗`

Updates the collision information for the ray immediately, without waiting for the next `_physics_process` call. Use this method, for example, when the ray or its parent has changed state.

**Note:** `enabled` does not need to be `true` for this to work.


----




Returns the first object that the ray intersects, or `null` if no object is intersecting the ray (i.e. `is_colliding()` returns `false`).

**Note:** This object is not guaranteed to be a [CollisionObject2D](class_collisionobject2d.md). For example, if the ray intersects a [TileMapLayer](class_tilemaplayer.md), the method will return a [TileMapLayer](class_tilemaplayer.md) instance.


----




Returns the [RID](class_rid.md) of the first object that the ray intersects, or an empty [RID](class_rid.md) if no object is intersecting the ray (i.e. `is_colliding()` returns `false`).


----




Returns the shape ID of the first object that the ray intersects, or `0` if no object is intersecting the ray (i.e. `is_colliding()` returns `false`).

To get the intersected shape node, for a [CollisionObject2D](class_collisionobject2d.md) target, use:




```gdscript
var target = get_collider() # A CollisionObject2D.
var shape_id = get_collider_shape() # The shape index in the collider.
var owner_id = target.shape_find_owner(shape_id) # The owner ID in the collider.
var shape = target.shape_owner_get_owner(owner_id)
```


```csharp
var target = (CollisionObject2D)GetCollider(); // A CollisionObject2D.
var shapeId = GetColliderShape(); // The shape index in the collider.
var ownerId = target.ShapeFindOwner(shapeId); // The owner ID in the collider.
var shape = target.ShapeOwnerGetOwner(ownerId);
```


----




Returns whether or not the specified layer of the `collision_mask` is enabled, given a `layer_number` between 1 and 32.


----




Returns the normal of the intersecting object's shape at the collision point, or `Vector2(0, 0)` if the ray starts inside the shape and `hit_from_inside` is `true`.

**Note:** Check that `is_colliding()` returns `true` before calling this method to ensure the returned normal is valid and up-to-date.


----




Returns the collision point at which the ray intersects the closest object, in the global coordinate system. If `hit_from_inside` is `true` and the ray starts inside of a collision shape, this function will return the origin point of the ray.

**Note:** Check that `is_colliding()` returns `true` before calling this method to ensure the returned point is valid and up-to-date.


----




Returns whether any object is intersecting with the ray's vector (considering the vector length).


----



|void| **remove_exception**\ (\ node\: [CollisionObject2D](class_collisionobject2d.md)\ ) `🔗`

Removes a collision exception so the ray can report collisions with the specified `node`.


----



|void| **remove_exception_rid**\ (\ rid\: [RID](class_rid.md)\ ) `🔗`

Removes a collision exception so the ray can report collisions with the specified [RID](class_rid.md).


----



|void| **set_collision_mask_value**\ (\ layer_number\: [int](class_int.md), value\: [bool](class_bool.md)\ ) `🔗`

Based on `value`, enables or disables the specified layer in the `collision_mask`, given a `layer_number` between 1 and 32.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [Node2D](class_node2d.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [Area2D](class_area2d.md) · [PhysicsBody2D](class_physicsbody2d.md) · [ShapeCast2D](class_shapecast2d.md) · [bool](class_bool.md) · [int](class_int.md) · [Vector2](class_vector2.md) · [CollisionObject2D](class_collisionobject2d.md) · [RID](class_rid.md) · [TileMapLayer](class_tilemaplayer.md) · [Ray-casting](../tutorials/physics/ray-casting.md)
