---
title: "Godot 4.7 - LookAtModifier3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_lookatmodifier3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_lookatmodifier3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_lookatmodifier3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# LookAtModifier3D


**Inherits:** [SkeletonModifier3D](class_skeletonmodifier3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

The **LookAtModifier3D** rotates a bone to look at a target.



## Description


This [SkeletonModifier3D](class_skeletonmodifier3d.md) rotates a bone to look at a target. This is helpful for moving a character's head to look at the player, rotating a turret to look at a target, or any other case where you want to make a bone rotate towards something quickly and easily.

When applying multiple **LookAtModifier3D**\ s, the **LookAtModifier3D** assigned to the parent bone must be put above the **LookAtModifier3D** assigned to the child bone in the list in order for the child bone results to be correct.



## Properties




```text
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`int<class_int>`                               | :ref:`bone<class_LookAtModifier3D_property_bone>`                                                           | ``-1``               |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`String<class_String>`                         | :ref:`bone_name<class_LookAtModifier3D_property_bone_name>`                                                 | ``""``               |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                           | :ref:`duration<class_LookAtModifier3D_property_duration>`                                                   | ``0.0``              |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`EaseType<enum_Tween_EaseType>`                | :ref:`ease_type<class_LookAtModifier3D_property_ease_type>`                                                 | ``0``                |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`BoneAxis<enum_SkeletonModifier3D_BoneAxis>`   | :ref:`forward_axis<class_LookAtModifier3D_property_forward_axis>`                                           | ``4``                |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`int<class_int>`                               | :ref:`origin_bone<class_LookAtModifier3D_property_origin_bone>`                                             |                      |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`String<class_String>`                         | :ref:`origin_bone_name<class_LookAtModifier3D_property_origin_bone_name>`                                   |                      |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`NodePath<class_NodePath>`                     | :ref:`origin_external_node<class_LookAtModifier3D_property_origin_external_node>`                           |                      |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`OriginFrom<enum_LookAtModifier3D_OriginFrom>` | :ref:`origin_from<class_LookAtModifier3D_property_origin_from>`                                             | ``0``                |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`Vector3<class_Vector3>`                       | :ref:`origin_offset<class_LookAtModifier3D_property_origin_offset>`                                         | ``Vector3(0, 0, 0)`` |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                           | :ref:`origin_safe_margin<class_LookAtModifier3D_property_origin_safe_margin>`                               | ``0.1``              |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                           | :ref:`primary_damp_threshold<class_LookAtModifier3D_property_primary_damp_threshold>`                       |                      |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                           | :ref:`primary_limit_angle<class_LookAtModifier3D_property_primary_limit_angle>`                             |                      |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                           | :ref:`primary_negative_damp_threshold<class_LookAtModifier3D_property_primary_negative_damp_threshold>`     |                      |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                           | :ref:`primary_negative_limit_angle<class_LookAtModifier3D_property_primary_negative_limit_angle>`           |                      |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                           | :ref:`primary_positive_damp_threshold<class_LookAtModifier3D_property_primary_positive_damp_threshold>`     |                      |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                           | :ref:`primary_positive_limit_angle<class_LookAtModifier3D_property_primary_positive_limit_angle>`           |                      |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`Axis<enum_Vector3_Axis>`                      | :ref:`primary_rotation_axis<class_LookAtModifier3D_property_primary_rotation_axis>`                         | ``1``                |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`bool<class_bool>`                             | :ref:`relative<class_LookAtModifier3D_property_relative>`                                                   | ``false``            |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                           | :ref:`secondary_damp_threshold<class_LookAtModifier3D_property_secondary_damp_threshold>`                   |                      |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                           | :ref:`secondary_limit_angle<class_LookAtModifier3D_property_secondary_limit_angle>`                         |                      |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                           | :ref:`secondary_negative_damp_threshold<class_LookAtModifier3D_property_secondary_negative_damp_threshold>` |                      |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                           | :ref:`secondary_negative_limit_angle<class_LookAtModifier3D_property_secondary_negative_limit_angle>`       |                      |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                           | :ref:`secondary_positive_damp_threshold<class_LookAtModifier3D_property_secondary_positive_damp_threshold>` |                      |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                           | :ref:`secondary_positive_limit_angle<class_LookAtModifier3D_property_secondary_positive_limit_angle>`       |                      |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`bool<class_bool>`                             | :ref:`symmetry_limitation<class_LookAtModifier3D_property_symmetry_limitation>`                             |                      |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`NodePath<class_NodePath>`                     | :ref:`target_node<class_LookAtModifier3D_property_target_node>`                                             | ``NodePath("")``     |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`TransitionType<enum_Tween_TransitionType>`    | :ref:`transition_type<class_LookAtModifier3D_property_transition_type>`                                     | ``0``                |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`bool<class_bool>`                             | :ref:`use_angle_limitation<class_LookAtModifier3D_property_use_angle_limitation>`                           | ``false``            |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`bool<class_bool>`                             | :ref:`use_secondary_rotation<class_LookAtModifier3D_property_use_secondary_rotation>`                       | ``true``             |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------+----------------------+
```




## Methods




```text
+---------------------------+-------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`get_interpolation_remaining<class_LookAtModifier3D_method_get_interpolation_remaining>`\ (\ ) |const| |
+---------------------------+-------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`   | :ref:`is_interpolating<class_LookAtModifier3D_method_is_interpolating>`\ (\ ) |const|                       |
+---------------------------+-------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`   | :ref:`is_target_within_limitation<class_LookAtModifier3D_method_is_target_within_limitation>`\ (\ ) |const| |
+---------------------------+-------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **OriginFrom**: `🔗`




The bone rest position of the bone specified in `bone` is used as origin.




The bone global pose position of the bone specified in `origin_bone` is used as origin.

**Note:** It is recommended that you select only the parent bone unless you are familiar with the bone processing process. The specified bone pose at the time the **LookAtModifier3D** is processed is used as a reference. In other words, if you specify a child bone and the **LookAtModifier3D** causes the child bone to move, the rendered result and direction will not match.




The global position of the [Node3D](class_node3d.md) specified in `origin_external_node` is used as origin.

**Note:** Same as `ORIGIN_FROM_SPECIFIC_BONE`, when specifying a [BoneAttachment3D](class_boneattachment3d.md) with a child bone assigned, the rendered result and direction will not match.


----



## Property Descriptions






- |void| **set_bone**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_bone**\ (\ )

Index of the `bone_name` in the parent [Skeleton3D](class_skeleton3d.md).


----





- |void| **set_bone_name**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_bone_name**\ (\ )

The bone name of the [Skeleton3D](class_skeleton3d.md) that the modification will operate on.


----





- |void| **set_duration**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_duration**\ (\ )

The duration of the time-based interpolation. Interpolation is triggered at the following cases:

- When the target node is changed

- When an axis is flipped due to angle limitation

**Note:** The flipping occurs when the target is outside the angle limitation and the internally computed secondary rotation axis of the forward vector is flipped. Visually, it occurs when the target is outside the angle limitation and crosses the plane of the `forward_axis` and `primary_rotation_axis`.


----





- |void| **set_ease_type**\ (\ value\: [EaseType](class_tween.md)\ )
- [EaseType](class_tween.md) **get_ease_type**\ (\ )

The ease type of the time-based interpolation. See also [EaseType](class_tween.md).


----





- |void| **set_forward_axis**\ (\ value\: [BoneAxis](class_skeletonmodifier3d.md)\ )
- [BoneAxis](class_skeletonmodifier3d.md) **get_forward_axis**\ (\ )

The forward axis of the bone. This [SkeletonModifier3D](class_skeletonmodifier3d.md) modifies the bone so that this axis points toward the `target_node`.


----





- |void| **set_origin_bone**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_origin_bone**\ (\ )

Index of the `origin_bone_name` in the parent [Skeleton3D](class_skeleton3d.md).


----





- |void| **set_origin_bone_name**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_origin_bone_name**\ (\ )

If `origin_from` is `ORIGIN_FROM_SPECIFIC_BONE`, the bone global pose position specified for this is used as origin.


----





- |void| **set_origin_external_node**\ (\ value\: [NodePath](class_nodepath.md)\ )
- [NodePath](class_nodepath.md) **get_origin_external_node**\ (\ )

If `origin_from` is `ORIGIN_FROM_EXTERNAL_NODE`, the global position of the [Node3D](class_node3d.md) specified for this is used as origin.


----





- |void| **set_origin_from**\ (\ value\: `OriginFrom`\ )
- `OriginFrom` **get_origin_from**\ (\ )

This value determines from what origin is retrieved for use in the calculation of the forward vector.


----





- |void| **set_origin_offset**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_origin_offset**\ (\ )

The offset of the bone pose origin. Matching the origins by offset is useful for cases where multiple bones must always face the same direction, such as the eyes.

**Note:** This value indicates the local position of the object set in `origin_from`.


----





- |void| **set_origin_safe_margin**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_origin_safe_margin**\ (\ )

If the target passes through too close to the origin than this value, time-based interpolation is used even if the target is within the angular limitations, to prevent the angular velocity from becoming too high.


----





- |void| **set_primary_damp_threshold**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_primary_damp_threshold**\ (\ )

The threshold to start damping for `primary_limit_angle`. It provides non-linear (b-spline) interpolation, let it feel more resistance the more it rotate to the edge limit. This is useful for simulating the limits of human motion.

If `1.0`, no damping is performed. If `0.0`, damping is always performed.


----





- |void| **set_primary_limit_angle**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_primary_limit_angle**\ (\ )

The limit angle of the primary rotation when `symmetry_limitation` is `true`, in radians.


----





- |void| **set_primary_negative_damp_threshold**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_primary_negative_damp_threshold**\ (\ )

The threshold to start damping for `primary_negative_limit_angle`.


----





- |void| **set_primary_negative_limit_angle**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_primary_negative_limit_angle**\ (\ )

The limit angle of negative side of the primary rotation when `symmetry_limitation` is `false`, in radians.


----





- |void| **set_primary_positive_damp_threshold**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_primary_positive_damp_threshold**\ (\ )

The threshold to start damping for `primary_positive_limit_angle`.


----





- |void| **set_primary_positive_limit_angle**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_primary_positive_limit_angle**\ (\ )

The limit angle of positive side of the primary rotation when `symmetry_limitation` is `false`, in radians.


----





- |void| **set_primary_rotation_axis**\ (\ value\: [Axis](class_vector3.md)\ )
- [Axis](class_vector3.md) **get_primary_rotation_axis**\ (\ )

The axis of the first rotation. This [SkeletonModifier3D](class_skeletonmodifier3d.md) works by compositing the rotation by Euler angles to prevent to rotate the `forward_axis`.


----





- |void| **set_relative**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_relative**\ (\ )

The relative option. If `true`, the rotation is applied relative to the pose. If `false`, the rotation is applied relative to the rest. It means to replace the current pose with the **LookAtModifier3D**'s result.

**Note:** This option affects the base angle for `use_angle_limitation`. Since the **LookAtModifier3D** relies strongly on Euler rotation, the axis that determines the limitation and the actual rotation are strongly tied together.


----





- |void| **set_secondary_damp_threshold**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_secondary_damp_threshold**\ (\ )

The threshold to start damping for `secondary_limit_angle`.


----





- |void| **set_secondary_limit_angle**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_secondary_limit_angle**\ (\ )

The limit angle of the secondary rotation when `symmetry_limitation` is `true`, in radians.


----





- |void| **set_secondary_negative_damp_threshold**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_secondary_negative_damp_threshold**\ (\ )

The threshold to start damping for `secondary_negative_limit_angle`.


----





- |void| **set_secondary_negative_limit_angle**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_secondary_negative_limit_angle**\ (\ )

The limit angle of negative side of the secondary rotation when `symmetry_limitation` is `false`, in radians.


----





- |void| **set_secondary_positive_damp_threshold**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_secondary_positive_damp_threshold**\ (\ )

The threshold to start damping for `secondary_positive_limit_angle`.


----





- |void| **set_secondary_positive_limit_angle**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_secondary_positive_limit_angle**\ (\ )

The limit angle of positive side of the secondary rotation when `symmetry_limitation` is `false`, in radians.


----





- |void| **set_symmetry_limitation**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_limitation_symmetry**\ (\ )

If `true`, the limitations are spread from the bone symmetrically.

If `false`, the limitation can be specified separately for each side of the bone rest.


----





- |void| **set_target_node**\ (\ value\: [NodePath](class_nodepath.md)\ )
- [NodePath](class_nodepath.md) **get_target_node**\ (\ )

The [NodePath](class_nodepath.md) to the node that is the target for the look at modification. This node is what the modification will rotate the bone to.


----





- |void| **set_transition_type**\ (\ value\: [TransitionType](class_tween.md)\ )
- [TransitionType](class_tween.md) **get_transition_type**\ (\ )

The transition type of the time-based interpolation. See also [TransitionType](class_tween.md).


----





- |void| **set_use_angle_limitation**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_using_angle_limitation**\ (\ )

If `true`, limits the amount of rotation. For example, this helps to prevent a character's neck from rotating 360 degrees.

**Note:** As with [AnimationTree](class_animationtree.md) blending, interpolation is provided that favors [Skeleton3D.get_bone_rest()](class_skeleton3d.md) or [Skeleton3D.get_bone_pose()](class_skeleton3d.md) depends on the `relative` option. This means that interpolation does not select the shortest path in some cases.

**Note:** Some values for `transition_type` (such as [Tween.TRANS_BACK](class_tween.md), [Tween.TRANS_ELASTIC](class_tween.md), and [Tween.TRANS_SPRING](class_tween.md)) may exceed the limitations. If interpolation occurs while overshooting the limitations, the result might not respect the bone rest.


----





- |void| **set_use_secondary_rotation**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_using_secondary_rotation**\ (\ )

If `true`, provides rotation by two axes.


----



## Method Descriptions





Returns the remaining seconds of the time-based interpolation.


----




Returns `true` if time-based interpolation is running. If `true`, it is equivalent to `get_interpolation_remaining()` returning `0.0`.

This is useful to determine whether a **LookAtModifier3D** can be removed safely.


----




Returns whether the target is within the angle limitations. It is useful for unsetting the `target_node` when the target is outside of the angle limitations.

**Note:** The value is updated after [SkeletonModifier3D._process_modification()](class_skeletonmodifier3d.md). To retrieve this value correctly, we recommend using the signal [SkeletonModifier3D.modification_processed](class_skeletonmodifier3d.md).

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [SkeletonModifier3D](class_skeletonmodifier3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [int](class_int.md) · [String](class_string.md) · [float](class_float.md) · [Tween](class_tween.md) · [NodePath](class_nodepath.md) · [Vector3](class_vector3.md) · [bool](class_bool.md) · [BoneAttachment3D](class_boneattachment3d.md) · [Skeleton3D](class_skeleton3d.md) · [AnimationTree](class_animationtree.md)
