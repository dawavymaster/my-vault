---
title: "Godot 4.7 - StaticBody2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_staticbody2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_staticbody2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_staticbody2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# StaticBody2D


**Inherits:** [PhysicsBody2D](class_physicsbody2d.md) **<** [CollisionObject2D](class_collisionobject2d.md) **<** [Node2D](class_node2d.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [AnimatableBody2D](https://docs.godotengine.org/en/4.7/classes/class_animatablebody2d.html)

A 2D physics body that can't be moved by external forces. When moved manually, it doesn't affect other bodies in its path.



## Description


A static 2D physics body. It can't be moved by external forces or contacts, but can be moved manually by other means such as code, [AnimationMixer](class_animationmixer.md)\ s (with [AnimationMixer.callback_mode_process](class_animationmixer.md) set to [AnimationMixer.ANIMATION_CALLBACK_MODE_PROCESS_PHYSICS](class_animationmixer.md)), and [RemoteTransform2D](class_remotetransform2d.md).

When **StaticBody2D** is moved, it is teleported to its new position without affecting other physics bodies in its path. If this is not desired, use [AnimatableBody2D](https://docs.godotengine.org/en/4.7/classes/class_animatablebody2d.html) instead.

**StaticBody2D** is useful for completely static objects like floors and walls, as well as moving surfaces like conveyor belts and circular revolving platforms (by using `constant_linear_velocity` and `constant_angular_velocity`).



## Tutorials


- [Physics introduction](../tutorials/physics/physics_introduction.md)

- [Troubleshooting physics issues](../tutorials/physics/troubleshooting_physics_issues.md)



## Properties




```text
+-----------------------------------------------+-----------------------------------------------------------------------------------------+-------------------+
| :ref:`float<class_float>`                     | :ref:`constant_angular_velocity<class_StaticBody2D_property_constant_angular_velocity>` | ``0.0``           |
+-----------------------------------------------+-----------------------------------------------------------------------------------------+-------------------+
| :ref:`Vector2<class_Vector2>`                 | :ref:`constant_linear_velocity<class_StaticBody2D_property_constant_linear_velocity>`   | ``Vector2(0, 0)`` |
+-----------------------------------------------+-----------------------------------------------------------------------------------------+-------------------+
| :ref:`PhysicsMaterial<class_PhysicsMaterial>` | :ref:`physics_material_override<class_StaticBody2D_property_physics_material_override>` |                   |
+-----------------------------------------------+-----------------------------------------------------------------------------------------+-------------------+
```



----



## Property Descriptions






- |void| **set_constant_angular_velocity**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_constant_angular_velocity**\ (\ )

The body's constant angular velocity. This does not rotate the body, but affects touching bodies, as if it were rotating.


----





- |void| **set_constant_linear_velocity**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_constant_linear_velocity**\ (\ )

The body's constant linear velocity. This does not move the body, but affects touching bodies, as if it were moving.


----





- |void| **set_physics_material_override**\ (\ value\: [PhysicsMaterial](class_physicsmaterial.md)\ )
- [PhysicsMaterial](class_physicsmaterial.md) **get_physics_material_override**\ (\ )

The physics material override for the body.

If a material is assigned to this property, it will be used instead of any other physics material, such as an inherited one.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [PhysicsBody2D](class_physicsbody2d.md) · [CollisionObject2D](class_collisionobject2d.md) · [Node2D](class_node2d.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [AnimationMixer](class_animationmixer.md) · [RemoteTransform2D](class_remotetransform2d.md) · [float](class_float.md) · [Vector2](class_vector2.md) · [PhysicsMaterial](class_physicsmaterial.md) · [Physics introduction](../tutorials/physics/physics_introduction.md) · [Troubleshooting physics issues](../tutorials/physics/troubleshooting_physics_issues.md)
