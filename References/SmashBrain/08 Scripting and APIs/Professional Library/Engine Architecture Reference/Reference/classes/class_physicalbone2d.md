---
title: "Godot 4.7 - PhysicalBone2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "animation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_physicalbone2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_physicalbone2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_physicalbone2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# PhysicalBone2D


**Inherits:** [RigidBody2D](class_rigidbody2d.md) **<** [PhysicsBody2D](class_physicsbody2d.md) **<** [CollisionObject2D](class_collisionobject2d.md) **<** [Node2D](class_node2d.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A [RigidBody2D](class_rigidbody2d.md)-derived node used to make [Bone2D](class_bone2d.md)\ s in a [Skeleton2D](class_skeleton2d.md) react to physics.



## Description


The **PhysicalBone2D** node is a [RigidBody2D](class_rigidbody2d.md)-based node that can be used to make [Bone2D](class_bone2d.md)\ s in a [Skeleton2D](class_skeleton2d.md) react to physics.

**Note:** To make the [Bone2D](class_bone2d.md)\ s visually follow the **PhysicalBone2D** node, use a [SkeletonModification2DPhysicalBones](class_skeletonmodification2dphysicalbones.md) modification on the [Skeleton2D](class_skeleton2d.md) parent.

**Note:** The **PhysicalBone2D** node does not automatically create a [Joint2D](class_joint2d.md) node to keep **PhysicalBone2D** nodes together. They must be created manually. For most cases, you want to use a [PinJoint2D](https://docs.godotengine.org/en/4.7/classes/class_pinjoint2d.html) node. The **PhysicalBone2D** node will automatically configure the [Joint2D](class_joint2d.md) node once it's been added as a child node.



## Properties




```text
+---------------------------------+-----------------------------------------------------------------------------------------------+------------------+
| :ref:`bool<class_bool>`         | :ref:`auto_configure_joint<class_PhysicalBone2D_property_auto_configure_joint>`               | ``true``         |
+---------------------------------+-----------------------------------------------------------------------------------------------+------------------+
| :ref:`int<class_int>`           | :ref:`bone2d_index<class_PhysicalBone2D_property_bone2d_index>`                               | ``-1``           |
+---------------------------------+-----------------------------------------------------------------------------------------------+------------------+
| :ref:`NodePath<class_NodePath>` | :ref:`bone2d_nodepath<class_PhysicalBone2D_property_bone2d_nodepath>`                         | ``NodePath("")`` |
+---------------------------------+-----------------------------------------------------------------------------------------------+------------------+
| :ref:`bool<class_bool>`         | :ref:`follow_bone_when_simulating<class_PhysicalBone2D_property_follow_bone_when_simulating>` | ``false``        |
+---------------------------------+-----------------------------------------------------------------------------------------------+------------------+
| :ref:`bool<class_bool>`         | :ref:`simulate_physics<class_PhysicalBone2D_property_simulate_physics>`                       | ``false``        |
+---------------------------------+-----------------------------------------------------------------------------------------------+------------------+
```




## Methods




```text
+-------------------------------+-----------------------------------------------------------------------------------------------+
| :ref:`Joint2D<class_Joint2D>` | :ref:`get_joint<class_PhysicalBone2D_method_get_joint>`\ (\ ) |const|                         |
+-------------------------------+-----------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`       | :ref:`is_simulating_physics<class_PhysicalBone2D_method_is_simulating_physics>`\ (\ ) |const| |
+-------------------------------+-----------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_auto_configure_joint**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_auto_configure_joint**\ (\ )

If `true`, the **PhysicalBone2D** will automatically configure the first [Joint2D](class_joint2d.md) child node. The automatic configuration is limited to setting up the node properties and positioning the [Joint2D](class_joint2d.md).


----





- |void| **set_bone2d_index**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_bone2d_index**\ (\ )

The index of the [Bone2D](class_bone2d.md) that this **PhysicalBone2D** should simulate.


----





- |void| **set_bone2d_nodepath**\ (\ value\: [NodePath](class_nodepath.md)\ )
- [NodePath](class_nodepath.md) **get_bone2d_nodepath**\ (\ )

The [NodePath](class_nodepath.md) to the [Bone2D](class_bone2d.md) that this **PhysicalBone2D** should simulate.


----





- |void| **set_follow_bone_when_simulating**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_follow_bone_when_simulating**\ (\ )

If `true`, the **PhysicalBone2D** will keep the transform of the bone it is bound to when simulating physics.


----





- |void| **set_simulate_physics**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_simulate_physics**\ (\ )

If `true`, the **PhysicalBone2D** will start simulating using physics. If `false`, the **PhysicalBone2D** will follow the transform of the [Bone2D](class_bone2d.md) node.

**Note:** To have the [Bone2D](class_bone2d.md)\ s visually follow the **PhysicalBone2D**, use a [SkeletonModification2DPhysicalBones](class_skeletonmodification2dphysicalbones.md) modification on the [Skeleton2D](class_skeleton2d.md) node with the [Bone2D](class_bone2d.md) nodes.


----



## Method Descriptions





Returns the first [Joint2D](class_joint2d.md) child node, if one exists. This is mainly a helper function to make it easier to get the [Joint2D](class_joint2d.md) that the **PhysicalBone2D** is autoconfiguring.


----




Returns a boolean that indicates whether the **PhysicalBone2D** is running and simulating using the Godot 2D physics engine. When `true`, the PhysicalBone2D node is using physics.

Related: [Animation hub](../../Topic%20Hubs/Animation.md) · [Library index](../../INDEX.md) · [RigidBody2D](class_rigidbody2d.md) · [PhysicsBody2D](class_physicsbody2d.md) · [CollisionObject2D](class_collisionobject2d.md) · [Node2D](class_node2d.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [Bone2D](class_bone2d.md) · [Skeleton2D](class_skeleton2d.md) · [SkeletonModification2DPhysicalBones](class_skeletonmodification2dphysicalbones.md) · [Joint2D](class_joint2d.md) · [bool](class_bool.md) · [int](class_int.md) · [NodePath](class_nodepath.md)
