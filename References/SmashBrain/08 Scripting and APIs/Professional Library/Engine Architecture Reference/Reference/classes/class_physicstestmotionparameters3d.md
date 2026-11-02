---
title: "Godot 4.7 - PhysicsTestMotionParameters3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_physicstestmotionparameters3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_physicstestmotionparameters3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_physicstestmotionparameters3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# PhysicsTestMotionParameters3D


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Provides parameters for [PhysicsServer3D.body_test_motion()](class_physicsserver3d.md).



## Description


By changing various properties of this object, such as the motion, you can configure the parameters for [PhysicsServer3D.body_test_motion()](class_physicsserver3d.md).



## Properties




```text
+----------------------------------------------------+----------------------------------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`bool<class_bool>`                            | :ref:`collide_separation_ray<class_PhysicsTestMotionParameters3D_property_collide_separation_ray>` | ``false``                                           |
+----------------------------------------------------+----------------------------------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`RID<class_RID>`\] | :ref:`exclude_bodies<class_PhysicsTestMotionParameters3D_property_exclude_bodies>`                 | ``[]``                                              |
+----------------------------------------------------+----------------------------------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`int<class_int>`\] | :ref:`exclude_objects<class_PhysicsTestMotionParameters3D_property_exclude_objects>`               | ``[]``                                              |
+----------------------------------------------------+----------------------------------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>`              | :ref:`from<class_PhysicsTestMotionParameters3D_property_from>`                                     | ``Transform3D(1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0)`` |
+----------------------------------------------------+----------------------------------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`float<class_float>`                          | :ref:`margin<class_PhysicsTestMotionParameters3D_property_margin>`                                 | ``0.001``                                           |
+----------------------------------------------------+----------------------------------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`int<class_int>`                              | :ref:`max_collisions<class_PhysicsTestMotionParameters3D_property_max_collisions>`                 | ``1``                                               |
+----------------------------------------------------+----------------------------------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                      | :ref:`motion<class_PhysicsTestMotionParameters3D_property_motion>`                                 | ``Vector3(0, 0, 0)``                                |
+----------------------------------------------------+----------------------------------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`bool<class_bool>`                            | :ref:`recovery_as_collision<class_PhysicsTestMotionParameters3D_property_recovery_as_collision>`   | ``false``                                           |
+----------------------------------------------------+----------------------------------------------------------------------------------------------------+-----------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_collide_separation_ray_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_collide_separation_ray_enabled**\ (\ )

If set to `true`, shapes of type [PhysicsServer3D.SHAPE_SEPARATION_RAY](class_physicsserver3d.md) are used to detect collisions and can stop the motion. Can be useful when snapping to the ground.

If set to `false`, shapes of type [PhysicsServer3D.SHAPE_SEPARATION_RAY](class_physicsserver3d.md) are only used for separation when overlapping with other bodies. That's the main use for separation ray shapes.


----





- |void| **set_exclude_bodies**\ (\ value\: [Array](class_array.md)\[[RID](class_rid.md)\]\ )
- [Array](class_array.md)\[[RID](class_rid.md)\] **get_exclude_bodies**\ (\ )

Optional array of body [RID](class_rid.md) to exclude from collision. Use [CollisionObject3D.get_rid()](class_collisionobject3d.md) to get the [RID](class_rid.md) associated with a [CollisionObject3D](class_collisionobject3d.md)-derived node.


----





- |void| **set_exclude_objects**\ (\ value\: [Array](class_array.md)\[[int](class_int.md)\]\ )
- [Array](class_array.md)\[[int](class_int.md)\] **get_exclude_objects**\ (\ )

Optional array of object unique instance ID to exclude from collision. See [Object.get_instance_id()](class_object.md).


----





- |void| **set_from**\ (\ value\: [Transform3D](class_transform3d.md)\ )
- [Transform3D](class_transform3d.md) **get_from**\ (\ )

Transform in global space where the motion should start. Usually set to [Node3D.global_transform](class_node3d.md) for the current body's transform.


----





- |void| **set_margin**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_margin**\ (\ )

Increases the size of the shapes involved in the collision detection.


----





- |void| **set_max_collisions**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_max_collisions**\ (\ )

Maximum number of returned collisions, between `1` and `32`. Always returns the deepest detected collisions.


----





- |void| **set_motion**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_motion**\ (\ )

Motion vector to define the length and direction of the motion to test.


----





- |void| **set_recovery_as_collision_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_recovery_as_collision_enabled**\ (\ )

If set to `true`, any depenetration from the recovery phase is reported as a collision; this is used e.g. by [CharacterBody3D](class_characterbody3d.md) for improving floor detection during floor snapping.

If set to `false`, only collisions resulting from the motion are reported, which is generally the desired behavior.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [PhysicsServer3D](class_physicsserver3d.md) · [bool](class_bool.md) · [Array](class_array.md) · [RID](class_rid.md) · [int](class_int.md) · [Transform3D](class_transform3d.md) · [float](class_float.md) · [Vector3](class_vector3.md) · [CollisionObject3D](class_collisionobject3d.md) · [Node3D](class_node3d.md) · [CharacterBody3D](class_characterbody3d.md)
