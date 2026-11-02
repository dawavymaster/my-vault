---
title: "Godot 4.7 - PhysicsPointQueryParameters2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_physicspointqueryparameters2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_physicspointqueryparameters2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_physicspointqueryparameters2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# PhysicsPointQueryParameters2D


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Provides parameters for [PhysicsDirectSpaceState2D.intersect_point()](class_physicsdirectspacestate2d.md).



## Description


By changing various properties of this object, such as the point position, you can configure the parameters for [PhysicsDirectSpaceState2D.intersect_point()](class_physicsdirectspacestate2d.md).



## Properties




```text
+----------------------------------------------------+----------------------------------------------------------------------------------------------+-------------------+
| :ref:`int<class_int>`                              | :ref:`canvas_instance_id<class_PhysicsPointQueryParameters2D_property_canvas_instance_id>`   | ``0``             |
+----------------------------------------------------+----------------------------------------------------------------------------------------------+-------------------+
| :ref:`bool<class_bool>`                            | :ref:`collide_with_areas<class_PhysicsPointQueryParameters2D_property_collide_with_areas>`   | ``false``         |
+----------------------------------------------------+----------------------------------------------------------------------------------------------+-------------------+
| :ref:`bool<class_bool>`                            | :ref:`collide_with_bodies<class_PhysicsPointQueryParameters2D_property_collide_with_bodies>` | ``true``          |
+----------------------------------------------------+----------------------------------------------------------------------------------------------+-------------------+
| :ref:`int<class_int>`                              | :ref:`collision_mask<class_PhysicsPointQueryParameters2D_property_collision_mask>`           | ``4294967295``    |
+----------------------------------------------------+----------------------------------------------------------------------------------------------+-------------------+
| :ref:`Array<class_Array>`\[:ref:`RID<class_RID>`\] | :ref:`exclude<class_PhysicsPointQueryParameters2D_property_exclude>`                         | ``[]``            |
+----------------------------------------------------+----------------------------------------------------------------------------------------------+-------------------+
| :ref:`Vector2<class_Vector2>`                      | :ref:`position<class_PhysicsPointQueryParameters2D_property_position>`                       | ``Vector2(0, 0)`` |
+----------------------------------------------------+----------------------------------------------------------------------------------------------+-------------------+
```



----



## Property Descriptions






- |void| **set_canvas_instance_id**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_canvas_instance_id**\ (\ )

If different from `0`, restricts the query to a specific canvas layer specified by its instance ID. See [Object.get_instance_id()](class_object.md).

If `0`, restricts the query to the Viewport's default canvas layer.


----





- |void| **set_collide_with_areas**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_collide_with_areas_enabled**\ (\ )

If `true`, the query will take [Area2D](class_area2d.md)\ s into account.


----





- |void| **set_collide_with_bodies**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_collide_with_bodies_enabled**\ (\ )

If `true`, the query will take [PhysicsBody2D](class_physicsbody2d.md)\ s into account.


----





- |void| **set_collision_mask**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_collision_mask**\ (\ )

The physics layers the query will detect (as a bitmask). By default, all collision layers are detected. See `Collision layers and masks <../tutorials/physics/physics_introduction.html#collision-layers-and-masks>`__ in the documentation for more information.


----





- |void| **set_exclude**\ (\ value\: [Array](class_array.md)\[[RID](class_rid.md)\]\ )
- [Array](class_array.md)\[[RID](class_rid.md)\] **get_exclude**\ (\ )

The list of object [RID](class_rid.md)\ s that will be excluded from collisions. Use [CollisionObject2D.get_rid()](class_collisionobject2d.md) to get the [RID](class_rid.md) associated with a [CollisionObject2D](class_collisionobject2d.md)-derived node.

**Note:** The returned array is copied and any changes to it will not update the original property value. To update the value you need to modify the returned array, and then assign it to the property again.


----





- |void| **set_position**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_position**\ (\ )

The position being queried for, in global coordinates.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [PhysicsDirectSpaceState2D](class_physicsdirectspacestate2d.md) · [int](class_int.md) · [bool](class_bool.md) · [Array](class_array.md) · [RID](class_rid.md) · [Vector2](class_vector2.md) · [Area2D](class_area2d.md) · [PhysicsBody2D](class_physicsbody2d.md) · [CollisionObject2D](class_collisionobject2d.md)
