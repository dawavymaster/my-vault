---
title: "Godot 4.7 - PhysicsTestMotionResult2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_physicstestmotionresult2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_physicstestmotionresult2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_physicstestmotionresult2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# PhysicsTestMotionResult2D


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Describes the motion and collision result from [PhysicsServer2D.body_test_motion()](class_physicsserver2d.md).



## Description


Describes the motion and collision result from [PhysicsServer2D.body_test_motion()](class_physicsserver2d.md).



## Methods




```text
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------+
| :ref:`Object<class_Object>`   | :ref:`get_collider<class_PhysicsTestMotionResult2D_method_get_collider>`\ (\ ) |const|                                   |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`         | :ref:`get_collider_id<class_PhysicsTestMotionResult2D_method_get_collider_id>`\ (\ ) |const|                             |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------+
| :ref:`RID<class_RID>`         | :ref:`get_collider_rid<class_PhysicsTestMotionResult2D_method_get_collider_rid>`\ (\ ) |const|                           |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`         | :ref:`get_collider_shape<class_PhysicsTestMotionResult2D_method_get_collider_shape>`\ (\ ) |const|                       |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`get_collider_velocity<class_PhysicsTestMotionResult2D_method_get_collider_velocity>`\ (\ ) |const|                 |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`     | :ref:`get_collision_depth<class_PhysicsTestMotionResult2D_method_get_collision_depth>`\ (\ ) |const|                     |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`         | :ref:`get_collision_local_shape<class_PhysicsTestMotionResult2D_method_get_collision_local_shape>`\ (\ ) |const|         |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`get_collision_normal<class_PhysicsTestMotionResult2D_method_get_collision_normal>`\ (\ ) |const|                   |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`get_collision_point<class_PhysicsTestMotionResult2D_method_get_collision_point>`\ (\ ) |const|                     |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`     | :ref:`get_collision_safe_fraction<class_PhysicsTestMotionResult2D_method_get_collision_safe_fraction>`\ (\ ) |const|     |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`     | :ref:`get_collision_unsafe_fraction<class_PhysicsTestMotionResult2D_method_get_collision_unsafe_fraction>`\ (\ ) |const| |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`get_remainder<class_PhysicsTestMotionResult2D_method_get_remainder>`\ (\ ) |const|                                 |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`get_travel<class_PhysicsTestMotionResult2D_method_get_travel>`\ (\ ) |const|                                       |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions





Returns the colliding body's attached [Object](class_object.md), if a collision occurred.


----




Returns the unique instance ID of the colliding body's attached [Object](class_object.md), if a collision occurred. See [Object.get_instance_id()](class_object.md).


----




Returns the colliding body's [RID](class_rid.md) used by the [PhysicsServer2D](class_physicsserver2d.md), if a collision occurred.


----




Returns the colliding body's shape index, if a collision occurred. See [CollisionObject2D](class_collisionobject2d.md).


----




Returns the colliding body's velocity, if a collision occurred.


----




Returns the length of overlap along the collision normal, if a collision occurred.


----




Returns the moving object's colliding shape, if a collision occurred.


----




Returns the colliding body's shape's normal at the point of collision, if a collision occurred.


----




Returns the point of collision in global coordinates, if a collision occurred.


----




Returns the maximum fraction of the motion that can occur without a collision, between `0` and `1`.


----




Returns the minimum fraction of the motion needed to collide, if a collision occurred, between `0` and `1`.


----




Returns the moving object's remaining movement vector.


----




Returns the moving object's travel before collision.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [PhysicsServer2D](class_physicsserver2d.md) · [int](class_int.md) · [RID](class_rid.md) · [Vector2](class_vector2.md) · [float](class_float.md) · [CollisionObject2D](class_collisionobject2d.md)
