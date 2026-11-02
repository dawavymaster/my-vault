---
title: "Godot 4.7 - SkeletonModification2DTwoBoneIK"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "animation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_skeletonmodification2dtwoboneik.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_skeletonmodification2dtwoboneik.rst) · [Unmodified local source](../../Source%20Files/classes/class_skeletonmodification2dtwoboneik.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# SkeletonModification2DTwoBoneIK


**Experimental:** This class may be changed or removed in future versions.

**Inherits:** [SkeletonModification2D](class_skeletonmodification2d.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A modification that rotates two bones using the law of cosines to reach the target.



## Description


This [SkeletonModification2D](class_skeletonmodification2d.md) uses an algorithm typically called TwoBoneIK. This algorithm works by leveraging the law of cosines and the lengths of the bones to figure out what rotation the bones currently have, and what rotation they need to make a complete triangle, where the first bone, the second bone, and the target form the three vertices of the triangle. Because the algorithm works by making a triangle, it can only operate on two bones.

TwoBoneIK is great for arms, legs, and really any joints that can be represented by just two bones that bend to reach a target. This solver is more lightweight than [SkeletonModification2DFABRIK](class_skeletonmodification2dfabrik.md), but gives similar, natural looking results.



## Properties




```text
+---------------------------------+--------------------------------------------------------------------------------------------------------+------------------+
| :ref:`bool<class_bool>`         | :ref:`flip_bend_direction<class_SkeletonModification2DTwoBoneIK_property_flip_bend_direction>`         | ``false``        |
+---------------------------------+--------------------------------------------------------------------------------------------------------+------------------+
| :ref:`float<class_float>`       | :ref:`target_maximum_distance<class_SkeletonModification2DTwoBoneIK_property_target_maximum_distance>` | ``0.0``          |
+---------------------------------+--------------------------------------------------------------------------------------------------------+------------------+
| :ref:`float<class_float>`       | :ref:`target_minimum_distance<class_SkeletonModification2DTwoBoneIK_property_target_minimum_distance>` | ``0.0``          |
+---------------------------------+--------------------------------------------------------------------------------------------------------+------------------+
| :ref:`NodePath<class_NodePath>` | :ref:`target_nodepath<class_SkeletonModification2DTwoBoneIK_property_target_nodepath>`                 | ``NodePath("")`` |
+---------------------------------+--------------------------------------------------------------------------------------------------------+------------------+
```




## Methods




```text
+---------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`NodePath<class_NodePath>` | :ref:`get_joint_one_bone2d_node<class_SkeletonModification2DTwoBoneIK_method_get_joint_one_bone2d_node>`\ (\ ) |const|                                        |
+---------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`           | :ref:`get_joint_one_bone_idx<class_SkeletonModification2DTwoBoneIK_method_get_joint_one_bone_idx>`\ (\ ) |const|                                              |
+---------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`NodePath<class_NodePath>` | :ref:`get_joint_two_bone2d_node<class_SkeletonModification2DTwoBoneIK_method_get_joint_two_bone2d_node>`\ (\ ) |const|                                        |
+---------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`           | :ref:`get_joint_two_bone_idx<class_SkeletonModification2DTwoBoneIK_method_get_joint_two_bone_idx>`\ (\ ) |const|                                              |
+---------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                          | :ref:`set_joint_one_bone2d_node<class_SkeletonModification2DTwoBoneIK_method_set_joint_one_bone2d_node>`\ (\ bone2d_node\: :ref:`NodePath<class_NodePath>`\ ) |
+---------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                          | :ref:`set_joint_one_bone_idx<class_SkeletonModification2DTwoBoneIK_method_set_joint_one_bone_idx>`\ (\ bone_idx\: :ref:`int<class_int>`\ )                    |
+---------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                          | :ref:`set_joint_two_bone2d_node<class_SkeletonModification2DTwoBoneIK_method_set_joint_two_bone2d_node>`\ (\ bone2d_node\: :ref:`NodePath<class_NodePath>`\ ) |
+---------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                          | :ref:`set_joint_two_bone_idx<class_SkeletonModification2DTwoBoneIK_method_set_joint_two_bone_idx>`\ (\ bone_idx\: :ref:`int<class_int>`\ )                    |
+---------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_flip_bend_direction**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_flip_bend_direction**\ (\ )

If `true`, the bones in the modification will bend outward as opposed to inwards when contracting. If `false`, the bones will bend inwards when contracting.


----





- |void| **set_target_maximum_distance**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_target_maximum_distance**\ (\ )

The maximum distance the target can be at. If the target is farther than this distance, the modification will solve as if it's at this maximum distance. When set to `0`, the modification will solve without distance constraints.


----





- |void| **set_target_minimum_distance**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_target_minimum_distance**\ (\ )

The minimum distance the target can be at. If the target is closer than this distance, the modification will solve as if it's at this minimum distance. When set to `0`, the modification will solve without distance constraints.


----





- |void| **set_target_node**\ (\ value\: [NodePath](class_nodepath.md)\ )
- [NodePath](class_nodepath.md) **get_target_node**\ (\ )

The NodePath to the node that is the target for the TwoBoneIK modification. This node is what the modification will use when bending the [Bone2D](class_bone2d.md) nodes.


----



## Method Descriptions





Returns the [Bone2D](class_bone2d.md) node that is being used as the first bone in the TwoBoneIK modification.


----




Returns the index of the [Bone2D](class_bone2d.md) node that is being used as the first bone in the TwoBoneIK modification.


----




Returns the [Bone2D](class_bone2d.md) node that is being used as the second bone in the TwoBoneIK modification.


----




Returns the index of the [Bone2D](class_bone2d.md) node that is being used as the second bone in the TwoBoneIK modification.


----



|void| **set_joint_one_bone2d_node**\ (\ bone2d_node\: [NodePath](class_nodepath.md)\ ) `🔗`

Sets the [Bone2D](class_bone2d.md) node that is being used as the first bone in the TwoBoneIK modification.


----



|void| **set_joint_one_bone_idx**\ (\ bone_idx\: [int](class_int.md)\ ) `🔗`

Sets the index of the [Bone2D](class_bone2d.md) node that is being used as the first bone in the TwoBoneIK modification.


----



|void| **set_joint_two_bone2d_node**\ (\ bone2d_node\: [NodePath](class_nodepath.md)\ ) `🔗`

Sets the [Bone2D](class_bone2d.md) node that is being used as the second bone in the TwoBoneIK modification.


----



|void| **set_joint_two_bone_idx**\ (\ bone_idx\: [int](class_int.md)\ ) `🔗`

Sets the index of the [Bone2D](class_bone2d.md) node that is being used as the second bone in the TwoBoneIK modification.

Related: [Animation hub](../../Topic%20Hubs/Animation.md) · [Library index](../../INDEX.md) · [SkeletonModification2D](class_skeletonmodification2d.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [SkeletonModification2DFABRIK](class_skeletonmodification2dfabrik.md) · [bool](class_bool.md) · [float](class_float.md) · [NodePath](class_nodepath.md) · [int](class_int.md) · [Bone2D](class_bone2d.md)
