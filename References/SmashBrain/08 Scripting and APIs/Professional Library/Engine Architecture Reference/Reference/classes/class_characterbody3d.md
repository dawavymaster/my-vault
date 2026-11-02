---
title: "Godot 4.7 - CharacterBody3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_characterbody3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_characterbody3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_characterbody3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# CharacterBody3D


**Inherits:** [PhysicsBody3D](class_physicsbody3d.md) **<** [CollisionObject3D](class_collisionobject3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A 3D physics body specialized for characters moved by script.



## Description


**CharacterBody3D** is a specialized class for physics bodies that are meant to be user-controlled. They are not affected by physics at all, but they affect other physics bodies in their path. They are mainly used to provide high-level API to move objects with wall and slope detection (`move_and_slide()` method) in addition to the general collision detection provided by [PhysicsBody3D.move_and_collide()](class_physicsbody3d.md). This makes it useful for highly configurable physics bodies that must move in specific ways and collide with the world, as is often the case with user-controlled characters.

For game objects that don't require complex movement or collision detection, such as moving platforms, [AnimatableBody3D](https://docs.godotengine.org/en/4.7/classes/class_animatablebody3d.html) is simpler to configure.



## Tutorials


- [Physics introduction](../tutorials/physics/physics_introduction.md)

- [Troubleshooting physics issues](../tutorials/physics/troubleshooting_physics_issues.md)

- [Kinematic character (2D)](../tutorials/physics/kinematic_character_2d.md)

- [3D Kinematic Character Demo](https://godotengine.org/asset-library/asset/2739)

- [3D Platformer Demo](https://godotengine.org/asset-library/asset/2748)

- [3D Voxel Demo](https://godotengine.org/asset-library/asset/2755)

- [Third Person Shooter (TPS) Demo](https://godotengine.org/asset-library/asset/2710)



## Properties




```text
+--------------------------------------------------------------+------------------------------------------------------------------------------------+----------------------+
| :ref:`bool<class_bool>`                                      | :ref:`floor_block_on_wall<class_CharacterBody3D_property_floor_block_on_wall>`     | ``true``             |
+--------------------------------------------------------------+------------------------------------------------------------------------------------+----------------------+
| :ref:`bool<class_bool>`                                      | :ref:`floor_constant_speed<class_CharacterBody3D_property_floor_constant_speed>`   | ``false``            |
+--------------------------------------------------------------+------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                                    | :ref:`floor_max_angle<class_CharacterBody3D_property_floor_max_angle>`             | ``0.7853982``        |
+--------------------------------------------------------------+------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                                    | :ref:`floor_snap_length<class_CharacterBody3D_property_floor_snap_length>`         | ``0.1``              |
+--------------------------------------------------------------+------------------------------------------------------------------------------------+----------------------+
| :ref:`bool<class_bool>`                                      | :ref:`floor_stop_on_slope<class_CharacterBody3D_property_floor_stop_on_slope>`     | ``true``             |
+--------------------------------------------------------------+------------------------------------------------------------------------------------+----------------------+
| :ref:`int<class_int>`                                        | :ref:`max_slides<class_CharacterBody3D_property_max_slides>`                       | ``6``                |
+--------------------------------------------------------------+------------------------------------------------------------------------------------+----------------------+
| :ref:`MotionMode<enum_CharacterBody3D_MotionMode>`           | :ref:`motion_mode<class_CharacterBody3D_property_motion_mode>`                     | ``0``                |
+--------------------------------------------------------------+------------------------------------------------------------------------------------+----------------------+
| :ref:`int<class_int>`                                        | :ref:`platform_floor_layers<class_CharacterBody3D_property_platform_floor_layers>` | ``4294967295``       |
+--------------------------------------------------------------+------------------------------------------------------------------------------------+----------------------+
| :ref:`PlatformOnLeave<enum_CharacterBody3D_PlatformOnLeave>` | :ref:`platform_on_leave<class_CharacterBody3D_property_platform_on_leave>`         | ``0``                |
+--------------------------------------------------------------+------------------------------------------------------------------------------------+----------------------+
| :ref:`int<class_int>`                                        | :ref:`platform_wall_layers<class_CharacterBody3D_property_platform_wall_layers>`   | ``0``                |
+--------------------------------------------------------------+------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                                    | :ref:`safe_margin<class_CharacterBody3D_property_safe_margin>`                     | ``0.001``            |
+--------------------------------------------------------------+------------------------------------------------------------------------------------+----------------------+
| :ref:`bool<class_bool>`                                      | :ref:`slide_on_ceiling<class_CharacterBody3D_property_slide_on_ceiling>`           | ``true``             |
+--------------------------------------------------------------+------------------------------------------------------------------------------------+----------------------+
| :ref:`Vector3<class_Vector3>`                                | :ref:`up_direction<class_CharacterBody3D_property_up_direction>`                   | ``Vector3(0, 1, 0)`` |
+--------------------------------------------------------------+------------------------------------------------------------------------------------+----------------------+
| :ref:`Vector3<class_Vector3>`                                | :ref:`velocity<class_CharacterBody3D_property_velocity>`                           | ``Vector3(0, 0, 0)`` |
+--------------------------------------------------------------+------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                                    | :ref:`wall_min_slide_angle<class_CharacterBody3D_property_wall_min_slide_angle>`   | ``0.2617994``        |
+--------------------------------------------------------------+------------------------------------------------------------------------------------+----------------------+
```




## Methods




```text
+---------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                  | :ref:`apply_floor_snap<class_CharacterBody3D_method_apply_floor_snap>`\ (\ )                                                                        |
+---------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                               | :ref:`get_floor_angle<class_CharacterBody3D_method_get_floor_angle>`\ (\ up_direction\: :ref:`Vector3<class_Vector3>` = Vector3(0, 1, 0)\ ) |const| |
+---------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                           | :ref:`get_floor_normal<class_CharacterBody3D_method_get_floor_normal>`\ (\ ) |const|                                                                |
+---------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                           | :ref:`get_last_motion<class_CharacterBody3D_method_get_last_motion>`\ (\ ) |const|                                                                  |
+---------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`KinematicCollision3D<class_KinematicCollision3D>` | :ref:`get_last_slide_collision<class_CharacterBody3D_method_get_last_slide_collision>`\ (\ )                                                        |
+---------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                           | :ref:`get_platform_angular_velocity<class_CharacterBody3D_method_get_platform_angular_velocity>`\ (\ ) |const|                                      |
+---------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                           | :ref:`get_platform_velocity<class_CharacterBody3D_method_get_platform_velocity>`\ (\ ) |const|                                                      |
+---------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                           | :ref:`get_position_delta<class_CharacterBody3D_method_get_position_delta>`\ (\ ) |const|                                                            |
+---------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                           | :ref:`get_real_velocity<class_CharacterBody3D_method_get_real_velocity>`\ (\ ) |const|                                                              |
+---------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`KinematicCollision3D<class_KinematicCollision3D>` | :ref:`get_slide_collision<class_CharacterBody3D_method_get_slide_collision>`\ (\ slide_idx\: :ref:`int<class_int>`\ )                               |
+---------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                   | :ref:`get_slide_collision_count<class_CharacterBody3D_method_get_slide_collision_count>`\ (\ ) |const|                                              |
+---------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                           | :ref:`get_wall_normal<class_CharacterBody3D_method_get_wall_normal>`\ (\ ) |const|                                                                  |
+---------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                 | :ref:`is_on_ceiling<class_CharacterBody3D_method_is_on_ceiling>`\ (\ ) |const|                                                                      |
+---------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                 | :ref:`is_on_ceiling_only<class_CharacterBody3D_method_is_on_ceiling_only>`\ (\ ) |const|                                                            |
+---------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                 | :ref:`is_on_floor<class_CharacterBody3D_method_is_on_floor>`\ (\ ) |const|                                                                          |
+---------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                 | :ref:`is_on_floor_only<class_CharacterBody3D_method_is_on_floor_only>`\ (\ ) |const|                                                                |
+---------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                 | :ref:`is_on_wall<class_CharacterBody3D_method_is_on_wall>`\ (\ ) |const|                                                                            |
+---------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                 | :ref:`is_on_wall_only<class_CharacterBody3D_method_is_on_wall_only>`\ (\ ) |const|                                                                  |
+---------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                 | :ref:`move_and_slide<class_CharacterBody3D_method_move_and_slide>`\ (\ )                                                                            |
+---------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **MotionMode**: `🔗`




Apply when notions of walls, ceiling and floor are relevant. In this mode the body motion will react to slopes (acceleration/slowdown). This mode is suitable for grounded games like platformers.




Apply when there is no notion of floor or ceiling. All collisions will be reported as `on_wall`. In this mode, when you slide, the speed will always be constant. This mode is suitable for games without ground like space games.


----



enum **PlatformOnLeave**: `🔗`




Add the last platform velocity to the `velocity` when you leave a moving platform.




Add the last platform velocity to the `velocity` when you leave a moving platform, but any downward motion is ignored. It's useful to keep full jump height even when the platform is moving down.




Do nothing when leaving a platform.


----



## Property Descriptions






- |void| **set_floor_block_on_wall_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_floor_block_on_wall_enabled**\ (\ )

If `true`, the body will be able to move on the floor only. This option avoids to be able to walk on walls, it will however allow to slide down along them.


----





- |void| **set_floor_constant_speed_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_floor_constant_speed_enabled**\ (\ )

If `false` (by default), the body will move faster on downward slopes and slower on upward slopes.

If `true`, the body will always move at the same speed on the ground no matter the slope. Note that you need to use `floor_snap_length` to stick along a downward slope at constant speed.


----





- |void| **set_floor_max_angle**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_floor_max_angle**\ (\ )

Maximum angle (in radians) where a slope is still considered a floor (or a ceiling), rather than a wall, when calling `move_and_slide()`. The default value equals 45 degrees.


----





- |void| **set_floor_snap_length**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_floor_snap_length**\ (\ )

Sets a snapping distance. When set to a value different from `0.0`, the body is kept attached to slopes when calling `move_and_slide()`. The snapping vector is determined by the given distance along the opposite direction of the `up_direction`.

As long as the snapping vector is in contact with the ground and the body moves against `up_direction`, the body will remain attached to the surface. Snapping is not applied if the body moves along `up_direction`, meaning it contains vertical rising velocity, so it will be able to detach from the ground when jumping or when the body is pushed up by something. If you want to apply a snap without taking into account the velocity, use `apply_floor_snap()`.


----





- |void| **set_floor_stop_on_slope_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_floor_stop_on_slope_enabled**\ (\ )

If `true`, the body will not slide on slopes when calling `move_and_slide()` when the body is standing still.

If `false`, the body will slide on floor's slopes when `velocity` applies a downward force.


----





- |void| **set_max_slides**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_max_slides**\ (\ )

Maximum number of times the body can change direction before it stops when calling `move_and_slide()`. Must be greater than zero.


----





- |void| **set_motion_mode**\ (\ value\: `MotionMode`\ )
- `MotionMode` **get_motion_mode**\ (\ )

Sets the motion mode which defines the behavior of `move_and_slide()`.


----





- |void| **set_platform_floor_layers**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_platform_floor_layers**\ (\ )

Collision layers that will be included for detecting floor bodies that will act as moving platforms to be followed by the **CharacterBody3D**. By default, all floor bodies are detected and propagate their velocity.


----





- |void| **set_platform_on_leave**\ (\ value\: `PlatformOnLeave`\ )
- `PlatformOnLeave` **get_platform_on_leave**\ (\ )

Sets the behavior to apply when you leave a moving platform. By default, to be physically accurate, when you leave the last platform velocity is applied.


----





- |void| **set_platform_wall_layers**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_platform_wall_layers**\ (\ )

Collision layers that will be included for detecting wall bodies that will act as moving platforms to be followed by the **CharacterBody3D**. By default, all wall bodies are ignored.


----





- |void| **set_safe_margin**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_safe_margin**\ (\ )

Extra margin used for collision recovery when calling `move_and_slide()`.

If the body is at least this close to another body, it will consider them to be colliding and will be pushed away before performing the actual motion.

A higher value means it's more flexible for detecting collision, which helps with consistently detecting walls and floors.

A lower value forces the collision algorithm to use more exact detection, so it can be used in cases that specifically require precision, e.g at very low scale to avoid visible jittering, or for stability with a stack of character bodies.


----





- |void| **set_slide_on_ceiling_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_slide_on_ceiling_enabled**\ (\ )

If `true`, during a jump against the ceiling, the body will slide, if `false` it will be stopped and will fall vertically.


----





- |void| **set_up_direction**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_up_direction**\ (\ )

Vector pointing upwards, used to determine what is a wall and what is a floor (or a ceiling) when calling `move_and_slide()`. Defaults to [Vector3.UP](class_vector3.md). As the vector will be normalized it can't be equal to [Vector3.ZERO](class_vector3.md), if you want all collisions to be reported as walls, consider using `MOTION_MODE_FLOATING` as `motion_mode`.


----





- |void| **set_velocity**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_velocity**\ (\ )

Current velocity vector (typically meters per second), used and modified during calls to `move_and_slide()`.

**Note:** A common mistake is setting this property to the desired velocity multiplied by `delta`, which produces a motion vector (typically in meters).


----





- |void| **set_wall_min_slide_angle**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_wall_min_slide_angle**\ (\ )

Minimum angle (in radians) where the body is allowed to slide when it encounters a wall. The default value equals 15 degrees. When `motion_mode` is `MOTION_MODE_GROUNDED`, it only affects movement if `floor_block_on_wall` is `true`.


----



## Method Descriptions




|void| **apply_floor_snap**\ (\ ) `🔗`

Allows to manually apply a snap to the floor regardless of the body's velocity. This function does nothing when `is_on_floor()` returns `true`.


----




Returns the floor's collision angle at the last collision point according to `up_direction`, which is [Vector3.UP](class_vector3.md) by default. This value is always positive and only valid after calling `move_and_slide()` and when `is_on_floor()` returns `true`.


----




Returns the collision normal of the floor at the last collision point. Only valid after calling `move_and_slide()` and when `is_on_floor()` returns `true`.

**Warning:** The collision normal is not always the same as the surface normal.


----




Returns the last motion applied to the **CharacterBody3D** during the last call to `move_and_slide()`. The movement can be split into multiple motions when sliding occurs, and this method return the last one, which is useful to retrieve the current direction of the movement.


----




Returns a [KinematicCollision3D](class_kinematiccollision3d.md) if a collision occurred. The returned value contains information about the latest collision that occurred during the last call to `move_and_slide()`. Returns `null` if no collision occurred. See also `get_slide_collision()`.


----




Returns the angular velocity of the platform at the last collision point. Only valid after calling `move_and_slide()`.


----




Returns the linear velocity of the platform at the last collision point. Only valid after calling `move_and_slide()`.


----




Returns the travel (position delta) that occurred during the last call to `move_and_slide()`.


----




Returns the current real velocity since the last call to `move_and_slide()`. For example, when you climb a slope, you will move diagonally even though the velocity is horizontal. This method returns the diagonal movement, as opposed to `velocity` which returns the requested velocity.


----




Returns a [KinematicCollision3D](class_kinematiccollision3d.md), which contains information about a collision that occurred during the last call to `move_and_slide()`. Since the body can collide several times in a single call to `move_and_slide()`, you must specify the index of the collision in the range 0 to (`get_slide_collision_count()` - 1). See also `get_last_slide_collision()`.


----




Returns the number of times the body collided and changed direction during the last call to `move_and_slide()`.


----




Returns the collision normal of the wall at the last collision point. Only valid after calling `move_and_slide()` and when `is_on_wall()` returns `true`.

**Warning:** The collision normal is not always the same as the surface normal.


----




Returns `true` if the body collided with the ceiling on the last call of `move_and_slide()`. Otherwise, returns `false`. The `up_direction` and `floor_max_angle` are used to determine whether a surface is "ceiling" or not.


----




Returns `true` if the body collided only with the ceiling on the last call of `move_and_slide()`. Otherwise, returns `false`. The `up_direction` and `floor_max_angle` are used to determine whether a surface is "ceiling" or not.


----




Returns `true` if the body collided with the floor on the last call of `move_and_slide()`. Otherwise, returns `false`. The `up_direction` and `floor_max_angle` are used to determine whether a surface is "floor" or not.


----




Returns `true` if the body collided only with the floor on the last call of `move_and_slide()`. Otherwise, returns `false`. The `up_direction` and `floor_max_angle` are used to determine whether a surface is "floor" or not.


----




Returns `true` if the body collided with a wall on the last call of `move_and_slide()`. Otherwise, returns `false`. The `up_direction` and `floor_max_angle` are used to determine whether a surface is "wall" or not.


----




Returns `true` if the body collided only with a wall on the last call of `move_and_slide()`. Otherwise, returns `false`. The `up_direction` and `floor_max_angle` are used to determine whether a surface is "wall" or not.


----




Moves the body based on `velocity`. If the body collides with another, it will slide along the other body rather than stop immediately. If the other body is a **CharacterBody3D** or [RigidBody3D](class_rigidbody3d.md), it will also be affected by the motion of the other body. You can use this to make moving and rotating platforms, or to make nodes push other nodes.

This method should be used in [Node._physics_process()](class_node.md) (or in a method called by [Node._physics_process()](class_node.md)), as it uses the physics step's `delta` value automatically in calculations. Otherwise, the simulation will run at an incorrect speed.

Modifies `velocity` if a slide collision occurred. To get the latest collision call `get_last_slide_collision()`, for more detailed information about collisions that occurred, use `get_slide_collision()`.

When the body touches a moving platform, the platform's velocity is automatically added to the body motion. If a collision occurs due to the platform's motion, it will always be first in the slide collisions.

Returns `true` if the body collided, otherwise, returns `false`.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [PhysicsBody3D](class_physicsbody3d.md) · [CollisionObject3D](class_collisionobject3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [bool](class_bool.md) · [float](class_float.md) · [int](class_int.md) · [Vector3](class_vector3.md) · [KinematicCollision3D](class_kinematiccollision3d.md) · [RigidBody3D](class_rigidbody3d.md) · [Physics introduction](../tutorials/physics/physics_introduction.md) · [Troubleshooting physics issues](../tutorials/physics/troubleshooting_physics_issues.md) · [Kinematic character (2D)](../tutorials/physics/kinematic_character_2d.md)
