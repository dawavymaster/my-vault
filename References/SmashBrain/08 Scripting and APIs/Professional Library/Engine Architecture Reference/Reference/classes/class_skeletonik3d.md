---
title: "Godot 4.7 - SkeletonIK3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "animation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_skeletonik3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_skeletonik3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_skeletonik3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# SkeletonIK3D


**Deprecated:** This class may be changed or removed in future versions.

**Inherits:** [SkeletonModifier3D](class_skeletonmodifier3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A node used to rotate all bones of a [Skeleton3D](class_skeleton3d.md) bone chain a way that places the end bone at a desired 3D position.



## Description


SkeletonIK3D is used to rotate all bones of a [Skeleton3D](class_skeleton3d.md) bone chain a way that places the end bone at a desired 3D position. A typical scenario for IK in games is to place a character's feet on the ground or a character's hands on a currently held object. SkeletonIK uses FabrikInverseKinematic internally to solve the bone chain and applies the results to the [Skeleton3D](class_skeleton3d.md) `bones_global_pose_override` property for all affected bones in the chain. If fully applied, this overwrites any bone transform from [Animation](class_animation.md)\ s or bone custom poses set by users. The applied amount can be controlled with the [SkeletonModifier3D.influence](class_skeletonmodifier3d.md) property.


```text
# Apply IK effect automatically on every new frame (not the current)
skeleton_ik_node.start()

# Apply IK effect only on the current frame
skeleton_ik_node.start(true)

# Stop IK effect and reset bones_global_pose_override on Skeleton
skeleton_ik_node.stop()

# Apply full IK effect
skeleton_ik_node.set_influence(1.0)

# Apply half IK effect
skeleton_ik_node.set_influence(0.5)

# Apply zero IK effect (a value at or below 0.01 also removes bones_global_pose_override on Skeleton)
skeleton_ik_node.set_influence(0.0)
```



## Properties




```text
+---------------------------------------+---------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`float<class_float>`             | :ref:`interpolation<class_SkeletonIK3D_property_interpolation>`           |                                                     |
+---------------------------------------+---------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`Vector3<class_Vector3>`         | :ref:`magnet<class_SkeletonIK3D_property_magnet>`                         | ``Vector3(0, 0, 0)``                                |
+---------------------------------------+---------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`int<class_int>`                 | :ref:`max_iterations<class_SkeletonIK3D_property_max_iterations>`         | ``10``                                              |
+---------------------------------------+---------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`float<class_float>`             | :ref:`min_distance<class_SkeletonIK3D_property_min_distance>`             | ``0.01``                                            |
+---------------------------------------+---------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`bool<class_bool>`               | :ref:`override_tip_basis<class_SkeletonIK3D_property_override_tip_basis>` | ``true``                                            |
+---------------------------------------+---------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`StringName<class_StringName>`   | :ref:`root_bone<class_SkeletonIK3D_property_root_bone>`                   | ``&""``                                             |
+---------------------------------------+---------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>` | :ref:`target<class_SkeletonIK3D_property_target>`                         | ``Transform3D(1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0)`` |
+---------------------------------------+---------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`NodePath<class_NodePath>`       | :ref:`target_node<class_SkeletonIK3D_property_target_node>`               | ``NodePath("")``                                    |
+---------------------------------------+---------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`StringName<class_StringName>`   | :ref:`tip_bone<class_SkeletonIK3D_property_tip_bone>`                     | ``&""``                                             |
+---------------------------------------+---------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`bool<class_bool>`               | :ref:`use_magnet<class_SkeletonIK3D_property_use_magnet>`                 | ``false``                                           |
+---------------------------------------+---------------------------------------------------------------------------+-----------------------------------------------------+
```




## Methods




```text
+-------------------------------------+-------------------------------------------------------------------------------------------------+
| :ref:`Skeleton3D<class_Skeleton3D>` | :ref:`get_parent_skeleton<class_SkeletonIK3D_method_get_parent_skeleton>`\ (\ ) |const|         |
+-------------------------------------+-------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`is_running<class_SkeletonIK3D_method_is_running>`\ (\ )                                   |
+-------------------------------------+-------------------------------------------------------------------------------------------------+
| |void|                              | :ref:`start<class_SkeletonIK3D_method_start>`\ (\ one_time\: :ref:`bool<class_bool>` = false\ ) |
+-------------------------------------+-------------------------------------------------------------------------------------------------+
| |void|                              | :ref:`stop<class_SkeletonIK3D_method_stop>`\ (\ )                                               |
+-------------------------------------+-------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_interpolation**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_interpolation**\ (\ )

**Deprecated:** Use [SkeletonModifier3D.influence](class_skeletonmodifier3d.md) instead.

Interpolation value for how much the IK results are applied to the current skeleton bone chain. A value of `1.0` will overwrite all skeleton bone transforms completely while a value of `0.0` will visually disable the SkeletonIK.


----





- |void| **set_magnet_position**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_magnet_position**\ (\ )

Secondary target position (first is `target` property or `target_node`) for the IK chain. Use magnet position (pole target) to control the bending of the IK chain. Only works if the bone chain has more than 2 bones. The middle chain bone position will be linearly interpolated with the magnet position.


----





- |void| **set_max_iterations**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_max_iterations**\ (\ )

Number of iteration loops used by the IK solver to produce more accurate (and elegant) bone chain results.


----





- |void| **set_min_distance**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_min_distance**\ (\ )

The minimum distance between bone and goal target. If the distance is below this value, the IK solver stops further iterations.


----





- |void| **set_override_tip_basis**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_override_tip_basis**\ (\ )

If `true` overwrites the rotation of the tip bone with the rotation of the `target` (or `target_node` if defined).


----





- |void| **set_root_bone**\ (\ value\: [StringName](class_stringname.md)\ )
- [StringName](class_stringname.md) **get_root_bone**\ (\ )

The name of the current root bone, the first bone in the IK chain.


----





- |void| **set_target_transform**\ (\ value\: [Transform3D](class_transform3d.md)\ )
- [Transform3D](class_transform3d.md) **get_target_transform**\ (\ )

First target of the IK chain where the tip bone is placed and, if `override_tip_basis` is `true`, how the tip bone is rotated. If a `target_node` path is available the nodes transform is used instead and this property is ignored.


----





- |void| **set_target_node**\ (\ value\: [NodePath](class_nodepath.md)\ )
- [NodePath](class_nodepath.md) **get_target_node**\ (\ )

Target node [NodePath](class_nodepath.md) for the IK chain. If available, the node's current [Transform3D](class_transform3d.md) is used instead of the `target` property.


----





- |void| **set_tip_bone**\ (\ value\: [StringName](class_stringname.md)\ )
- [StringName](class_stringname.md) **get_tip_bone**\ (\ )

The name of the current tip bone, the last bone in the IK chain placed at the `target` transform (or `target_node` if defined).


----





- |void| **set_use_magnet**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_using_magnet**\ (\ )

If `true`, instructs the IK solver to consider the secondary magnet target (pole target) when calculating the bone chain. Use the magnet position (pole target) to control the bending of the IK chain.


----



## Method Descriptions





Returns the parent [Skeleton3D](class_skeleton3d.md) node that was present when SkeletonIK entered the scene tree. Returns `null` if the parent node was not a [Skeleton3D](class_skeleton3d.md) node when SkeletonIK3D entered the scene tree.


----




Returns `true` if SkeletonIK is applying IK effects on continues frames to the [Skeleton3D](class_skeleton3d.md) bones. Returns `false` if SkeletonIK is stopped or `start()` was used with the `one_time` parameter set to `true`.


----



|void| **start**\ (\ one_time\: [bool](class_bool.md) = false\ ) `🔗`

Starts applying IK effects on each frame to the [Skeleton3D](class_skeleton3d.md) bones but will only take effect starting on the next frame. If `one_time` is `true`, this will take effect immediately but also reset on the next frame.


----



|void| **stop**\ (\ ) `🔗`

Stops applying IK effects on each frame to the [Skeleton3D](class_skeleton3d.md) bones and also calls [Skeleton3D.clear_bones_global_pose_override()](class_skeleton3d.md) to remove existing overrides on all bones.

Related: [Animation hub](../../Topic%20Hubs/Animation.md) · [Library index](../../INDEX.md) · [SkeletonModifier3D](class_skeletonmodifier3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [Skeleton3D](class_skeleton3d.md) · [Animation](class_animation.md) · [float](class_float.md) · [Vector3](class_vector3.md) · [int](class_int.md) · [bool](class_bool.md) · [StringName](class_stringname.md) · [Transform3D](class_transform3d.md) · [NodePath](class_nodepath.md)
