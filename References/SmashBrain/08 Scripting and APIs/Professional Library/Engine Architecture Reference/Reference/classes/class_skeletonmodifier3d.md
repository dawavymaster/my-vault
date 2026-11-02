---
title: "Godot 4.7 - SkeletonModifier3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "animation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_skeletonmodifier3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_skeletonmodifier3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_skeletonmodifier3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# SkeletonModifier3D


**Inherits:** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [BoneConstraint3D](class_boneconstraint3d.md), [BoneTwistDisperser3D](class_bonetwistdisperser3d.md), [IKModifier3D](https://docs.godotengine.org/en/4.7/classes/class_ikmodifier3d.html), [LimitAngularVelocityModifier3D](class_limitangularvelocitymodifier3d.md), [LookAtModifier3D](class_lookatmodifier3d.md), [ModifierBoneTarget3D](https://docs.godotengine.org/en/4.7/classes/class_modifierbonetarget3d.html), [PhysicalBoneSimulator3D](https://docs.godotengine.org/en/4.7/classes/class_physicalbonesimulator3d.html), [RetargetModifier3D](class_retargetmodifier3d.md), [SkeletonIK3D](class_skeletonik3d.md), [SpringBoneSimulator3D](class_springbonesimulator3d.md), [XRBodyModifier3D](class_xrbodymodifier3d.md), [XRHandModifier3D](class_xrhandmodifier3d.md)

A node that may modify a Skeleton3D's bones.



## Description


**SkeletonModifier3D** retrieves a target [Skeleton3D](class_skeleton3d.md) by having a [Skeleton3D](class_skeleton3d.md) parent.

If there is an [AnimationMixer](class_animationmixer.md), a modification always performs after playback process of the [AnimationMixer](class_animationmixer.md).

This node should be used to implement custom IK solvers, constraints, or skeleton physics.



## Tutorials


- [Design of the Skeleton Modifier 3D](https://godotengine.org/article/design-of-the-skeleton-modifier-3d/)



## Properties




```text
+---------------------------+---------------------------------------------------------------+----------+
| :ref:`bool<class_bool>`   | :ref:`active<class_SkeletonModifier3D_property_active>`       | ``true`` |
+---------------------------+---------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`influence<class_SkeletonModifier3D_property_influence>` | ``1.0``  |
+---------------------------+---------------------------------------------------------------+----------+
```




## Methods




```text
+-------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                              | :ref:`_process_modification<class_SkeletonModifier3D_private_method__process_modification>`\ (\ ) |virtual|                                                                                                 |
+-------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                              | :ref:`_process_modification_with_delta<class_SkeletonModifier3D_private_method__process_modification_with_delta>`\ (\ delta\: :ref:`float<class_float>`\ ) |virtual|                                        |
+-------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                              | :ref:`_skeleton_changed<class_SkeletonModifier3D_private_method__skeleton_changed>`\ (\ old_skeleton\: :ref:`Skeleton3D<class_Skeleton3D>`, new_skeleton\: :ref:`Skeleton3D<class_Skeleton3D>`\ ) |virtual| |
+-------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                              | :ref:`_validate_bone_names<class_SkeletonModifier3D_private_method__validate_bone_names>`\ (\ ) |virtual|                                                                                                   |
+-------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Skeleton3D<class_Skeleton3D>` | :ref:`get_skeleton<class_SkeletonModifier3D_method_get_skeleton>`\ (\ ) |const|                                                                                                                             |
+-------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**modification_processed**\ (\ ) `🔗`

Notifies when the modification have been finished.

**Note:** If you want to get the modified bone pose by the modifier, you must use [Skeleton3D.get_bone_pose()](class_skeleton3d.md) or [Skeleton3D.get_bone_global_pose()](class_skeleton3d.md) at the moment this signal is fired.


----



## Enumerations




enum **BoneAxis**: `🔗`




Enumerated value for the +X axis.




Enumerated value for the -X axis.




Enumerated value for the +Y axis.




Enumerated value for the -Y axis.




Enumerated value for the +Z axis.




Enumerated value for the -Z axis.


----



enum **BoneDirection**: `🔗`




Enumerated value for the +X axis.




Enumerated value for the -X axis.




Enumerated value for the +Y axis.




Enumerated value for the -Y axis.




Enumerated value for the +Z axis.




Enumerated value for the -Z axis.




Enumerated value for the axis from a parent bone to the child bone.


----



enum **SecondaryDirection**: `🔗`




Enumerated value for the case when the axis is undefined.




Enumerated value for the +X axis.




Enumerated value for the -X axis.




Enumerated value for the +Y axis.




Enumerated value for the -Y axis.




Enumerated value for the +Z axis.




Enumerated value for the -Z axis.




Enumerated value for an optional axis.


----



enum **RotationAxis**: `🔗`




Enumerated value for the rotation of the X axis.




Enumerated value for the rotation of the Y axis.




Enumerated value for the rotation of the Z axis.




Enumerated value for the unconstrained rotation.




Enumerated value for an optional rotation axis.


----



## Property Descriptions






- |void| **set_active**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_active**\ (\ )

If `true`, the **SkeletonModifier3D** will be processing.


----





- |void| **set_influence**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_influence**\ (\ )

Sets the influence of the modification.

**Note:** This value is used by [Skeleton3D](class_skeleton3d.md) to blend, so the **SkeletonModifier3D** should always apply only 100% of the result without interpolation.


----



## Method Descriptions




|void| **_process_modification**\ (\ ) |virtual| `🔗`

**Deprecated:** Use `_process_modification_with_delta()` instead.

Override this virtual method to implement a custom skeleton modifier. You should do things like get the [Skeleton3D](class_skeleton3d.md)'s current pose and apply the pose here.

\ `_process_modification()` must not apply `influence` to bone poses because the [Skeleton3D](class_skeleton3d.md) automatically applies influence to all bone poses set by the modifier.


----



|void| **_process_modification_with_delta**\ (\ delta\: [float](class_float.md)\ ) |virtual| `🔗`

Override this virtual method to implement a custom skeleton modifier. You should do things like get the [Skeleton3D](class_skeleton3d.md)'s current pose and apply the pose here.

\ `_process_modification_with_delta()` must not apply `influence` to bone poses because the [Skeleton3D](class_skeleton3d.md) automatically applies influence to all bone poses set by the modifier.

\ `delta` is passed from parent [Skeleton3D](class_skeleton3d.md). See also [Skeleton3D.advance()](class_skeleton3d.md).

**Note:** This method may be called outside [Node._process()](class_node.md) and [Node._physics_process()](class_node.md) with `delta` is `0.0`, since the modification should be processed immediately after initialization of the [Skeleton3D](class_skeleton3d.md).


----



|void| **_skeleton_changed**\ (\ old_skeleton\: [Skeleton3D](class_skeleton3d.md), new_skeleton\: [Skeleton3D](class_skeleton3d.md)\ ) |virtual| `🔗`

Called when the skeleton is changed.


----



|void| **_validate_bone_names**\ (\ ) |virtual| `🔗`

Called when bone names and indices need to be validated, such as when entering the scene tree or changing skeleton.


----




Returns the parent [Skeleton3D](class_skeleton3d.md) node if it exists. Otherwise, returns `null`.

Related: [Animation hub](../../Topic%20Hubs/Animation.md) · [Library index](../../INDEX.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [BoneConstraint3D](class_boneconstraint3d.md) · [BoneTwistDisperser3D](class_bonetwistdisperser3d.md) · [LimitAngularVelocityModifier3D](class_limitangularvelocitymodifier3d.md) · [LookAtModifier3D](class_lookatmodifier3d.md) · [RetargetModifier3D](class_retargetmodifier3d.md) · [SkeletonIK3D](class_skeletonik3d.md) · [SpringBoneSimulator3D](class_springbonesimulator3d.md) · [XRBodyModifier3D](class_xrbodymodifier3d.md) · [XRHandModifier3D](class_xrhandmodifier3d.md) · [Skeleton3D](class_skeleton3d.md) · [AnimationMixer](class_animationmixer.md) · [bool](class_bool.md) · [float](class_float.md)
