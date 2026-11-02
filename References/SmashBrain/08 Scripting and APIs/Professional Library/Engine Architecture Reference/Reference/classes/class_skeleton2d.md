---
title: "Godot 4.7 - Skeleton2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "animation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_skeleton2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_skeleton2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_skeleton2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Skeleton2D


**Inherits:** [Node2D](class_node2d.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

The parent of a hierarchy of [Bone2D](class_bone2d.md)\ s, used to create a 2D skeletal animation.



## Description


**Skeleton2D** parents a hierarchy of [Bone2D](class_bone2d.md) nodes. It holds a reference to each [Bone2D](class_bone2d.md)'s rest pose and acts as a single point of access to its bones.

To set up different types of inverse kinematics for the given Skeleton2D, a [SkeletonModificationStack2D](class_skeletonmodificationstack2d.md) should be created. The inverse kinematics be applied by increasing [SkeletonModificationStack2D.modification_count](class_skeletonmodificationstack2d.md) and creating the desired number of modifications.



## Tutorials


- [2D skeletons](../tutorials/animation/2d_skeletons.md)



## Methods




```text
+-----------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                | :ref:`execute_modifications<class_Skeleton2D_method_execute_modifications>`\ (\ delta\: :ref:`float<class_float>`, execution_mode\: :ref:`int<class_int>`\ )                                                                                                         |
+-----------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Bone2D<class_Bone2D>`                                           | :ref:`get_bone<class_Skeleton2D_method_get_bone>`\ (\ idx\: :ref:`int<class_int>`\ )                                                                                                                                                                                 |
+-----------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                                 | :ref:`get_bone_count<class_Skeleton2D_method_get_bone_count>`\ (\ ) |const|                                                                                                                                                                                          |
+-----------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform2D<class_Transform2D>`                                 | :ref:`get_bone_local_pose_override<class_Skeleton2D_method_get_bone_local_pose_override>`\ (\ bone_idx\: :ref:`int<class_int>`\ )                                                                                                                                    |
+-----------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`SkeletonModificationStack2D<class_SkeletonModificationStack2D>` | :ref:`get_modification_stack<class_Skeleton2D_method_get_modification_stack>`\ (\ ) |const|                                                                                                                                                                          |
+-----------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`RID<class_RID>`                                                 | :ref:`get_skeleton<class_Skeleton2D_method_get_skeleton>`\ (\ ) |const|                                                                                                                                                                                              |
+-----------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                | :ref:`set_bone_local_pose_override<class_Skeleton2D_method_set_bone_local_pose_override>`\ (\ bone_idx\: :ref:`int<class_int>`, override_pose\: :ref:`Transform2D<class_Transform2D>`, strength\: :ref:`float<class_float>`, persistent\: :ref:`bool<class_bool>`\ ) |
+-----------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                | :ref:`set_modification_stack<class_Skeleton2D_method_set_modification_stack>`\ (\ modification_stack\: :ref:`SkeletonModificationStack2D<class_SkeletonModificationStack2D>`\ )                                                                                      |
+-----------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**bone_setup_changed**\ (\ ) `🔗`

Emitted when the [Bone2D](class_bone2d.md) setup attached to this skeletons changes. This is primarily used internally within the skeleton.


----



## Method Descriptions




|void| **execute_modifications**\ (\ delta\: [float](class_float.md), execution_mode\: [int](class_int.md)\ ) `🔗`

Executes all the modifications on the [SkeletonModificationStack2D](class_skeletonmodificationstack2d.md), if the Skeleton2D has one assigned.


----




Returns a [Bone2D](class_bone2d.md) from the node hierarchy parented by Skeleton2D. The object to return is identified by the parameter `idx`. Bones are indexed by descending the node hierarchy from top to bottom, adding the children of each branch before moving to the next sibling.


----




Returns the number of [Bone2D](class_bone2d.md) nodes in the node hierarchy parented by Skeleton2D.


----




Returns the local pose override transform for `bone_idx`.


----




Returns the [SkeletonModificationStack2D](class_skeletonmodificationstack2d.md) attached to this skeleton, if one exists.


----




Returns the [RID](class_rid.md) of a Skeleton2D instance.


----



|void| **set_bone_local_pose_override**\ (\ bone_idx\: [int](class_int.md), override_pose\: [Transform2D](class_transform2d.md), strength\: [float](class_float.md), persistent\: [bool](class_bool.md)\ ) `🔗`

Sets the local pose transform, `override_pose`, for the bone at `bone_idx`.

\ `strength` is the interpolation strength that will be used when applying the pose, and `persistent` determines if the applied pose will remain.

**Note:** The pose transform needs to be a local transform relative to the [Bone2D](class_bone2d.md) node at `bone_idx`!


----



|void| **set_modification_stack**\ (\ modification_stack\: [SkeletonModificationStack2D](class_skeletonmodificationstack2d.md)\ ) `🔗`

Sets the [SkeletonModificationStack2D](class_skeletonmodificationstack2d.md) attached to this skeleton.

Related: [Animation hub](../../Topic%20Hubs/Animation.md) · [Library index](../../INDEX.md) · [Node2D](class_node2d.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [Bone2D](class_bone2d.md) · [SkeletonModificationStack2D](class_skeletonmodificationstack2d.md) · [float](class_float.md) · [int](class_int.md) · [Transform2D](class_transform2d.md) · [RID](class_rid.md) · [bool](class_bool.md) · [2D skeletons](../tutorials/animation/2d_skeletons.md)
