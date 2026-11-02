---
title: "Godot 4.7 - SkeletonModification2DPhysicalBones"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "animation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_skeletonmodification2dphysicalbones.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_skeletonmodification2dphysicalbones.rst) · [Unmodified local source](../../Source%20Files/classes/class_skeletonmodification2dphysicalbones.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# SkeletonModification2DPhysicalBones


**Experimental:** Physical bones may be changed in the future to perform the position update of [Bone2D](class_bone2d.md) on their own, without needing this resource.

**Inherits:** [SkeletonModification2D](class_skeletonmodification2d.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A modification that applies the transforms of [PhysicalBone2D](class_physicalbone2d.md) nodes to [Bone2D](class_bone2d.md) nodes.



## Description


This modification takes the transforms of [PhysicalBone2D](class_physicalbone2d.md) nodes and applies them to [Bone2D](class_bone2d.md) nodes. This allows the [Bone2D](class_bone2d.md) nodes to react to physics thanks to the linked [PhysicalBone2D](class_physicalbone2d.md) nodes.



## Properties




```text
+-----------------------+------------------------------------------------------------------------------------------------------------------+-------+
| :ref:`int<class_int>` | :ref:`physical_bone_chain_length<class_SkeletonModification2DPhysicalBones_property_physical_bone_chain_length>` | ``0`` |
+-----------------------+------------------------------------------------------------------------------------------------------------------+-------+
```




## Methods




```text
+---------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                          | :ref:`fetch_physical_bones<class_SkeletonModification2DPhysicalBones_method_fetch_physical_bones>`\ (\ )                                                                                               |
+---------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`NodePath<class_NodePath>` | :ref:`get_physical_bone_node<class_SkeletonModification2DPhysicalBones_method_get_physical_bone_node>`\ (\ joint_idx\: :ref:`int<class_int>`\ ) |const|                                                |
+---------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                          | :ref:`set_physical_bone_node<class_SkeletonModification2DPhysicalBones_method_set_physical_bone_node>`\ (\ joint_idx\: :ref:`int<class_int>`, physicalbone2d_node\: :ref:`NodePath<class_NodePath>`\ ) |
+---------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                          | :ref:`start_simulation<class_SkeletonModification2DPhysicalBones_method_start_simulation>`\ (\ bones\: :ref:`Array<class_Array>`\[:ref:`StringName<class_StringName>`\] = []\ )                        |
+---------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                          | :ref:`stop_simulation<class_SkeletonModification2DPhysicalBones_method_stop_simulation>`\ (\ bones\: :ref:`Array<class_Array>`\[:ref:`StringName<class_StringName>`\] = []\ )                          |
+---------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_physical_bone_chain_length**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_physical_bone_chain_length**\ (\ )

The number of [PhysicalBone2D](class_physicalbone2d.md) nodes linked in this modification.


----



## Method Descriptions




|void| **fetch_physical_bones**\ (\ ) `🔗`

Empties the list of [PhysicalBone2D](class_physicalbone2d.md) nodes and populates it with all [PhysicalBone2D](class_physicalbone2d.md) nodes that are children of the [Skeleton2D](class_skeleton2d.md).


----




Returns the [PhysicalBone2D](class_physicalbone2d.md) node at `joint_idx`.


----



|void| **set_physical_bone_node**\ (\ joint_idx\: [int](class_int.md), physicalbone2d_node\: [NodePath](class_nodepath.md)\ ) `🔗`

Sets the [PhysicalBone2D](class_physicalbone2d.md) node at `joint_idx`.

**Note:** This is just the index used for this modification, not the bone index used in the [Skeleton2D](class_skeleton2d.md).


----



|void| **start_simulation**\ (\ bones\: [Array](class_array.md)\[[StringName](class_stringname.md)\] = []\ ) `🔗`

Tell the [PhysicalBone2D](class_physicalbone2d.md) nodes to start simulating and interacting with the physics world.

Optionally, an array of bone names can be passed to this function, and that will cause only [PhysicalBone2D](class_physicalbone2d.md) nodes with those names to start simulating.


----



|void| **stop_simulation**\ (\ bones\: [Array](class_array.md)\[[StringName](class_stringname.md)\] = []\ ) `🔗`

Tell the [PhysicalBone2D](class_physicalbone2d.md) nodes to stop simulating and interacting with the physics world.

Optionally, an array of bone names can be passed to this function, and that will cause only [PhysicalBone2D](class_physicalbone2d.md) nodes with those names to stop simulating.

Related: [Animation hub](../../Topic%20Hubs/Animation.md) · [Library index](../../INDEX.md) · [Bone2D](class_bone2d.md) · [SkeletonModification2D](class_skeletonmodification2d.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [PhysicalBone2D](class_physicalbone2d.md) · [int](class_int.md) · [NodePath](class_nodepath.md) · [Array](class_array.md) · [StringName](class_stringname.md) · [Skeleton2D](class_skeleton2d.md)
