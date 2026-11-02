---
title: "Godot 4.7 - VehicleBody3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_vehiclebody3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_vehiclebody3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_vehiclebody3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# VehicleBody3D


**Inherits:** [RigidBody3D](class_rigidbody3d.md) **<** [PhysicsBody3D](class_physicsbody3d.md) **<** [CollisionObject3D](class_collisionobject3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A 3D physics body that simulates the behavior of a car.



## Description


This physics body implements all the physics logic needed to simulate a car. It is based on the raycast vehicle system commonly found in physics engines. Aside from a [CollisionShape3D](class_collisionshape3d.md) for the main body of the vehicle, you must also add a [VehicleWheel3D](class_vehiclewheel3d.md) node for each wheel. You should also add a [MeshInstance3D](class_meshinstance3d.md) to this node for the 3D model of the vehicle, but this model should generally not include meshes for the wheels. You can control the vehicle by using the `brake`, `engine_force`, and `steering` properties. The position or orientation of this node shouldn't be changed directly.

**Note:** The local forward for this node is [Vector3.MODEL_FRONT](class_vector3.md).

**Note:** The origin point of your VehicleBody3D will determine the center of gravity of your vehicle. To make the vehicle more grounded, the origin point is usually kept low, moving the [CollisionShape3D](class_collisionshape3d.md) and [MeshInstance3D](class_meshinstance3d.md) upwards.

**Note:** This class has known issues and isn't designed to provide realistic 3D vehicle physics. If you want advanced vehicle physics, you may have to write your own physics integration using [CharacterBody3D](class_characterbody3d.md) or [RigidBody3D](class_rigidbody3d.md).



## Tutorials


- [Physics introduction](../tutorials/physics/physics_introduction.md)

- [Troubleshooting physics issues](../tutorials/physics/troubleshooting_physics_issues.md)

- [3D Truck Town Demo](https://godotengine.org/asset-library/asset/2752)



## Properties




```text
+---------------------------+----------------------------------------------------------------+--------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`brake<class_VehicleBody3D_property_brake>`               | ``0.0``                                                                  |
+---------------------------+----------------------------------------------------------------+--------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`engine_force<class_VehicleBody3D_property_engine_force>` | ``0.0``                                                                  |
+---------------------------+----------------------------------------------------------------+--------------------------------------------------------------------------+
| :ref:`float<class_float>` | mass                                                           | ``40.0`` (overrides :ref:`RigidBody3D<class_RigidBody3D_property_mass>`) |
+---------------------------+----------------------------------------------------------------+--------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`steering<class_VehicleBody3D_property_steering>`         | ``0.0``                                                                  |
+---------------------------+----------------------------------------------------------------+--------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_brake**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_brake**\ (\ )

Slows down the vehicle by applying a braking force. The vehicle is only slowed down if the wheels are in contact with a surface. The force you need to apply to adequately slow down your vehicle depends on the [RigidBody3D.mass](class_rigidbody3d.md) of the vehicle. For a vehicle with a mass set to 1000, try a value in the 25 - 30 range for hard braking.


----





- |void| **set_engine_force**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_engine_force**\ (\ )

Accelerates the vehicle by applying an engine force. The vehicle is only sped up if the wheels that have [VehicleWheel3D.use_as_traction](class_vehiclewheel3d.md) set to `true` and are in contact with a surface. The [RigidBody3D.mass](class_rigidbody3d.md) of the vehicle has an effect on the acceleration of the vehicle. For a vehicle with a mass set to 1000, try a value in the 25 - 50 range for acceleration.

**Note:** The simulation does not take the effect of gears into account, you will need to add logic for this if you wish to simulate gears.

A negative value will result in the vehicle reversing.


----





- |void| **set_steering**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_steering**\ (\ )

The steering angle for the vehicle. Setting this to a non-zero value will result in the vehicle turning when it's moving. Wheels that have [VehicleWheel3D.use_as_steering](class_vehiclewheel3d.md) set to `true` will automatically be rotated.

**Note:** This property is edited in the inspector in degrees. In code the property is set in radians.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [RigidBody3D](class_rigidbody3d.md) · [PhysicsBody3D](class_physicsbody3d.md) · [CollisionObject3D](class_collisionobject3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [CollisionShape3D](class_collisionshape3d.md) · [VehicleWheel3D](class_vehiclewheel3d.md) · [MeshInstance3D](class_meshinstance3d.md) · [Vector3](class_vector3.md) · [CharacterBody3D](class_characterbody3d.md) · [float](class_float.md) · [Physics introduction](../tutorials/physics/physics_introduction.md) · [Troubleshooting physics issues](../tutorials/physics/troubleshooting_physics_issues.md)
