---
title: "Godot 4.7 - ShapeCast3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_shapecast3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_shapecast3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_shapecast3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ShapeCast3D


**Inherits:** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A 3D shape that sweeps a region of space to detect [CollisionObject3D](class_collisionobject3d.md)\ s.



## Description


Shape casting allows to detect collision objects by sweeping its `shape` along the cast direction determined by `target_position`. This is similar to [RayCast3D](class_raycast3d.md), but it allows for sweeping a region of space, rather than just a straight line. **ShapeCast3D** can detect multiple collision objects. It is useful for things like wide laser beams or snapping a simple shape to a floor.

Immediate collision overlaps can be done with the `target_position` set to `Vector3(0, 0, 0)` and by calling `force_shapecast_update()` within the same physics frame. This helps to overcome some limitations of [Area3D](class_area3d.md) when used as an instantaneous detection area, as collision information isn't immediately available to it.

**Note:** Shape casting is more computationally expensive than ray casting.



## Properties




```text
+-------------------------------+--------------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`       | :ref:`collide_with_areas<class_ShapeCast3D_property_collide_with_areas>`             | ``false``             |
+-------------------------------+--------------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`       | :ref:`collide_with_bodies<class_ShapeCast3D_property_collide_with_bodies>`           | ``true``              |
+-------------------------------+--------------------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`         | :ref:`collision_mask<class_ShapeCast3D_property_collision_mask>`                     | ``1``                 |
+-------------------------------+--------------------------------------------------------------------------------------+-----------------------+
| :ref:`Array<class_Array>`     | :ref:`collision_result<class_ShapeCast3D_property_collision_result>`                 | ``[]``                |
+-------------------------------+--------------------------------------------------------------------------------------+-----------------------+
| :ref:`Color<class_Color>`     | :ref:`debug_shape_custom_color<class_ShapeCast3D_property_debug_shape_custom_color>` | ``Color(0, 0, 0, 1)`` |
+-------------------------------+--------------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`       | :ref:`enabled<class_ShapeCast3D_property_enabled>`                                   | ``true``              |
+-------------------------------+--------------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`       | :ref:`exclude_parent<class_ShapeCast3D_property_exclude_parent>`                     | ``true``              |
+-------------------------------+--------------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`     | :ref:`margin<class_ShapeCast3D_property_margin>`                                     | ``0.0``               |
+-------------------------------+--------------------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`         | :ref:`max_results<class_ShapeCast3D_property_max_results>`                           | ``32``                |
+-------------------------------+--------------------------------------------------------------------------------------+-----------------------+
| :ref:`Shape3D<class_Shape3D>` | :ref:`shape<class_ShapeCast3D_property_shape>`                                       |                       |
+-------------------------------+--------------------------------------------------------------------------------------+-----------------------+
| :ref:`Vector3<class_Vector3>` | :ref:`target_position<class_ShapeCast3D_property_target_position>`                   | ``Vector3(0, -1, 0)`` |
+-------------------------------+--------------------------------------------------------------------------------------+-----------------------+
```




## Methods




```text
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`add_exception<class_ShapeCast3D_method_add_exception>`\ (\ node\: :ref:`CollisionObject3D<class_CollisionObject3D>`\ )                                    |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`add_exception_rid<class_ShapeCast3D_method_add_exception_rid>`\ (\ rid\: :ref:`RID<class_RID>`\ )                                                         |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`clear_exceptions<class_ShapeCast3D_method_clear_exceptions>`\ (\ )                                                                                        |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`force_shapecast_update<class_ShapeCast3D_method_force_shapecast_update>`\ (\ )                                                                            |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`     | :ref:`get_closest_collision_safe_fraction<class_ShapeCast3D_method_get_closest_collision_safe_fraction>`\ (\ ) |const|                                          |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`     | :ref:`get_closest_collision_unsafe_fraction<class_ShapeCast3D_method_get_closest_collision_unsafe_fraction>`\ (\ ) |const|                                      |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Object<class_Object>`   | :ref:`get_collider<class_ShapeCast3D_method_get_collider>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                         |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`RID<class_RID>`         | :ref:`get_collider_rid<class_ShapeCast3D_method_get_collider_rid>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                 |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`         | :ref:`get_collider_shape<class_ShapeCast3D_method_get_collider_shape>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                             |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`         | :ref:`get_collision_count<class_ShapeCast3D_method_get_collision_count>`\ (\ ) |const|                                                                          |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`       | :ref:`get_collision_mask_value<class_ShapeCast3D_method_get_collision_mask_value>`\ (\ layer_number\: :ref:`int<class_int>`\ ) |const|                          |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>` | :ref:`get_collision_normal<class_ShapeCast3D_method_get_collision_normal>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                         |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>` | :ref:`get_collision_point<class_ShapeCast3D_method_get_collision_point>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                           |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`       | :ref:`is_colliding<class_ShapeCast3D_method_is_colliding>`\ (\ ) |const|                                                                                        |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`remove_exception<class_ShapeCast3D_method_remove_exception>`\ (\ node\: :ref:`CollisionObject3D<class_CollisionObject3D>`\ )                              |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`remove_exception_rid<class_ShapeCast3D_method_remove_exception_rid>`\ (\ rid\: :ref:`RID<class_RID>`\ )                                                   |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`resource_changed<class_ShapeCast3D_method_resource_changed>`\ (\ resource\: :ref:`Resource<class_Resource>`\ )                                            |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`set_collision_mask_value<class_ShapeCast3D_method_set_collision_mask_value>`\ (\ layer_number\: :ref:`int<class_int>`, value\: :ref:`bool<class_bool>`\ ) |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_collide_with_areas**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_collide_with_areas_enabled**\ (\ )

