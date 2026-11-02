---
title: "Godot 4.7 - Joint2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_joint2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_joint2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_joint2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Joint2D


**Inherits:** [Node2D](class_node2d.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [DampedSpringJoint2D](class_dampedspringjoint2d.md), [GrooveJoint2D](https://docs.godotengine.org/en/4.7/classes/class_groovejoint2d.html), [PinJoint2D](https://docs.godotengine.org/en/4.7/classes/class_pinjoint2d.html)

Abstract base class for all 2D physics joints.



## Description


Abstract base class for all joints in 2D physics. 2D joints bind together two physics bodies (`node_a` and `node_b`) and apply a constraint.



## Properties




```text
+---------------------------------+--------------------------------------------------------------------+------------------+
| :ref:`float<class_float>`       | :ref:`bias<class_Joint2D_property_bias>`                           | ``0.0``          |
+---------------------------------+--------------------------------------------------------------------+------------------+
| :ref:`bool<class_bool>`         | :ref:`disable_collision<class_Joint2D_property_disable_collision>` | ``true``         |
+---------------------------------+--------------------------------------------------------------------+------------------+
| :ref:`NodePath<class_NodePath>` | :ref:`node_a<class_Joint2D_property_node_a>`                       | ``NodePath("")`` |
+---------------------------------+--------------------------------------------------------------------+------------------+
| :ref:`NodePath<class_NodePath>` | :ref:`node_b<class_Joint2D_property_node_b>`                       | ``NodePath("")`` |
+---------------------------------+--------------------------------------------------------------------+------------------+
```




## Methods




```text
+-----------------------+------------------------------------------------------------+
| :ref:`RID<class_RID>` | :ref:`get_rid<class_Joint2D_method_get_rid>`\ (\ ) |const| |
+-----------------------+------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_bias**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_bias**\ (\ )

When `node_a` and `node_b` move in different directions the `bias` controls how fast the joint pulls them back to their original position. The lower the `bias` the more the two bodies can pull on the joint.

When set to `0`, the default value from [ProjectSettings.physics/2d/solver/default_constraint_bias](class_projectsettings.md) is used.


----





- |void| **set_exclude_nodes_from_collision**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_exclude_nodes_from_collision**\ (\ )

If `true`, the two bodies bound together do not collide with each other.


----





- |void| **set_node_a**\ (\ value\: [NodePath](class_nodepath.md)\ )
- [NodePath](class_nodepath.md) **get_node_a**\ (\ )

Path to the first body (A) attached to the joint. The node must inherit [PhysicsBody2D](class_physicsbody2d.md).


----





- |void| **set_node_b**\ (\ value\: [NodePath](class_nodepath.md)\ )
- [NodePath](class_nodepath.md) **get_node_b**\ (\ )

Path to the second body (B) attached to the joint. The node must inherit [PhysicsBody2D](class_physicsbody2d.md).


----



## Method Descriptions





Returns the joint's internal [RID](class_rid.md) from the [PhysicsServer2D](class_physicsserver2d.md).

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [Node2D](class_node2d.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [DampedSpringJoint2D](class_dampedspringjoint2d.md) · [float](class_float.md) · [bool](class_bool.md) · [NodePath](class_nodepath.md) · [RID](class_rid.md) · [ProjectSettings](class_projectsettings.md) · [PhysicsBody2D](class_physicsbody2d.md) · [PhysicsServer2D](class_physicsserver2d.md)
