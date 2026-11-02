---
title: "Godot 4.7 - KinematicCollision2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_kinematiccollision2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_kinematiccollision2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_kinematiccollision2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# KinematicCollision2D


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Holds collision data from the movement of a [PhysicsBody2D](class_physicsbody2d.md).



## Description


Holds collision data from the movement of a [PhysicsBody2D](class_physicsbody2d.md), usually from [PhysicsBody2D.move_and_collide()](class_physicsbody2d.md). When a [PhysicsBody2D](class_physicsbody2d.md) is moved, it stops if it detects a collision with another body. If a collision is detected, a **KinematicCollision2D** object is returned.

The collision data includes the colliding object, the remaining motion, and the collision position. This data can be used to determine a custom response to the collision.



## Methods




```text
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`     | :ref:`get_angle<class_KinematicCollision2D_method_get_angle>`\ (\ up_direction\: :ref:`Vector2<class_Vector2>` = Vector2(0, -1)\ ) |const| |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Object<class_Object>`   | :ref:`get_collider<class_KinematicCollision2D_method_get_collider>`\ (\ ) |const|                                                          |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`         | :ref:`get_collider_id<class_KinematicCollision2D_method_get_collider_id>`\ (\ ) |const|                                                    |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`RID<class_RID>`         | :ref:`get_collider_rid<class_KinematicCollision2D_method_get_collider_rid>`\ (\ ) |const|                                                  |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Object<class_Object>`   | :ref:`get_collider_shape<class_KinematicCollision2D_method_get_collider_shape>`\ (\ ) |const|                                              |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`         | :ref:`get_collider_shape_index<class_KinematicCollision2D_method_get_collider_shape_index>`\ (\ ) |const|                                  |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`get_collider_velocity<class_KinematicCollision2D_method_get_collider_velocity>`\ (\ ) |const|                                        |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`     | :ref:`get_depth<class_KinematicCollision2D_method_get_depth>`\ (\ ) |const|                                                                |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Object<class_Object>`   | :ref:`get_local_shape<class_KinematicCollision2D_method_get_local_shape>`\ (\ ) |const|                                                    |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`get_normal<class_KinematicCollision2D_method_get_normal>`\ (\ ) |const|                                                              |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`get_position<class_KinematicCollision2D_method_get_position>`\ (\ ) |const|                                                          |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`get_remainder<class_KinematicCollision2D_method_get_remainder>`\ (\ ) |const|                                                        |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`get_travel<class_KinematicCollision2D_method_get_travel>`\ (\ ) |const|                                                              |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions





Returns the collision angle according to `up_direction`, which is [Vector2.UP](class_vector2.md) by default. This value is always positive.


----




Returns the colliding body's attached [Object](class_object.md).


----




Returns the unique instance ID of the colliding body's attached [Object](class_object.md). See [Object.get_instance_id()](class_object.md).


----




Returns the colliding body's [RID](class_rid.md) used by the [PhysicsServer2D](class_physicsserver2d.md).


----




Returns the colliding body's shape.


----




Returns the colliding body's shape index. See [CollisionObject2D](class_collisionobject2d.md).


----




Returns the colliding body's velocity.


----




Returns the colliding body's length of overlap along the collision normal.


----




Returns the moving object's colliding shape.


----




Returns the colliding body's shape's normal at the point of collision.


----




Returns the point of collision in global coordinates.


----




Returns the moving object's remaining movement vector.


----




Returns the moving object's travel before collision.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [PhysicsBody2D](class_physicsbody2d.md) · [float](class_float.md) · [Vector2](class_vector2.md) · [int](class_int.md) · [RID](class_rid.md) · [PhysicsServer2D](class_physicsserver2d.md) · [CollisionObject2D](class_collisionobject2d.md)
