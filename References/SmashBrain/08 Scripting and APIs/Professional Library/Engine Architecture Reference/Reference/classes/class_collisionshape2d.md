---
title: "Godot 4.7 - CollisionShape2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_collisionshape2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_collisionshape2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_collisionshape2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# CollisionShape2D


**Inherits:** [Node2D](class_node2d.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A node that provides a [Shape2D](class_shape2d.md) to a [CollisionObject2D](class_collisionobject2d.md) parent.



## Description


A node that provides a [Shape2D](class_shape2d.md) to a [CollisionObject2D](class_collisionobject2d.md) parent and allows it to be edited. This can give a detection shape to an [Area2D](class_area2d.md) or turn a [PhysicsBody2D](class_physicsbody2d.md) into a solid object.



## Tutorials


- [Physics introduction](../tutorials/physics/physics_introduction.md)

- [2D Dodge The Creeps Demo](https://godotengine.org/asset-library/asset/2712)

- [2D Pong Demo](https://godotengine.org/asset-library/asset/2728)

- [2D Kinematic Character Demo](https://godotengine.org/asset-library/asset/2719)



## Properties




```text
+-------------------------------+-------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`Color<class_Color>`     | :ref:`debug_color<class_CollisionShape2D_property_debug_color>`                                 | ``Color(0, 0, 0, 0)`` |
+-------------------------------+-------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`       | :ref:`disabled<class_CollisionShape2D_property_disabled>`                                       | ``false``             |
+-------------------------------+-------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`       | :ref:`one_way_collision<class_CollisionShape2D_property_one_way_collision>`                     | ``false``             |
+-------------------------------+-------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`one_way_collision_direction<class_CollisionShape2D_property_one_way_collision_direction>` | ``Vector2(0, 1)``     |
+-------------------------------+-------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`     | :ref:`one_way_collision_margin<class_CollisionShape2D_property_one_way_collision_margin>`       | ``1.0``               |
+-------------------------------+-------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`Shape2D<class_Shape2D>` | :ref:`shape<class_CollisionShape2D_property_shape>`                                             |                       |
+-------------------------------+-------------------------------------------------------------------------------------------------+-----------------------+
```



----



## Property Descriptions






- |void| **set_debug_color**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_debug_color**\ (\ )

The collision shape color that is displayed in the editor, or in the running project if **Debug > Visible Collision Shapes** is checked at the top of the editor.

**Note:** The default value is [ProjectSettings.debug/shapes/collision/shape_color](class_projectsettings.md). The `Color(0, 0, 0, 0)` value documented here is a placeholder, and not the actual default debug color.


----





- |void| **set_disabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_disabled**\ (\ )

A disabled collision shape has no effect in the world. This property should be changed with [Object.set_deferred()](class_object.md).


----





- |void| **set_one_way_collision**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_one_way_collision_enabled**\ (\ )

Sets whether this collision shape should only detect collision on one side (top or bottom).

**Note:** This property has no effect if this **CollisionShape2D** is a child of an [Area2D](class_area2d.md) node.

**Note:** The one way collision direction can be configured by setting `one_way_collision_direction`.


----





- |void| **set_one_way_collision_direction**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_one_way_collision_direction**\ (\ )

The direction used for one-way collision.


----





- |void| **set_one_way_collision_margin**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_one_way_collision_margin**\ (\ )

The margin used for one-way collision (in pixels). Higher values will make the shape thicker, and work better for colliders that enter the shape at a high velocity.


----





- |void| **set_shape**\ (\ value\: [Shape2D](class_shape2d.md)\ )
- [Shape2D](class_shape2d.md) **get_shape**\ (\ )

The actual shape owned by this collision shape.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [Node2D](class_node2d.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [Shape2D](class_shape2d.md) · [CollisionObject2D](class_collisionobject2d.md) · [Area2D](class_area2d.md) · [PhysicsBody2D](class_physicsbody2d.md) · [Color](class_color.md) · [bool](class_bool.md) · [Vector2](class_vector2.md) · [float](class_float.md) · [ProjectSettings](class_projectsettings.md) · [Physics introduction](../tutorials/physics/physics_introduction.md)
