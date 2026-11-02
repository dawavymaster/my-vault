---
title: "Godot 4.7 - PhysicalBone3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "animation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_physicalbone3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_physicalbone3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_physicalbone3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# PhysicalBone3D


**Inherits:** [PhysicsBody3D](class_physicsbody3d.md) **<** [CollisionObject3D](class_collisionobject3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A physics body used to make bones in a [Skeleton3D](class_skeleton3d.md) react to physics.



## Description


The **PhysicalBone3D** node is a physics body that can be used to make bones in a [Skeleton3D](class_skeleton3d.md) react to physics.

**Note:** In order to detect physical bones with raycasts, the [SkeletonModifier3D.active](class_skeletonmodifier3d.md) property of the parent [PhysicalBoneSimulator3D](https://docs.godotengine.org/en/4.7/classes/class_physicalbonesimulator3d.html) must be `true` and the [Skeleton3D](class_skeleton3d.md)'s bone must be assigned to **PhysicalBone3D** correctly; it means that `get_bone_id()` should return a valid id (`>= 0`).



## Tutorials


- [Ragdoll System](../tutorials/physics/ragdoll_system.md)



## Properties




```text
+-------------------------------------------------+---------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`float<class_float>`                       | :ref:`angular_damp<class_PhysicalBone3D_property_angular_damp>`           | ``0.0``                                             |
+-------------------------------------------------+---------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`DampMode<enum_PhysicalBone3D_DampMode>`   | :ref:`angular_damp_mode<class_PhysicalBone3D_property_angular_damp_mode>` | ``0``                                               |
+-------------------------------------------------+---------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                   | :ref:`angular_velocity<class_PhysicalBone3D_property_angular_velocity>`   | ``Vector3(0, 0, 0)``                                |
+-------------------------------------------------+---------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>`           | :ref:`body_offset<class_PhysicalBone3D_property_body_offset>`             | ``Transform3D(1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0)`` |
+-------------------------------------------------+---------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`float<class_float>`                       | :ref:`bounce<class_PhysicalBone3D_property_bounce>`                       | ``0.0``                                             |
+-------------------------------------------------+---------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`bool<class_bool>`                         | :ref:`can_sleep<class_PhysicalBone3D_property_can_sleep>`                 | ``true``                                            |
+-------------------------------------------------+---------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`bool<class_bool>`                         | :ref:`custom_integrator<class_PhysicalBone3D_property_custom_integrator>` | ``false``                                           |
+-------------------------------------------------+---------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`float<class_float>`                       | :ref:`friction<class_PhysicalBone3D_property_friction>`                   | ``1.0``                                             |
+-------------------------------------------------+---------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`float<class_float>`                       | :ref:`gravity_scale<class_PhysicalBone3D_property_gravity_scale>`         | ``1.0``                                             |
+-------------------------------------------------+---------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>`           | :ref:`joint_offset<class_PhysicalBone3D_property_joint_offset>`           | ``Transform3D(1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0)`` |
+-------------------------------------------------+---------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                   | :ref:`joint_rotation<class_PhysicalBone3D_property_joint_rotation>`       | ``Vector3(0, 0, 0)``                                |
+-------------------------------------------------+---------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`JointType<enum_PhysicalBone3D_JointType>` | :ref:`joint_type<class_PhysicalBone3D_property_joint_type>`               | ``0``                                               |
+-------------------------------------------------+---------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`float<class_float>`                       | :ref:`linear_damp<class_PhysicalBone3D_property_linear_damp>`             | ``0.0``                                             |
+-------------------------------------------------+---------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`DampMode<enum_PhysicalBone3D_DampMode>`   | :ref:`linear_damp_mode<class_PhysicalBone3D_property_linear_damp_mode>`   | ``0``                                               |
+-------------------------------------------------+---------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                   | :ref:`linear_velocity<class_PhysicalBone3D_property_linear_velocity>`     | ``Vector3(0, 0, 0)``                                |
+-------------------------------------------------+---------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`float<class_float>`                       | :ref:`mass<class_PhysicalBone3D_property_mass>`                           | ``1.0``                                             |
+-------------------------------------------------+---------------------------------------------------------------------------+-----------------------------------------------------+
```




## Methods




```text
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`_integrate_forces<class_PhysicalBone3D_private_method__integrate_forces>`\ (\ state\: :ref:`PhysicsDirectBodyState3D<class_PhysicsDirectBodyState3D>`\ ) |virtual|    |
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`apply_central_impulse<class_PhysicalBone3D_method_apply_central_impulse>`\ (\ impulse\: :ref:`Vector3<class_Vector3>`\ )                                              |
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`apply_impulse<class_PhysicalBone3D_method_apply_impulse>`\ (\ impulse\: :ref:`Vector3<class_Vector3>`, position\: :ref:`Vector3<class_Vector3>` = Vector3(0, 0, 0)\ ) |
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`   | :ref:`get_bone_id<class_PhysicalBone3D_method_get_bone_id>`\ (\ ) |const|                                                                                                   |
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`get_simulate_physics<class_PhysicalBone3D_method_get_simulate_physics>`\ (\ )                                                                                         |
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`is_simulating_physics<class_PhysicalBone3D_method_is_simulating_physics>`\ (\ )                                                                                       |
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **DampMode**: `🔗`




In this mode, the body's damping value is added to any value set in areas or the default value.




In this mode, the body's damping value replaces any value set in areas or the default value.


----



enum **JointType**: `🔗`




No joint is applied to the PhysicsBone3D.




A pin joint is applied to the PhysicsBone3D.




A cone joint is applied to the PhysicsBone3D.




A hinge joint is applied to the PhysicsBone3D.




A slider joint is applied to the PhysicsBone3D.




A 6 degrees of freedom joint is applied to the PhysicsBone3D.


----



## Property Descriptions






- |void| **set_angular_damp**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_angular_damp**\ (\ )

Damps the body's rotation. By default, the body will use the [ProjectSettings.physics/3d/default_angular_damp](class_projectsettings.md) project setting or any value override set by an [Area3D](class_area3d.md) the body is in. Depending on `angular_damp_mode`, you can set `angular_damp` to be added to or to replace the body's damping value.

See [ProjectSettings.physics/3d/default_angular_damp](class_projectsettings.md) for more details about damping.


----





- |void| **set_angular_damp_mode**\ (\ value\: `DampMode`\ )
- `DampMode` **get_angular_damp_mode**\ (\ )

Defines how `angular_damp` is applied.


----





- |void| **set_angular_velocity**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_angular_velocity**\ (\ )

The PhysicalBone3D's rotational velocity in *radians* per second.


----





- |void| **set_body_offset**\ (\ value\: [Transform3D](class_transform3d.md)\ )
- [Transform3D](class_transform3d.md) **get_body_offset**\ (\ )

Sets the body's transform.


----





- |void| **set_bounce**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_bounce**\ (\ )

The body's bounciness. Values range from `0` (no bounce) to `1` (full bounciness).

**Note:** Even with `bounce` set to `1.0`, some energy will be lost over time due to linear and angular damping. To have a **PhysicalBone3D** that preserves all its energy over time, set `bounce` to `1.0`, `linear_damp_mode` to `DAMP_MODE_REPLACE`, `linear_damp` to `0.0`, `angular_damp_mode` to `DAMP_MODE_REPLACE`, and `angular_damp` to `0.0`.


----





- |void| **set_can_sleep**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_able_to_sleep**\ (\ )

If `true`, the body is deactivated when there is no movement, so it will not take part in the simulation until it is awakened by an external force.


----





- |void| **set_use_custom_integrator**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_using_custom_integrator**\ (\ )

If `true`, the standard force integration (like gravity or damping) will be disabled for this body. Other than collision response, the body will only move as determined by the `_integrate_forces()` method, if that virtual method is overridden.

Setting this property will call the method [PhysicsServer3D.body_set_omit_force_integration()](class_physicsserver3d.md) internally.


----





- |void| **set_friction**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_friction**\ (\ )

The body's friction, from `0` (frictionless) to `1` (max friction).


----





- |void| **set_gravity_scale**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_gravity_scale**\ (\ )

This is multiplied by [ProjectSettings.physics/3d/default_gravity](class_projectsettings.md) to produce this body's gravity. For example, a value of `1.0` will apply normal gravity, `2.0` will apply double the gravity, and `0.5` will apply half the gravity to this body.


----





- |void| **set_joint_offset**\ (\ value\: [Transform3D](class_transform3d.md)\ )
- [Transform3D](class_transform3d.md) **get_joint_offset**\ (\ )

Sets the joint's transform.


----





- |void| **set_joint_rotation**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_joint_rotation**\ (\ )

Sets the joint's rotation in radians.


----





- |void| **set_joint_type**\ (\ value\: `JointType`\ )
- `JointType` **get_joint_type**\ (\ )

Sets the joint type.


----





- |void| **set_linear_damp**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_linear_damp**\ (\ )

Damps the body's movement. By default, the body will use [ProjectSettings.physics/3d/default_linear_damp](class_projectsettings.md) or any value override set by an [Area3D](class_area3d.md) the body is in. Depending on `linear_damp_mode`, `linear_damp` may be added to or replace the body's damping value.

See [ProjectSettings.physics/3d/default_linear_damp](class_projectsettings.md) for more details about damping.


----





- |void| **set_linear_damp_mode**\ (\ value\: `DampMode`\ )
- `DampMode` **get_linear_damp_mode**\ (\ )

Defines how `linear_damp` is applied.


----





- |void| **set_linear_velocity**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_linear_velocity**\ (\ )

The body's linear velocity in units per second. Can be used sporadically, but **don't set this every frame**, because physics may run in another thread and runs at a different granularity. Use `_integrate_forces()` as your process loop for precise control of the body state.


----





- |void| **set_mass**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_mass**\ (\ )

The body's mass.


----



## Method Descriptions




|void| **_integrate_forces**\ (\ state\: [PhysicsDirectBodyState3D](class_physicsdirectbodystate3d.md)\ ) |virtual| `🔗`

Called during physics processing, allowing you to read and safely modify the simulation state for the object. By default, it is called before the standard force integration, but the `custom_integrator` property allows you to disable the standard force integration and do fully custom force integration for a body.


----



|void| **apply_central_impulse**\ (\ impulse\: [Vector3](class_vector3.md)\ ) `🔗`

Applies a directional impulse without affecting rotation.

An impulse is time-independent! Applying an impulse every frame would result in a framerate-dependent force. For this reason, it should only be used when simulating one-time impacts (use the "_integrate_forces" functions otherwise).

This is equivalent to using `apply_impulse()` at the body's center of mass.


----



|void| **apply_impulse**\ (\ impulse\: [Vector3](class_vector3.md), position\: [Vector3](class_vector3.md) = Vector3(0, 0, 0)\ ) `🔗`

Applies a positioned impulse to the PhysicsBone3D.

An impulse is time-independent! Applying an impulse every frame would result in a framerate-dependent force. For this reason, it should only be used when simulating one-time impacts (use the "_integrate_forces" functions otherwise).

\ `position` is the offset from the PhysicsBone3D origin in global coordinates.


----




Returns the unique identifier of the PhysicsBone3D.


----




Returns `true` if the PhysicsBone3D is allowed to simulate physics.


----




Returns `true` if the PhysicsBone3D is currently simulating physics.

Related: [Animation hub](../../Topic%20Hubs/Animation.md) · [Library index](../../INDEX.md) · [PhysicsBody3D](class_physicsbody3d.md) · [CollisionObject3D](class_collisionobject3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [Skeleton3D](class_skeleton3d.md) · [SkeletonModifier3D](class_skeletonmodifier3d.md) · [float](class_float.md) · [Vector3](class_vector3.md) · [Transform3D](class_transform3d.md) · [bool](class_bool.md) · [PhysicsDirectBodyState3D](class_physicsdirectbodystate3d.md) · [int](class_int.md) · [ProjectSettings](class_projectsettings.md) · [Area3D](class_area3d.md) · [PhysicsServer3D](class_physicsserver3d.md) · [Ragdoll system](../tutorials/physics/ragdoll_system.md)
