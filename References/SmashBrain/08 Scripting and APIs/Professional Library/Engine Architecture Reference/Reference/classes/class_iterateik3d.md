---
title: "Godot 4.7 - IterateIK3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "animation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_iterateik3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_iterateik3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_iterateik3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# IterateIK3D


**Inherits:** [ChainIK3D](class_chainik3d.md) **<** [IKModifier3D](https://docs.godotengine.org/en/4.7/classes/class_ikmodifier3d.html) **<** [SkeletonModifier3D](class_skeletonmodifier3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [CCDIK3D](https://docs.godotengine.org/en/4.7/classes/class_ccdik3d.html), [FABRIK3D](https://docs.godotengine.org/en/4.7/classes/class_fabrik3d.html), [JacobianIK3D](https://docs.godotengine.org/en/4.7/classes/class_jacobianik3d.html)

A [SkeletonModifier3D](class_skeletonmodifier3d.md) to approach the goal by repeating small rotations.



## Description


Base class of [SkeletonModifier3D](class_skeletonmodifier3d.md) to approach the goal by repeating small rotations.

Each bone chain (setting) has one effector, which is processed in order of the setting list. You can set some limitations for each joint.

**Note:** All the methods in this class take an `index` parameter. This parameter specifies which setting list entry to return if the IK has multiple entries (e.g. `settings/<index>/target_node`).



## Properties




```text
+---------------------------+----------------------------------------------------------------------------+-----------------+
| :ref:`float<class_float>` | :ref:`angular_delta_limit<class_IterateIK3D_property_angular_delta_limit>` | ``0.034906585`` |
+---------------------------+----------------------------------------------------------------------------+-----------------+
| :ref:`bool<class_bool>`   | :ref:`deterministic<class_IterateIK3D_property_deterministic>`             | ``false``       |
+---------------------------+----------------------------------------------------------------------------+-----------------+
| :ref:`int<class_int>`     | :ref:`max_iterations<class_IterateIK3D_property_max_iterations>`           | ``4``           |
+---------------------------+----------------------------------------------------------------------------+-----------------+
| :ref:`float<class_float>` | :ref:`min_distance<class_IterateIK3D_property_min_distance>`               | ``0.001``       |
+---------------------------+----------------------------------------------------------------------------+-----------------+
| :ref:`int<class_int>`     | :ref:`setting_count<class_IterateIK3D_property_setting_count>`             | ``0``           |
+---------------------------+----------------------------------------------------------------------------+-----------------+
```




## Methods




```text
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`JointLimitation3D<class_JointLimitation3D>`                     | :ref:`get_joint_limitation<class_IterateIK3D_method_get_joint_limitation>`\ (\ index\: :ref:`int<class_int>`, joint\: :ref:`int<class_int>`\ ) |const|                                                                                                  |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`SecondaryDirection<enum_SkeletonModifier3D_SecondaryDirection>` | :ref:`get_joint_limitation_right_axis<class_IterateIK3D_method_get_joint_limitation_right_axis>`\ (\ index\: :ref:`int<class_int>`, joint\: :ref:`int<class_int>`\ ) |const|                                                                            |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                                         | :ref:`get_joint_limitation_right_axis_vector<class_IterateIK3D_method_get_joint_limitation_right_axis_vector>`\ (\ index\: :ref:`int<class_int>`, joint\: :ref:`int<class_int>`\ ) |const|                                                              |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Quaternion<class_Quaternion>`                                   | :ref:`get_joint_limitation_rotation_offset<class_IterateIK3D_method_get_joint_limitation_rotation_offset>`\ (\ index\: :ref:`int<class_int>`, joint\: :ref:`int<class_int>`\ ) |const|                                                                  |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`RotationAxis<enum_SkeletonModifier3D_RotationAxis>`             | :ref:`get_joint_rotation_axis<class_IterateIK3D_method_get_joint_rotation_axis>`\ (\ index\: :ref:`int<class_int>`, joint\: :ref:`int<class_int>`\ ) |const|                                                                                            |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                                         | :ref:`get_joint_rotation_axis_vector<class_IterateIK3D_method_get_joint_rotation_axis_vector>`\ (\ index\: :ref:`int<class_int>`, joint\: :ref:`int<class_int>`\ ) |const|                                                                              |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`NodePath<class_NodePath>`                                       | :ref:`get_target_node<class_IterateIK3D_method_get_target_node>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                                                                           |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                | :ref:`set_joint_limitation<class_IterateIK3D_method_set_joint_limitation>`\ (\ index\: :ref:`int<class_int>`, joint\: :ref:`int<class_int>`, limitation\: :ref:`JointLimitation3D<class_JointLimitation3D>`\ )                                          |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                | :ref:`set_joint_limitation_right_axis<class_IterateIK3D_method_set_joint_limitation_right_axis>`\ (\ index\: :ref:`int<class_int>`, joint\: :ref:`int<class_int>`, direction\: :ref:`SecondaryDirection<enum_SkeletonModifier3D_SecondaryDirection>`\ ) |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                | :ref:`set_joint_limitation_right_axis_vector<class_IterateIK3D_method_set_joint_limitation_right_axis_vector>`\ (\ index\: :ref:`int<class_int>`, joint\: :ref:`int<class_int>`, vector\: :ref:`Vector3<class_Vector3>`\ )                              |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                | :ref:`set_joint_limitation_rotation_offset<class_IterateIK3D_method_set_joint_limitation_rotation_offset>`\ (\ index\: :ref:`int<class_int>`, joint\: :ref:`int<class_int>`, offset\: :ref:`Quaternion<class_Quaternion>`\ )                            |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                | :ref:`set_joint_rotation_axis<class_IterateIK3D_method_set_joint_rotation_axis>`\ (\ index\: :ref:`int<class_int>`, joint\: :ref:`int<class_int>`, axis\: :ref:`RotationAxis<enum_SkeletonModifier3D_RotationAxis>`\ )                                  |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                | :ref:`set_joint_rotation_axis_vector<class_IterateIK3D_method_set_joint_rotation_axis_vector>`\ (\ index\: :ref:`int<class_int>`, joint\: :ref:`int<class_int>`, axis_vector\: :ref:`Vector3<class_Vector3>`\ )                                         |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                | :ref:`set_target_node<class_IterateIK3D_method_set_target_node>`\ (\ index\: :ref:`int<class_int>`, target_node\: :ref:`NodePath<class_NodePath>`\ )                                                                                                    |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_angular_delta_limit**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_angular_delta_limit**\ (\ )

The maximum amount each bone can rotate in a single iteration.

**Note:** This limitation is applied during each iteration. For example, if `max_iterations` is `4` and `angular_delta_limit` is `5` degrees, the maximum rotation possible in a single frame is `20` degrees.


----





- |void| **set_deterministic**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_deterministic**\ (\ )

If `false`, the result is calculated from the previous frame's **IterateIK3D** result as the initial state.

If `true`, the previous frame's **IterateIK3D** result is discarded. At this point, the new result is calculated from the bone pose excluding the **IterateIK3D** as the initial state. This means the result will be always equal as long as the target position and the previous bone pose are the same. However, if `angular_delta_limit` and `max_iterations` are set too small, the end bone of the chain will never reach the target.


----





- |void| **set_max_iterations**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_max_iterations**\ (\ )

The number of iteration loops used by the IK solver to produce more accurate results.


----





- |void| **set_min_distance**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_min_distance**\ (\ )

The minimum distance between the end bone and the target. If the distance is below this value, the IK solver stops any further iterations.


----





- |void| **set_setting_count**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_setting_count**\ (\ )

The number of settings.


----



## Method Descriptions





Returns the joint limitation at `joint` in the bone chain's joint list.


----




Returns the joint limitation right axis at `joint` in the bone chain's joint list.


----




Returns the joint limitation right axis vector at `joint` in the bone chain's joint list.

If `get_joint_limitation_right_axis()` is [SkeletonModifier3D.SECONDARY_DIRECTION_NONE](class_skeletonmodifier3d.md), this method returns `Vector3(0, 0, 0)`.


----




Returns the joint limitation rotation offset at `joint` in the bone chain's joint list.

Rotation is done in the local space which is constructed by the bone direction (in general parent to child) as the +Y axis and `get_joint_limitation_right_axis_vector()` as the +X axis.

If the +X and +Y axes are not orthogonal, the +X axis is implicitly modified to make it orthogonal.

Also, if the length of `get_joint_limitation_right_axis_vector()` is zero, the space is created by rotating the reference pose using the shortest arc that rotates the +Y axis of the reference pose to match the bone direction.

In here, the reference pose is the bone pose immediately before processing IK.


----




Returns the rotation axis at `joint` in the bone chain's joint list.


----




Returns the rotation axis vector for the specified joint in the bone chain. This vector represents the axis around which the joint can rotate. It is determined based on the rotation axis set for the joint.

If `get_joint_rotation_axis()` is [SkeletonModifier3D.ROTATION_AXIS_ALL](class_skeletonmodifier3d.md), this method returns `Vector3(0, 0, 0)`.


----




Returns the target node that the end bone is trying to reach.


----



|void| **set_joint_limitation**\ (\ index\: [int](class_int.md), joint\: [int](class_int.md), limitation\: [JointLimitation3D](https://docs.godotengine.org/en/4.7/classes/class_jointlimitation3d.html)\ ) `🔗`

Sets the joint limitation at `joint` in the bone chain's joint list.


----



|void| **set_joint_limitation_right_axis**\ (\ index\: [int](class_int.md), joint\: [int](class_int.md), direction\: [SecondaryDirection](class_skeletonmodifier3d.md)\ ) `🔗`

Sets the joint limitation right axis at `joint` in the bone chain's joint list.


----



|void| **set_joint_limitation_right_axis_vector**\ (\ index\: [int](class_int.md), joint\: [int](class_int.md), vector\: [Vector3](class_vector3.md)\ ) `🔗`

Sets the optional joint limitation right axis vector at `joint` in the bone chain's joint list.


----



|void| **set_joint_limitation_rotation_offset**\ (\ index\: [int](class_int.md), joint\: [int](class_int.md), offset\: [Quaternion](class_quaternion.md)\ ) `🔗`

Sets the joint limitation rotation offset at `joint` in the bone chain's joint list.

Rotation is done in the local space which is constructed by the bone direction (in general parent to child) as the +Y axis and `get_joint_limitation_right_axis_vector()` as the +X axis.

If the +X and +Y axes are not orthogonal, the +X axis is implicitly modified to make it orthogonal.

Also, if the length of `get_joint_limitation_right_axis_vector()` is zero, the space is created by rotating the reference pose using the shortest arc that rotates the +Y axis of the reference pose to match the bone direction.

In here, the reference pose is the bone pose immediately before processing IK.


----



|void| **set_joint_rotation_axis**\ (\ index\: [int](class_int.md), joint\: [int](class_int.md), axis\: [RotationAxis](class_skeletonmodifier3d.md)\ ) `🔗`

Sets the rotation axis at `joint` in the bone chain's joint list.

The axes are based on the reference pose's space, if `axis` is [SkeletonModifier3D.ROTATION_AXIS_CUSTOM](class_skeletonmodifier3d.md), you can specify any axis.

In here, the reference pose is the bone pose immediately before processing IK.

**Note:** The rotation axis and the forward vector shouldn't be colinear to avoid unintended rotation since [ChainIK3D](class_chainik3d.md) does not factor in twisting forces.


----



|void| **set_joint_rotation_axis_vector**\ (\ index\: [int](class_int.md), joint\: [int](class_int.md), axis_vector\: [Vector3](class_vector3.md)\ ) `🔗`

Sets the rotation axis vector for the specified joint in the bone chain.

This vector is normalized by an internal process and represents the axis around which the bone chain can rotate.

If the vector length is `0`, it is considered synonymous with [SkeletonModifier3D.ROTATION_AXIS_ALL](class_skeletonmodifier3d.md).


----



|void| **set_target_node**\ (\ index\: [int](class_int.md), target_node\: [NodePath](class_nodepath.md)\ ) `🔗`

Sets the target node that the end bone is trying to reach.

Related: [Animation hub](../../Topic%20Hubs/Animation.md) · [Library index](../../INDEX.md) · [ChainIK3D](class_chainik3d.md) · [SkeletonModifier3D](class_skeletonmodifier3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [float](class_float.md) · [bool](class_bool.md) · [int](class_int.md) · [Vector3](class_vector3.md) · [Quaternion](class_quaternion.md) · [NodePath](class_nodepath.md)
