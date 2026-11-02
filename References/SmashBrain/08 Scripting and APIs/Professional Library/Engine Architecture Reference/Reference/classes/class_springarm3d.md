---
title: "Godot 4.7 - SpringArm3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_springarm3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_springarm3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_springarm3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# SpringArm3D


**Inherits:** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A 3D raycast that dynamically moves its children near the collision point.



## Description


**SpringArm3D** casts a ray or a shape along its Z axis and moves all its direct children to the collision point, with an optional margin. This is useful for 3rd person cameras that move closer to the player when inside a tight space (you may need to exclude the player's collider from the **SpringArm3D**'s collision check).



## Tutorials


- [Third-person camera with spring arm](../tutorials/3d/spring_arm.md)



## Properties




```text
+-------------------------------+------------------------------------------------------------------+----------+
| :ref:`int<class_int>`         | :ref:`collision_mask<class_SpringArm3D_property_collision_mask>` | ``1``    |
+-------------------------------+------------------------------------------------------------------+----------+
| :ref:`float<class_float>`     | :ref:`margin<class_SpringArm3D_property_margin>`                 | ``0.01`` |
+-------------------------------+------------------------------------------------------------------+----------+
| :ref:`Shape3D<class_Shape3D>` | :ref:`shape<class_SpringArm3D_property_shape>`                   |          |
+-------------------------------+------------------------------------------------------------------+----------+
| :ref:`float<class_float>`     | :ref:`spring_length<class_SpringArm3D_property_spring_length>`   | ``1.0``  |
+-------------------------------+------------------------------------------------------------------+----------+
```




## Methods




```text
+---------------------------+-------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`add_excluded_object<class_SpringArm3D_method_add_excluded_object>`\ (\ RID\: :ref:`RID<class_RID>`\ )       |
+---------------------------+-------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`clear_excluded_objects<class_SpringArm3D_method_clear_excluded_objects>`\ (\ )                              |
+---------------------------+-------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`get_hit_length<class_SpringArm3D_method_get_hit_length>`\ (\ )                                              |
+---------------------------+-------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`   | :ref:`remove_excluded_object<class_SpringArm3D_method_remove_excluded_object>`\ (\ RID\: :ref:`RID<class_RID>`\ ) |
+---------------------------+-------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_collision_mask**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_collision_mask**\ (\ )

The layers against which the collision check will be done. See `Collision layers and masks <../tutorials/physics/physics_introduction.html#collision-layers-and-masks>`__ in the documentation for more information.


----





- |void| **set_margin**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_margin**\ (\ )

When the collision check is made, a candidate length for the SpringArm3D is given.

The margin is then subtracted to this length and the translation is applied to the child objects of the SpringArm3D.

This margin is useful for when the SpringArm3D has a [Camera3D](class_camera3d.md) as a child node: without the margin, the [Camera3D](class_camera3d.md) would be placed on the exact point of collision, while with the margin the [Camera3D](class_camera3d.md) would be placed close to the point of collision.


----





- |void| **set_shape**\ (\ value\: [Shape3D](class_shape3d.md)\ )
- [Shape3D](class_shape3d.md) **get_shape**\ (\ )

The [Shape3D](class_shape3d.md) to use for the SpringArm3D.

When the shape is set, the SpringArm3D will cast the [Shape3D](class_shape3d.md) on its z axis instead of performing a ray cast.


----





- |void| **set_length**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_length**\ (\ )

The maximum extent of the SpringArm3D. This is used as a length for both the ray and the shape cast used internally to calculate the desired position of the SpringArm3D's child nodes.

To know more about how to perform a shape cast or a ray cast, please consult the [PhysicsDirectSpaceState3D](class_physicsdirectspacestate3d.md) documentation.


----



## Method Descriptions




|void| **add_excluded_object**\ (\ RID\: [RID](class_rid.md)\ ) `🔗`

Adds the [PhysicsBody3D](class_physicsbody3d.md) object with the given [RID](class_rid.md) to the list of [PhysicsBody3D](class_physicsbody3d.md) objects excluded from the collision check.


----



|void| **clear_excluded_objects**\ (\ ) `🔗`

Clears the list of [PhysicsBody3D](class_physicsbody3d.md) objects excluded from the collision check.


----




Returns the spring arm's current length.


----




Removes the given [RID](class_rid.md) from the list of [PhysicsBody3D](class_physicsbody3d.md) objects excluded from the collision check.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [int](class_int.md) · [float](class_float.md) · [Shape3D](class_shape3d.md) · [RID](class_rid.md) · [bool](class_bool.md) · [Camera3D](class_camera3d.md) · [PhysicsDirectSpaceState3D](class_physicsdirectspacestate3d.md) · [PhysicsBody3D](class_physicsbody3d.md) · [Third-person camera with spring arm](../tutorials/3d/spring_arm.md)
