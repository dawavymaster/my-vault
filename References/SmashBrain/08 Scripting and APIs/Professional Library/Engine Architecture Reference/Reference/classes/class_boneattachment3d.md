---
title: "Godot 4.7 - BoneAttachment3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "animation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_boneattachment3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_boneattachment3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_boneattachment3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# BoneAttachment3D


**Inherits:** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

А node that dynamically copies or overrides the 3D transform of a bone in its parent [Skeleton3D](class_skeleton3d.md).



## Description


This node selects a bone in a [Skeleton3D](class_skeleton3d.md) and attaches to it. This means that the **BoneAttachment3D** node will either dynamically copy or override the 3D transform of the selected bone.



## Properties




```text
+---------------------------------------------------------------------+-------------------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                               | :ref:`bone_idx<class_BoneAttachment3D_property_bone_idx>`                           | ``-1``                                                                        |
+---------------------------------------------------------------------+-------------------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                         | :ref:`bone_name<class_BoneAttachment3D_property_bone_name>`                         | ``""``                                                                        |
+---------------------------------------------------------------------+-------------------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`NodePath<class_NodePath>`                                     | :ref:`external_skeleton<class_BoneAttachment3D_property_external_skeleton>`         |                                                                               |
+---------------------------------------------------------------------+-------------------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                             | :ref:`override_pose<class_BoneAttachment3D_property_override_pose>`                 | ``false``                                                                     |
+---------------------------------------------------------------------+-------------------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`PhysicsInterpolationMode<enum_Node_PhysicsInterpolationMode>` | physics_interpolation_mode                                                          | ``2`` (overrides :ref:`Node<class_Node_property_physics_interpolation_mode>`) |
+---------------------------------------------------------------------+-------------------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                             | :ref:`use_external_skeleton<class_BoneAttachment3D_property_use_external_skeleton>` | ``false``                                                                     |
+---------------------------------------------------------------------+-------------------------------------------------------------------------------------+-------------------------------------------------------------------------------+
```




## Methods




```text
+-------------------------------------+-----------------------------------------------------------------------------------+
| :ref:`Skeleton3D<class_Skeleton3D>` | :ref:`get_skeleton<class_BoneAttachment3D_method_get_skeleton>`\ (\ )             |
+-------------------------------------+-----------------------------------------------------------------------------------+
| |void|                              | :ref:`on_skeleton_update<class_BoneAttachment3D_method_on_skeleton_update>`\ (\ ) |
+-------------------------------------+-----------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_bone_idx**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_bone_idx**\ (\ )

The index of the attached bone.


----





- |void| **set_bone_name**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_bone_name**\ (\ )

The name of the attached bone.


----





- |void| **set_external_skeleton**\ (\ value\: [NodePath](class_nodepath.md)\ )
- [NodePath](class_nodepath.md) **get_external_skeleton**\ (\ )

The [NodePath](class_nodepath.md) to the external [Skeleton3D](class_skeleton3d.md) node.


----





- |void| **set_override_pose**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_override_pose**\ (\ )

Whether the **BoneAttachment3D** node will override the bone pose of the bone it is attached to. When set to `true`, the **BoneAttachment3D** node can change the pose of the bone. When set to `false`, the **BoneAttachment3D** will always be set to the bone's transform.

**Note:** This override performs interruptively in the skeleton update process using signals due to the old design. It may cause unintended behavior when used at the same time with [SkeletonModifier3D](class_skeletonmodifier3d.md).


----





- |void| **set_use_external_skeleton**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_use_external_skeleton**\ (\ )

Whether the **BoneAttachment3D** node will use an external [Skeleton3D](class_skeleton3d.md) node rather than attempting to use its parent node as the [Skeleton3D](class_skeleton3d.md). When set to `true`, the **BoneAttachment3D** node will use the external [Skeleton3D](class_skeleton3d.md) node set in `external_skeleton`.


----



## Method Descriptions





Returns the parent or external [Skeleton3D](class_skeleton3d.md) node if it exists, otherwise returns `null`.


----



|void| **on_skeleton_update**\ (\ ) `🔗`

A function that is called automatically when the [Skeleton3D](class_skeleton3d.md) is updated. This function is where the **BoneAttachment3D** node updates its position so it is correctly bound when it is *not* set to override the bone pose.

Related: [Animation hub](../../Topic%20Hubs/Animation.md) · [Library index](../../INDEX.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [Skeleton3D](class_skeleton3d.md) · [int](class_int.md) · [String](class_string.md) · [NodePath](class_nodepath.md) · [bool](class_bool.md) · [SkeletonModifier3D](class_skeletonmodifier3d.md)
