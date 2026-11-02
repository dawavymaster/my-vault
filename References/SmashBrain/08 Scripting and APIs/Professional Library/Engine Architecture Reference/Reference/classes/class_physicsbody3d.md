---
title: "Godot 4.7 - PhysicsBody3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_physicsbody3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_physicsbody3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_physicsbody3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# PhysicsBody3D


**Inherits:** [CollisionObject3D](class_collisionobject3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [CharacterBody3D](class_characterbody3d.md), [PhysicalBone3D](class_physicalbone3d.md), [RigidBody3D](class_rigidbody3d.md), [StaticBody3D](class_staticbody3d.md)

Abstract base class for 3D game objects affected by physics.



## Description


**PhysicsBody3D** is an abstract base class for 3D game objects affected by physics. All 3D physics bodies inherit from it.

**Warning:** With a non-uniform scale, this node will likely not behave as expected. It is advised to keep its scale the same on all axes and adjust its collision shape(s) instead.



## Tutorials


- [Physics introduction](../tutorials/physics/physics_introduction.md)

- [Troubleshooting physics issues](../tutorials/physics/troubleshooting_physics_issues.md)



## Properties




```text
+-------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>` | :ref:`axis_lock_angular_x<class_PhysicsBody3D_property_axis_lock_angular_x>` | ``false`` |
+-------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>` | :ref:`axis_lock_angular_y<class_PhysicsBody3D_property_axis_lock_angular_y>` | ``false`` |
+-------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>` | :ref:`axis_lock_angular_z<class_PhysicsBody3D_property_axis_lock_angular_z>` | ``false`` |
+-------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>` | :ref:`axis_lock_linear_x<class_PhysicsBody3D_property_axis_lock_linear_x>`   | ``false`` |
+-------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>` | :ref:`axis_lock_linear_y<class_PhysicsBody3D_property_axis_lock_linear_y>`   | ``false`` |
+-------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>` | :ref:`axis_lock_linear_z<class_PhysicsBody3D_property_axis_lock_linear_z>`   | ``false`` |
+-------------------------+------------------------------------------------------------------------------+-----------+
```




## Methods




```text
+------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                 | :ref:`add_collision_exception_with<class_PhysicsBody3D_method_add_collision_exception_with>`\ (\ body\: :ref:`Node<class_Node>`\ )                                                                                                                                                                                                                                                   |
+------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                | :ref:`get_axis_lock<class_PhysicsBody3D_method_get_axis_lock>`\ (\ axis\: :ref:`BodyAxis<enum_PhysicsServer3D_BodyAxis>`\ ) |const|                                                                                                                                                                                                                                                  |
+------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`PhysicsBody3D<class_PhysicsBody3D>`\] | :ref:`get_collision_exceptions<class_PhysicsBody3D_method_get_collision_exceptions>`\ (\ )                                                                                                                                                                                                                                                                                           |
+------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                                          | :ref:`get_gravity<class_PhysicsBody3D_method_get_gravity>`\ (\ ) |const|                                                                                                                                                                                                                                                                                                             |
+------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`KinematicCollision3D<class_KinematicCollision3D>`                | :ref:`move_and_collide<class_PhysicsBody3D_method_move_and_collide>`\ (\ motion\: :ref:`Vector3<class_Vector3>`, test_only\: :ref:`bool<class_bool>` = false, safe_margin\: :ref:`float<class_float>` = 0.001, recovery_as_collision\: :ref:`bool<class_bool>` = false, max_collisions\: :ref:`int<class_int>` = 1\ )                                                                |
+------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                 | :ref:`remove_collision_exception_with<class_PhysicsBody3D_method_remove_collision_exception_with>`\ (\ body\: :ref:`Node<class_Node>`\ )                                                                                                                                                                                                                                             |
+------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                 | :ref:`set_axis_lock<class_PhysicsBody3D_method_set_axis_lock>`\ (\ axis\: :ref:`BodyAxis<enum_PhysicsServer3D_BodyAxis>`, lock\: :ref:`bool<class_bool>`\ )                                                                                                                                                                                                                          |
+------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                | :ref:`test_move<class_PhysicsBody3D_method_test_move>`\ (\ from\: :ref:`Transform3D<class_Transform3D>`, motion\: :ref:`Vector3<class_Vector3>`, collision\: :ref:`KinematicCollision3D<class_KinematicCollision3D>` = null, safe_margin\: :ref:`float<class_float>` = 0.001, recovery_as_collision\: :ref:`bool<class_bool>` = false, max_collisions\: :ref:`int<class_int>` = 1\ ) |
+------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_axis_lock**\ (\ axis\: [BodyAxis](class_physicsserver3d.md), lock\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_axis_lock**\ (\ axis\: [BodyAxis](class_physicsserver3d.md)\ ) |const|

Lock the body's rotation in the X axis.


----





- |void| **set_axis_lock**\ (\ axis\: [BodyAxis](class_physicsserver3d.md), lock\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_axis_lock**\ (\ axis\: [BodyAxis](class_physicsserver3d.md)\ ) |const|

Lock the body's rotation in the Y axis.


----





- |void| **set_axis_lock**\ (\ axis\: [BodyAxis](class_physicsserver3d.md), lock\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_axis_lock**\ (\ axis\: [BodyAxis](class_physicsserver3d.md)\ ) |const|

Lock the body's rotation in the Z axis.


----





- |void| **set_axis_lock**\ (\ axis\: [BodyAxis](class_physicsserver3d.md), lock\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_axis_lock**\ (\ axis\: [BodyAxis](class_physicsserver3d.md)\ ) |const|

Lock the body's linear movement in the X axis.


----





- |void| **set_axis_lock**\ (\ axis\: [BodyAxis](class_physicsserver3d.md), lock\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_axis_lock**\ (\ axis\: [BodyAxis](class_physicsserver3d.md)\ ) |const|

Lock the body's linear movement in the Y axis.


----





- |void| **set_axis_lock**\ (\ axis\: [BodyAxis](class_physicsserver3d.md), lock\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_axis_lock**\ (\ axis\: [BodyAxis](class_physicsserver3d.md)\ ) |const|

Lock the body's linear movement in the Z axis.


----



## Method Descriptions




|void| **add_collision_exception_with**\ (\ body\: [Node](class_node.md)\ ) `🔗`

Adds a body to the list of bodies that this body can't collide with.


----




Returns `true` if the specified linear or rotational `axis` is locked.


----




Returns an array of nodes that were added as collision exceptions for this body.


----




Returns the gravity vector computed from all sources that can affect the body, including all gravity overrides from [Area3D](class_area3d.md) nodes and the global world gravity.


----




Moves the body along the vector `motion`. In order to be frame rate independent in [Node._physics_process()](class_node.md) or [Node._process()](class_node.md), `motion` should be computed using `delta`.

The body will stop if it collides. Returns a [KinematicCollision3D](class_kinematiccollision3d.md), which contains information about the collision when stopped, or when touching another body along the motion.

If `test_only` is `true`, the body does not move but the would-be collision information is given.

\ `safe_margin` is the extra margin used for collision recovery (see [CharacterBody3D.safe_margin](class_characterbody3d.md) for more details).

If `recovery_as_collision` is `true`, any depenetration from the recovery phase is also reported as a collision; this is used e.g. by [CharacterBody3D](class_characterbody3d.md) for improving floor detection during floor snapping.

\ `max_collisions` allows to retrieve more than one collision result.


----



|void| **remove_collision_exception_with**\ (\ body\: [Node](class_node.md)\ ) `🔗`

Removes a body from the list of bodies that this body can't collide with.


----



|void| **set_axis_lock**\ (\ axis\: [BodyAxis](class_physicsserver3d.md), lock\: [bool](class_bool.md)\ ) `🔗`

Locks or unlocks the specified linear or rotational `axis` depending on the value of `lock`.


----




Checks for collisions without moving the body. In order to be frame rate independent in [Node._physics_process()](class_node.md) or [Node._process()](class_node.md), `motion` should be computed using `delta`.

Virtually sets the node's position, scale and rotation to that of the given [Transform3D](class_transform3d.md), then tries to move the body along the vector `motion`. Returns `true` if a collision would stop the body from moving along the whole path.

\ `collision` is an optional object of type [KinematicCollision3D](class_kinematiccollision3d.md), which contains additional information about the collision when stopped, or when touching another body along the motion.

\ `safe_margin` is the extra margin used for collision recovery (see [CharacterBody3D.safe_margin](class_characterbody3d.md) for more details).

If `recovery_as_collision` is `true`, any depenetration from the recovery phase is also reported as a collision; this is useful for checking whether the body would *touch* any other bodies.

\ `max_collisions` allows to retrieve more than one collision result.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [CollisionObject3D](class_collisionobject3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [CharacterBody3D](class_characterbody3d.md) · [PhysicalBone3D](class_physicalbone3d.md) · [RigidBody3D](class_rigidbody3d.md) · [StaticBody3D](class_staticbody3d.md) · [bool](class_bool.md) · [PhysicsServer3D](class_physicsserver3d.md) · [Array](class_array.md) · [Vector3](class_vector3.md) · [KinematicCollision3D](class_kinematiccollision3d.md) · [float](class_float.md) · [int](class_int.md) · [Transform3D](class_transform3d.md) · [Area3D](class_area3d.md) · [Physics introduction](../tutorials/physics/physics_introduction.md) · [Troubleshooting physics issues](../tutorials/physics/troubleshooting_physics_issues.md)