If `true`, collisions with [Area3D](class_area3d.md)\ s will be reported.


----





- |void| **set_collide_with_bodies**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_collide_with_bodies_enabled**\ (\ )

If `true`, collisions with [PhysicsBody3D](class_physicsbody3d.md)\ s will be reported.


----





- |void| **set_collision_mask**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_collision_mask**\ (\ )

The shape's collision mask. Only objects in at least one collision layer enabled in the mask will be detected. See `Collision layers and masks <../tutorials/physics/physics_introduction.html#collision-layers-and-masks>`__ in the documentation for more information.


----





- [Array](class_array.md) **get_collision_result**\ (\ )

Returns the complete collision information from the collision sweep. The data returned is the same as in the [PhysicsDirectSpaceState3D.get_rest_info()](class_physicsdirectspacestate3d.md) method.


----





- |void| **set_debug_shape_custom_color**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_debug_shape_custom_color**\ (\ )

The custom color to use to draw the shape in the editor and at run-time if **Visible Collision Shapes** is enabled in the **Debug** menu. This color will be highlighted at run-time if the **ShapeCast3D** is colliding with something.

If set to `Color(0.0, 0.0, 0.0)` (by default), the color set in [ProjectSettings.debug/shapes/collision/shape_color](class_projectsettings.md) is used.


----





- |void| **set_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_enabled**\ (\ )

If `true`, collisions will be reported.


----





- |void| **set_exclude_parent_body**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_exclude_parent_body**\ (\ )

If `true`, the parent node will be excluded from collision detection.


----





- |void| **set_margin**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_margin**\ (\ )

The collision margin for the shape. A larger margin helps detecting collisions more consistently, at the cost of precision.


----





- |void| **set_max_results**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_max_results**\ (\ )

The number of intersections can be limited with this parameter, to reduce the processing time.


----





- |void| **set_shape**\ (\ value\: [Shape3D](class_shape3d.md)\ )
- [Shape3D](class_shape3d.md) **get_shape**\ (\ )

The shape to be used for collision queries.


----





