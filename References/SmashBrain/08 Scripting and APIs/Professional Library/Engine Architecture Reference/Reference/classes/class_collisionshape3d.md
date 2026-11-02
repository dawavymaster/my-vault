---
title: "Godot 4.7 - CollisionShape3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_collisionshape3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_collisionshape3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_collisionshape3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# CollisionShape3D


**Inherits:** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A node that provides a [Shape3D](class_shape3d.md) to a [CollisionObject3D](class_collisionobject3d.md) parent.



## Description


A node that provides a [Shape3D](class_shape3d.md) to a [CollisionObject3D](class_collisionobject3d.md) parent and allows it to be edited. This can give a detection shape to an [Area3D](class_area3d.md) or turn a [PhysicsBody3D](class_physicsbody3d.md) into a solid object.

**Warning:** A non-uniformly scaled **CollisionShape3D** will likely not behave as expected. Make sure to keep its scale the same on all axes and adjust its `shape` resource instead.



## Tutorials


- [Physics introduction](../tutorials/physics/physics_introduction.md)

- [3D Kinematic Character Demo](https://godotengine.org/asset-library/asset/2739)

- [3D Platformer Demo](https://godotengine.org/asset-library/asset/2748)

- [Third Person Shooter (TPS) Demo](https://godotengine.org/asset-library/asset/2710)



## Properties




```text
+-------------------------------+-----------------------------------------------------------------+-----------------------+
| :ref:`Color<class_Color>`     | :ref:`debug_color<class_CollisionShape3D_property_debug_color>` | ``Color(0, 0, 0, 0)`` |
+-------------------------------+-----------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`       | :ref:`debug_fill<class_CollisionShape3D_property_debug_fill>`   | ``true``              |
+-------------------------------+-----------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`       | :ref:`disabled<class_CollisionShape3D_property_disabled>`       | ``false``             |
+-------------------------------+-----------------------------------------------------------------+-----------------------+
| :ref:`Shape3D<class_Shape3D>` | :ref:`shape<class_CollisionShape3D_property_shape>`             |                       |
+-------------------------------+-----------------------------------------------------------------+-----------------------+
```




## Methods




```text
+--------+---------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`make_convex_from_siblings<class_CollisionShape3D_method_make_convex_from_siblings>`\ (\ )                           |
+--------+---------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`resource_changed<class_CollisionShape3D_method_resource_changed>`\ (\ resource\: :ref:`Resource<class_Resource>`\ ) |
+--------+---------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_debug_color**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_debug_color**\ (\ )

The collision shape color that is displayed in the editor, or in the running project if **Debug > Visible Collision Shapes** is checked at the top of the editor.

**Note:** The default value is [ProjectSettings.debug/shapes/collision/shape_color](class_projectsettings.md). The `Color(0, 0, 0, 0)` value documented here is a placeholder, and not the actual default debug color.


----





- |void| **set_enable_debug_fill**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_enable_debug_fill**\ (\ )

If `true`, when the shape is displayed, it will show a solid fill color in addition to its wireframe.


----





- |void| **set_disabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_disabled**\ (\ )

A disabled collision shape has no effect in the world. This property should be changed with [Object.set_deferred()](class_object.md).


----





- |void| **set_shape**\ (\ value\: [Shape3D](class_shape3d.md)\ )
- [Shape3D](class_shape3d.md) **get_shape**\ (\ )

The actual shape owned by this collision shape.


----



## Method Descriptions




|void| **make_convex_from_siblings**\ (\ ) `🔗`

Sets the collision shape's shape to the addition of all its convexed [MeshInstance3D](class_meshinstance3d.md) siblings geometry.


----



|void| **resource_changed**\ (\ resource\: [Resource](class_resource.md)\ ) `🔗`

**Deprecated:** Use [Resource.changed](class_resource.md) instead.

This method does nothing.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [Shape3D](class_shape3d.md) · [CollisionObject3D](class_collisionobject3d.md) · [Area3D](class_area3d.md) · [PhysicsBody3D](class_physicsbody3d.md) · [Color](class_color.md) · [bool](class_bool.md) · [Resource](class_resource.md) · [ProjectSettings](class_projectsettings.md) · [MeshInstance3D](class_meshinstance3d.md) · [Physics introduction](../tutorials/physics/physics_introduction.md)
