---
title: "Godot 4.7 - StaticBody3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_staticbody3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_staticbody3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_staticbody3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# StaticBody3D


**Inherits:** [PhysicsBody3D](class_physicsbody3d.md) **<** [CollisionObject3D](class_collisionobject3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [AnimatableBody3D](https://docs.godotengine.org/en/4.7/classes/class_animatablebody3d.html)

A 3D physics body that can't be moved by external forces. When moved manually, it doesn't affect other bodies in its path.



## Description


A static 3D physics body. It can't be moved by external forces or contacts, but can be moved manually by other means such as code, [AnimationMixer](class_animationmixer.md)\ s (with [AnimationMixer.callback_mode_process](class_animationmixer.md) set to [AnimationMixer.ANIMATION_CALLBACK_MODE_PROCESS_PHYSICS](class_animationmixer.md)), and [RemoteTransform3D](https://docs.godotengine.org/en/4.7/classes/class_remotetransform3d.html).

When **StaticBody3D** is moved, it is teleported to its new position without affecting other physics bodies in its path. If this is not desired, use [AnimatableBody3D](https://docs.godotengine.org/en/4.7/classes/class_animatablebody3d.html) instead.

**StaticBody3D** is useful for completely static objects like floors and walls, as well as moving surfaces like conveyor belts and circular revolving platforms (by using `constant_linear_velocity` and `constant_angular_velocity`).



## Tutorials


- [Physics introduction](../tutorials/physics/physics_introduction.md)

- [Troubleshooting physics issues](../tutorials/physics/troubleshooting_physics_issues.md)

- [3D Physics Tests Demo](https://godotengine.org/asset-library/asset/2747)

- [Third Person Shooter (TPS) Demo](https://godotengine.org/asset-library/asset/2710)

- [3D Voxel Demo](https://godotengine.org/asset-library/asset/2755)



## Properties




```text
+-----------------------------------------------+-----------------------------------------------------------------------------------------+----------------------+
| :ref:`Vector3<class_Vector3>`                 | :ref:`constant_angular_velocity<class_StaticBody3D_property_constant_angular_velocity>` | ``Vector3(0, 0, 0)`` |
+-----------------------------------------------+-----------------------------------------------------------------------------------------+----------------------+
| :ref:`Vector3<class_Vector3>`                 | :ref:`constant_linear_velocity<class_StaticBody3D_property_constant_linear_velocity>`   | ``Vector3(0, 0, 0)`` |
+-----------------------------------------------+-----------------------------------------------------------------------------------------+----------------------+
| :ref:`PhysicsMaterial<class_PhysicsMaterial>` | :ref:`physics_material_override<class_StaticBody3D_property_physics_material_override>` |                      |
+-----------------------------------------------+-----------------------------------------------------------------------------------------+----------------------+
```



----



## Property Descriptions






- |void| **set_constant_angular_velocity**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_constant_angular_velocity**\ (\ )

The body's constant angular velocity. This does not rotate the body, but affects touching bodies, as if it were rotating.


----





- |void| **set_constant_linear_velocity**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_constant_linear_velocity**\ (\ )

The body's constant linear velocity. This does not move the body, but affects touching bodies, as if it were moving.


----





- |void| **set_physics_material_override**\ (\ value\: [PhysicsMaterial](class_physicsmaterial.md)\ )
- [PhysicsMaterial](class_physicsmaterial.md) **get_physics_material_override**\ (\ )

The physics material override for the body.

If a material is assigned to this property, it will be used instead of any other physics material, such as an inherited one.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [PhysicsBody3D](class_physicsbody3d.md) · [CollisionObject3D](class_collisionobject3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [AnimationMixer](class_animationmixer.md) · [Vector3](class_vector3.md) · [PhysicsMaterial](class_physicsmaterial.md) · [Physics introduction](../tutorials/physics/physics_introduction.md) · [Troubleshooting physics issues](../tutorials/physics/troubleshooting_physics_issues.md)