- |void| **set_target_position**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_target_position**\ (\ )

The shape's destination point, relative to this node's [Node3D.position](class_node3d.md).


----



## Method Descriptions




|void| **add_exception**\ (\ node\: [CollisionObject3D](class_collisionobject3d.md)\ ) `🔗`

Adds a collision exception so the shape does not report collisions with the specified node.


----



|void| **add_exception_rid**\ (\ rid\: [RID](class_rid.md)\ ) `🔗`

Adds a collision exception so the shape does not report collisions with the specified [RID](class_rid.md).


----



|void| **clear_exceptions**\ (\ ) `🔗`

Removes all collision exceptions for this shape.


----



|void| **force_shapecast_update**\ (\ ) `🔗`

Updates the collision information for the shape immediately, without waiting for the next `_physics_process` call. Use this method, for example, when the shape or its parent has changed state.

**Note:** Setting `enabled` to `true` is not required for this to work.


----




Returns the fraction from this cast's origin to its `target_position` of how far the shape can move without triggering a collision, as a value between `0.0` and `1.0`.


----




Returns the fraction from this cast's origin to its `target_position` of how far the shape must move to trigger a collision, as a value between `0.0` and `1.0`.

In ideal conditions this would be the same as `get_closest_collision_safe_fraction()`, however shape casting is calculated in discrete steps, so the precise point of collision can occur between two calculated positions.


----




Returns the collided [Object](class_object.md) of one of the multiple collisions at `index`, or `null` if no object is intersecting the shape (i.e. `is_colliding()` returns `false`).


----




Returns the [RID](class_rid.md) of the collided object of one of the multiple collisions at `index`.


----




Returns the shape ID of the colliding shape of one of the multiple collisions at `index`, or `0` if no object is intersecting the shape (i.e. `is_colliding()` returns `false`).


----




The number of collisions detected at the point of impact. Use this to iterate over multiple collisions as provided by `get_collider()`, `get_collider_shape()`, `get_collision_point()`, and `get_collision_normal()` methods.


----




Returns whether or not the specified layer of the `collision_mask` is enabled, given a `layer_number` between 1 and 32.


----




Returns the normal of one of the multiple collisions at `index` of the intersecting object.


----




Returns the collision point of one of the multiple collisions at `index` where the shape intersects the colliding object.

**Note:** This point is in the **global** coordinate system.


----




Returns whether any object is intersecting with the shape's vector (considering the vector length).


----



|void| **remove_exception**\ (\ node\: [CollisionObject3D](class_collisionobject3d.md)\ ) `🔗`

Removes a collision exception so the shape does report collisions with the specified node.


----



|void| **remove_exception_rid**\ (\ rid\: [RID](class_rid.md)\ ) `🔗`

Removes a collision exception so the shape does report collisions with the specified [RID](class_rid.md).


----



|void| **resource_changed**\ (\ resource\: [Resource](class_resource.md)\ ) `🔗`

**Deprecated:** Use [Resource.changed](class_resource.md) instead.

This method does nothing.


----



|void| **set_collision_mask_value**\ (\ layer_number\: [int](class_int.md), value\: [bool](class_bool.md)\ ) `🔗`

Based on `value`, enables or disables the specified layer in the `collision_mask`, given a `layer_number` between 1 and 32.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [CollisionObject3D](class_collisionobject3d.md) · [RayCast3D](class_raycast3d.md) · [Area3D](class_area3d.md) · [bool](class_bool.md) · [int](class_int.md) · [Array](class_array.md) · [Color](class_color.md) · [float](class_float.md) · [Shape3D](class_shape3d.md) · [Vector3](class_vector3.md) · [RID](class_rid.md) · [Resource](class_resource.md) · [PhysicsBody3D](class_physicsbody3d.md) · [PhysicsDirectSpaceState3D](class_physicsdirectspacestate3d.md) · [ProjectSettings](class_projectsettings.md)
