---
title: "Godot 4.7 - Joint3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_joint3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_joint3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_joint3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Joint3D


**Inherits:** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [ConeTwistJoint3D](class_conetwistjoint3d.md), [Generic6DOFJoint3D](class_generic6dofjoint3d.md), [HingeJoint3D](class_hingejoint3d.md), [PinJoint3D](class_pinjoint3d.md), [SliderJoint3D](class_sliderjoint3d.md)

Abstract base class for all 3D physics joints.



## Description


Abstract base class for all joints in 3D physics. 3D joints bind together two physics bodies (`node_a` and `node_b`) and apply a constraint. If only one body is defined, it is attached to a fixed [StaticBody3D](class_staticbody3d.md) without collision shapes.



## Tutorials


- [3D Truck Town Demo](https://godotengine.org/asset-library/asset/2752)



## Properties




```text
+---------------------------------+------------------------------------------------------------------------------------------+------------------+
| :ref:`bool<class_bool>`         | :ref:`exclude_nodes_from_collision<class_Joint3D_property_exclude_nodes_from_collision>` | ``true``         |
+---------------------------------+------------------------------------------------------------------------------------------+------------------+
| :ref:`NodePath<class_NodePath>` | :ref:`node_a<class_Joint3D_property_node_a>`                                             | ``NodePath("")`` |
+---------------------------------+------------------------------------------------------------------------------------------+------------------+
| :ref:`NodePath<class_NodePath>` | :ref:`node_b<class_Joint3D_property_node_b>`                                             | ``NodePath("")`` |
+---------------------------------+------------------------------------------------------------------------------------------+------------------+
| :ref:`int<class_int>`           | :ref:`solver_priority<class_Joint3D_property_solver_priority>`                           | ``1``            |
+---------------------------------+------------------------------------------------------------------------------------------+------------------+
```




## Methods




```text
+-----------------------+------------------------------------------------------------+
| :ref:`RID<class_RID>` | :ref:`get_rid<class_Joint3D_method_get_rid>`\ (\ ) |const| |
+-----------------------+------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_exclude_nodes_from_collision**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_exclude_nodes_from_collision**\ (\ )

If `true`, the two bodies bound together do not collide with each other.


----





- |void| **set_node_a**\ (\ value\: [NodePath](class_nodepath.md)\ )
- [NodePath](class_nodepath.md) **get_node_a**\ (\ )

Path to the first node (A) attached to the joint. The node must inherit [PhysicsBody3D](class_physicsbody3d.md).

If left empty and `node_b` is set, the body is attached to a fixed [StaticBody3D](class_staticbody3d.md) without collision shapes.


----





- |void| **set_node_b**\ (\ value\: [NodePath](class_nodepath.md)\ )
- [NodePath](class_nodepath.md) **get_node_b**\ (\ )

Path to the second node (B) attached to the joint. The node must inherit [PhysicsBody3D](class_physicsbody3d.md).

If left empty and `node_a` is set, the body is attached to a fixed [StaticBody3D](class_staticbody3d.md) without collision shapes.


----





- |void| **set_solver_priority**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_solver_priority**\ (\ )

The priority used to define which solver is executed first for multiple joints. The lower the value, the higher the priority.

**Note:** Only supported when using GodotPhysics3D. This property is ignored when using Jolt Physics.


----



## Method Descriptions





Returns the joint's internal [RID](class_rid.md) from the [PhysicsServer3D](class_physicsserver3d.md).

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [ConeTwistJoint3D](class_conetwistjoint3d.md) · [Generic6DOFJoint3D](class_generic6dofjoint3d.md) · [HingeJoint3D](class_hingejoint3d.md) · [PinJoint3D](class_pinjoint3d.md) · [SliderJoint3D](class_sliderjoint3d.md) · [StaticBody3D](class_staticbody3d.md) · [bool](class_bool.md) · [NodePath](class_nodepath.md) · [int](class_int.md) · [RID](class_rid.md) · [PhysicsBody3D](class_physicsbody3d.md) · [PhysicsServer3D](class_physicsserver3d.md)
