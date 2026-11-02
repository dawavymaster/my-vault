---
title: "Godot 4.7 - BoneTwistDisperser3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "animation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_bonetwistdisperser3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_bonetwistdisperser3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_bonetwistdisperser3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# BoneTwistDisperser3D


**Inherits:** [SkeletonModifier3D](class_skeletonmodifier3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A node that propagates and disperses the child bone's twist to the parent bones.



## Description


This **BoneTwistDisperser3D** allows for smooth twist interpolation between multiple bones by dispersing the end bone's twist to the parents. This only changes the twist without changing the global position of each joint.

This is useful for smoothly twisting bones in combination with [CopyTransformModifier3D](class_copytransformmodifier3d.md) and IK.

**Note:** If an extracted twist is greater than 180 degrees, flipping occurs. This is similar to [ConvertTransformModifier3D](class_converttransformmodifier3d.md).

**Note:** Most methods in this class take an `index` parameter. This parameter specifies which setting list entry to return if the IK has multiple entries (e.g. `settings/<index>/root_bone_name`).



## Properties




```text
+-------------------------+---------------------------------------------------------------------------------+----------+
| :ref:`bool<class_bool>` | :ref:`mutable_bone_axes<class_BoneTwistDisperser3D_property_mutable_bone_axes>` | ``true`` |
+-------------------------+---------------------------------------------------------------------------------+----------+
| :ref:`int<class_int>`   | :ref:`setting_count<class_BoneTwistDisperser3D_property_setting_count>`         | ``0``    |
+-------------------------+---------------------------------------------------------------------------------+----------+
```




## Methods




```text
+-------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`clear_settings<class_BoneTwistDisperser3D_method_clear_settings>`\ (\ )                                                                                                                              |
+-------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Curve<class_Curve>`                                   | :ref:`get_damping_curve<class_BoneTwistDisperser3D_method_get_damping_curve>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                 |
+-------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`DisperseMode<enum_BoneTwistDisperser3D_DisperseMode>` | :ref:`get_disperse_mode<class_BoneTwistDisperser3D_method_get_disperse_mode>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                 |
+-------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                       | :ref:`get_end_bone<class_BoneTwistDisperser3D_method_get_end_bone>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                           |
+-------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`BoneDirection<enum_SkeletonModifier3D_BoneDirection>` | :ref:`get_end_bone_direction<class_BoneTwistDisperser3D_method_get_end_bone_direction>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                       |
+-------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                 | :ref:`get_end_bone_name<class_BoneTwistDisperser3D_method_get_end_bone_name>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                 |
+-------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                       | :ref:`get_joint_bone<class_BoneTwistDisperser3D_method_get_joint_bone>`\ (\ index\: :ref:`int<class_int>`, joint\: :ref:`int<class_int>`\ ) |const|                                                        |
+-------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                 | :ref:`get_joint_bone_name<class_BoneTwistDisperser3D_method_get_joint_bone_name>`\ (\ index\: :ref:`int<class_int>`, joint\: :ref:`int<class_int>`\ ) |const|                                              |
+-------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                       | :ref:`get_joint_count<class_BoneTwistDisperser3D_method_get_joint_count>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                     |
+-------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                   | :ref:`get_joint_twist_amount<class_BoneTwistDisperser3D_method_get_joint_twist_amount>`\ (\ index\: :ref:`int<class_int>`, joint\: :ref:`int<class_int>`\ ) |const|                                        |
+-------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                       | :ref:`get_reference_bone<class_BoneTwistDisperser3D_method_get_reference_bone>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                               |
+-------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                 | :ref:`get_reference_bone_name<class_BoneTwistDisperser3D_method_get_reference_bone_name>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                     |
+-------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                       | :ref:`get_root_bone<class_BoneTwistDisperser3D_method_get_root_bone>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                         |
+-------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                 | :ref:`get_root_bone_name<class_BoneTwistDisperser3D_method_get_root_bone_name>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                               |
+-------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Quaternion<class_Quaternion>`                         | :ref:`get_twist_from<class_BoneTwistDisperser3D_method_get_twist_from>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                       |
+-------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                   | :ref:`get_weight_position<class_BoneTwistDisperser3D_method_get_weight_position>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                             |
+-------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                     | :ref:`is_end_bone_extended<class_BoneTwistDisperser3D_method_is_end_bone_extended>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                           |
+-------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                     | :ref:`is_twist_from_rest<class_BoneTwistDisperser3D_method_is_twist_from_rest>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                               |
+-------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_damping_curve<class_BoneTwistDisperser3D_method_set_damping_curve>`\ (\ index\: :ref:`int<class_int>`, curve\: :ref:`Curve<class_Curve>`\ )                                                      |
+-------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_disperse_mode<class_BoneTwistDisperser3D_method_set_disperse_mode>`\ (\ index\: :ref:`int<class_int>`, disperse_mode\: :ref:`DisperseMode<enum_BoneTwistDisperser3D_DisperseMode>`\ )            |
+-------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_end_bone<class_BoneTwistDisperser3D_method_set_end_bone>`\ (\ index\: :ref:`int<class_int>`, bone\: :ref:`int<class_int>`\ )                                                                     |
+-------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_end_bone_direction<class_BoneTwistDisperser3D_method_set_end_bone_direction>`\ (\ index\: :ref:`int<class_int>`, bone_direction\: :ref:`BoneDirection<enum_SkeletonModifier3D_BoneDirection>`\ ) |
+-------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_end_bone_name<class_BoneTwistDisperser3D_method_set_end_bone_name>`\ (\ index\: :ref:`int<class_int>`, bone_name\: :ref:`String<class_String>`\ )                                                |
+-------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_extend_end_bone<class_BoneTwistDisperser3D_method_set_extend_end_bone>`\ (\ index\: :ref:`int<class_int>`, enabled\: :ref:`bool<class_bool>`\ )                                                  |
+-------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_joint_twist_amount<class_BoneTwistDisperser3D_method_set_joint_twist_amount>`\ (\ index\: :ref:`int<class_int>`, joint\: :ref:`int<class_int>`, twist_amount\: :ref:`float<class_float>`\ )      |
+-------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_root_bone<class_BoneTwistDisperser3D_method_set_root_bone>`\ (\ index\: :ref:`int<class_int>`, bone\: :ref:`int<class_int>`\ )                                                                   |
+-------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_root_bone_name<class_BoneTwistDisperser3D_method_set_root_bone_name>`\ (\ index\: :ref:`int<class_int>`, bone_name\: :ref:`String<class_String>`\ )                                              |
+-------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_twist_from<class_BoneTwistDisperser3D_method_set_twist_from>`\ (\ index\: :ref:`int<class_int>`, from\: :ref:`Quaternion<class_Quaternion>`\ )                                                   |
+-------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_twist_from_rest<class_BoneTwistDisperser3D_method_set_twist_from_rest>`\ (\ index\: :ref:`int<class_int>`, enabled\: :ref:`bool<class_bool>`\ )                                                  |
+-------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_weight_position<class_BoneTwistDisperser3D_method_set_weight_position>`\ (\ index\: :ref:`int<class_int>`, weight_position\: :ref:`float<class_float>`\ )                                        |
+-------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **DisperseMode**: `🔗`




Assign amounts so that they monotonically increase from `0.0` to `1.0`, ensuring all weights are equal. For example, with five joints, the amounts would be `0.2`, `0.4`, `0.6`, `0.8`, and `1.0` starting from the root bone.




Assign amounts so that they monotonically increase from `0.0` to `1.0`, based on the length of the bones between joint segments. See also `set_weight_position()`.




You can assign arbitrary amounts to the joint list. See also `set_joint_twist_amount()`.

When `is_end_bone_extended()` is `false`, a child of the reference bone exists solely to determine the twist axis, so its custom amount has absolutely no effect at all.


----



## Property Descriptions






- |void| **set_mutable_bone_axes**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **are_bone_axes_mutable**\ (\ )

If `true`, the solver retrieves the bone axis from the bone pose every frame.

If `false`, the solver retrieves the bone axis from the bone rest and caches it.


----





- |void| **set_setting_count**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_setting_count**\ (\ )

The number of settings.


----



## Method Descriptions




|void| **clear_settings**\ (\ ) `🔗`

Clears all settings.


----




Returns the damping curve when `get_disperse_mode()` is `DISPERSE_MODE_CUSTOM`.


----




Returns whether to use automatic amount assignment or to allow manual assignment.


----




Returns the end bone index of the bone chain.


----




Returns the tail direction of the end bone of the bone chain when `is_end_bone_extended()` is `true`.


----




Returns the end bone name of the bone chain.


----




Returns the bone index at `joint` in the bone chain's joint list.


----




Returns the bone name at `joint` in the bone chain's joint list.


----




Returns the joint count of the bone chain's joint list.


----




Returns the twist amount at `joint` in the bone chain's joint list when `get_disperse_mode()` is `DISPERSE_MODE_CUSTOM`.


----




Returns the reference bone to extract twist of the setting at `index`.

This bone is either the end of the chain or its parent, depending on `is_end_bone_extended()`.


----




Returns the reference bone name to extract twist of the setting at `index`.

This bone is either the end of the chain or its parent, depending on `is_end_bone_extended()`.


----




Returns the root bone index of the bone chain.


----




Returns the root bone name of the bone chain.


----




Returns the rotation to an arbitrary state before twisting for the current bone pose to extract the twist when `is_twist_from_rest()` is `false`.


----




Returns the position at which to divide the segment between joints for weight assignment when `get_disperse_mode()` is `DISPERSE_MODE_WEIGHTED`.


----




Returns `true` if the end bone is extended to have a tail.


----




Returns `true` if extracting the twist amount from the difference between the bone rest and the current bone pose.


----



|void| **set_damping_curve**\ (\ index\: [int](class_int.md), curve\: [Curve](class_curve.md)\ ) `🔗`

Sets the damping curve when `get_disperse_mode()` is `DISPERSE_MODE_CUSTOM`.


----



|void| **set_disperse_mode**\ (\ index\: [int](class_int.md), disperse_mode\: `DisperseMode`\ ) `🔗`

Sets whether to use automatic amount assignment or to allow manual assignment.


----



|void| **set_end_bone**\ (\ index\: [int](class_int.md), bone\: [int](class_int.md)\ ) `🔗`

Sets the end bone index of the bone chain.


----



|void| **set_end_bone_direction**\ (\ index\: [int](class_int.md), bone_direction\: [BoneDirection](class_skeletonmodifier3d.md)\ ) `🔗`

Sets the end bone tail direction of the bone chain when `is_end_bone_extended()` is `true`.


----



|void| **set_end_bone_name**\ (\ index\: [int](class_int.md), bone_name\: [String](class_string.md)\ ) `🔗`

Sets the end bone name of the bone chain.

**Note:** The end bone must be a child of the root bone.


----



|void| **set_extend_end_bone**\ (\ index\: [int](class_int.md), enabled\: [bool](class_bool.md)\ ) `🔗`

If `enabled` is `true`, the end bone is extended to have a tail.

If `enabled` is `false`, `get_reference_bone()` becomes a parent of the end bone and it uses the vector to the end bone as a twist axis.


----



|void| **set_joint_twist_amount**\ (\ index\: [int](class_int.md), joint\: [int](class_int.md), twist_amount\: [float](class_float.md)\ ) `🔗`

Sets the twist amount at `joint` in the bone chain's joint list when `get_disperse_mode()` is `DISPERSE_MODE_CUSTOM`.


----



|void| **set_root_bone**\ (\ index\: [int](class_int.md), bone\: [int](class_int.md)\ ) `🔗`

Sets the root bone index of the bone chain.


----



|void| **set_root_bone_name**\ (\ index\: [int](class_int.md), bone_name\: [String](class_string.md)\ ) `🔗`

Sets the root bone name of the bone chain.


----



|void| **set_twist_from**\ (\ index\: [int](class_int.md), from\: [Quaternion](class_quaternion.md)\ ) `🔗`

Sets the rotation to an arbitrary state before twisting for the current bone pose to extract the twist when `is_twist_from_rest()` is `false`.

In other words, by calling `set_twist_from()` by [SkeletonModifier3D.modification_processed](class_skeletonmodifier3d.md) of a specific [SkeletonModifier3D](class_skeletonmodifier3d.md), you can extract only the twists generated by modifiers processed after that but before this **BoneTwistDisperser3D**.


----



|void| **set_twist_from_rest**\ (\ index\: [int](class_int.md), enabled\: [bool](class_bool.md)\ ) `🔗`

If `enabled` is `true`, it extracts the twist amount from the difference between the bone rest and the current bone pose.

If `enabled` is `false`, it extracts the twist amount from the difference between `get_twist_from()` and the current bone pose. See also `set_twist_from()`.


----



|void| **set_weight_position**\ (\ index\: [int](class_int.md), weight_position\: [float](class_float.md)\ ) `🔗`

Sets the position at which to divide the segment between joints for weight assignment when `get_disperse_mode()` is `DISPERSE_MODE_WEIGHTED`.

For example, when `weight_position` is `0.5`, if two bone segments with a length of `1.0` exist between three joints, weights are assigned to each joint from root to end at ratios of `0.5`, `1.0`, and `0.5`. Then amounts become `0.25`, `0.75`, and `1.0` respectively.

Related: [Animation hub](../../Topic%20Hubs/Animation.md) · [Library index](../../INDEX.md) · [SkeletonModifier3D](class_skeletonmodifier3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [CopyTransformModifier3D](class_copytransformmodifier3d.md) · [ConvertTransformModifier3D](class_converttransformmodifier3d.md) · [bool](class_bool.md) · [int](class_int.md) · [Curve](class_curve.md) · [String](class_string.md) · [float](class_float.md) · [Quaternion](class_quaternion.md)
