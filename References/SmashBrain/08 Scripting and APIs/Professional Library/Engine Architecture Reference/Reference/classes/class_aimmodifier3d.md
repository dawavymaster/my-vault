---
title: "Godot 4.7 - AimModifier3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_aimmodifier3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_aimmodifier3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_aimmodifier3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AimModifier3D


**Inherits:** [BoneConstraint3D](class_boneconstraint3d.md) **<** [SkeletonModifier3D](class_skeletonmodifier3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

The **AimModifier3D** rotates a bone to look at a reference bone.



## Description


This is a simple version of [LookAtModifier3D](class_lookatmodifier3d.md) that only allows bone to the reference without advanced options such as angle limitation or time-based interpolation.

The feature is simplified, but instead it is implemented with smooth tracking without euler, see `set_use_euler()`.



## Properties




```text
+-----------------------+------------------------------------------------------------------+-------+
| :ref:`int<class_int>` | :ref:`setting_count<class_AimModifier3D_property_setting_count>` | ``0`` |
+-----------------------+------------------------------------------------------------------+-------+
```




## Methods




```text
+---------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`BoneAxis<enum_SkeletonModifier3D_BoneAxis>` | :ref:`get_forward_axis<class_AimModifier3D_method_get_forward_axis>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                   |
+---------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Axis<enum_Vector3_Axis>`                    | :ref:`get_primary_rotation_axis<class_AimModifier3D_method_get_primary_rotation_axis>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                 |
+---------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                           | :ref:`is_relative<class_AimModifier3D_method_is_relative>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                             |
+---------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                           | :ref:`is_using_euler<class_AimModifier3D_method_is_using_euler>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                       |
+---------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                           | :ref:`is_using_secondary_rotation<class_AimModifier3D_method_is_using_secondary_rotation>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                             |
+---------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`set_forward_axis<class_AimModifier3D_method_set_forward_axis>`\ (\ index\: :ref:`int<class_int>`, axis\: :ref:`BoneAxis<enum_SkeletonModifier3D_BoneAxis>`\ ) |
+---------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`set_primary_rotation_axis<class_AimModifier3D_method_set_primary_rotation_axis>`\ (\ index\: :ref:`int<class_int>`, axis\: :ref:`Axis<enum_Vector3_Axis>`\ )  |
+---------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`set_relative<class_AimModifier3D_method_set_relative>`\ (\ index\: :ref:`int<class_int>`, enabled\: :ref:`bool<class_bool>`\ )                                |
+---------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`set_use_euler<class_AimModifier3D_method_set_use_euler>`\ (\ index\: :ref:`int<class_int>`, enabled\: :ref:`bool<class_bool>`\ )                              |
+---------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`set_use_secondary_rotation<class_AimModifier3D_method_set_use_secondary_rotation>`\ (\ index\: :ref:`int<class_int>`, enabled\: :ref:`bool<class_bool>`\ )    |
+---------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_setting_count**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_setting_count**\ (\ )

The number of settings in the modifier.


----



## Method Descriptions





Returns the forward axis of the bone.


----




Returns the axis of the first rotation. It is enabled only if `is_using_euler()` is `true`.


----




Returns `true` if the relative option is enabled in the setting at `index`.


----




Returns `true` if it provides rotation with using euler.


----




Returns `true` if it provides rotation by two axes. It is enabled only if `is_using_euler()` is `true`.


----



|void| **set_forward_axis**\ (\ index\: [int](class_int.md), axis\: [BoneAxis](class_skeletonmodifier3d.md)\ ) `🔗`

Sets the forward axis of the bone.


----



|void| **set_primary_rotation_axis**\ (\ index\: [int](class_int.md), axis\: [Axis](class_vector3.md)\ ) `🔗`

Sets the axis of the first rotation. It is enabled only if `is_using_euler()` is `true`.


----



|void| **set_relative**\ (\ index\: [int](class_int.md), enabled\: [bool](class_bool.md)\ ) `🔗`

Sets relative option in the setting at `index` to `enabled`.

If sets `enabled` to `true`, the rotation is applied relative to the pose.

If sets `enabled` to `false`, the rotation is applied relative to the rest. It means to replace the current pose with the **AimModifier3D**'s result.


----



|void| **set_use_euler**\ (\ index\: [int](class_int.md), enabled\: [bool](class_bool.md)\ ) `🔗`

If sets `enabled` to `true`, it provides rotation with using euler.

If sets `enabled` to `false`, it provides rotation with using rotation by arc generated from the forward axis vector and the vector toward the reference.


----



|void| **set_use_secondary_rotation**\ (\ index\: [int](class_int.md), enabled\: [bool](class_bool.md)\ ) `🔗`

If sets `enabled` to `true`, it provides rotation by two axes. It is enabled only if `is_using_euler()` is `true`.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [BoneConstraint3D](class_boneconstraint3d.md) · [SkeletonModifier3D](class_skeletonmodifier3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [LookAtModifier3D](class_lookatmodifier3d.md) · [int](class_int.md) · [Vector3](class_vector3.md) · [bool](class_bool.md)
