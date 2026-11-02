---
title: "Godot 4.7 - SpringBoneSimulator3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "animation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_springbonesimulator3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_springbonesimulator3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_springbonesimulator3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# SpringBoneSimulator3D


**Inherits:** [SkeletonModifier3D](class_skeletonmodifier3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A [SkeletonModifier3D](class_skeletonmodifier3d.md) to apply inertial wavering to bone chains.



## Description


This [SkeletonModifier3D](class_skeletonmodifier3d.md) can be used to wiggle hair, cloth, and tails. This modifier behaves differently from [PhysicalBoneSimulator3D](https://docs.godotengine.org/en/4.7/classes/class_physicalbonesimulator3d.html) as it attempts to return the original pose after modification.

If you setup `set_root_bone()` and `set_end_bone()`, it is treated as one bone chain. Note that it does not support a branched chain like Y-shaped chains.

When a bone chain is created, an array is generated from the bones that exist in between and listed in the joint list.

Several properties can be applied to each joint, such as `set_joint_stiffness()`, `set_joint_drag()`, and `set_joint_gravity()`.

For simplicity, you can set values to all joints at the same time by using a [Curve](class_curve.md). If you want to specify detailed values individually, set `set_individual_config()` to `true`.

For physical simulation, **SpringBoneSimulator3D** can have children as self-standing collisions that are not related to [PhysicsServer3D](class_physicsserver3d.md), see also [SpringBoneCollision3D](class_springbonecollision3d.md).

**Warning:** A scaled **SpringBoneSimulator3D** will likely not behave as expected. Make sure that the parent [Skeleton3D](class_skeleton3d.md) and its bones are not scaled.

**Note:** Most methods in this class take an `index` parameter. This parameter specifies which setting list entry to return if the IK has multiple entries (e.g. `settings/<index>/root_bone_name`).



## Properties




```text
+-------------------------------+----------------------------------------------------------------------------------+----------------------+
| :ref:`Vector3<class_Vector3>` | :ref:`external_force<class_SpringBoneSimulator3D_property_external_force>`       | ``Vector3(0, 0, 0)`` |
+-------------------------------+----------------------------------------------------------------------------------+----------------------+
| :ref:`bool<class_bool>`       | :ref:`mutable_bone_axes<class_SpringBoneSimulator3D_property_mutable_bone_axes>` | ``true``             |
+-------------------------------+----------------------------------------------------------------------------------+----------------------+
| :ref:`int<class_int>`         | :ref:`setting_count<class_SpringBoneSimulator3D_property_setting_count>`         | ``0``                |
+-------------------------------+----------------------------------------------------------------------------------+----------------------+
```




## Methods




```text
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                     | :ref:`are_all_child_collisions_enabled<class_SpringBoneSimulator3D_method_are_all_child_collisions_enabled>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                        |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`clear_collisions<class_SpringBoneSimulator3D_method_clear_collisions>`\ (\ index\: :ref:`int<class_int>`\ )                                                                                                                |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`clear_exclude_collisions<class_SpringBoneSimulator3D_method_clear_exclude_collisions>`\ (\ index\: :ref:`int<class_int>`\ )                                                                                                |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`clear_settings<class_SpringBoneSimulator3D_method_clear_settings>`\ (\ )                                                                                                                                                   |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                       | :ref:`get_center_bone<class_SpringBoneSimulator3D_method_get_center_bone>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                                          |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                 | :ref:`get_center_bone_name<class_SpringBoneSimulator3D_method_get_center_bone_name>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                                |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`CenterFrom<enum_SpringBoneSimulator3D_CenterFrom>`    | :ref:`get_center_from<class_SpringBoneSimulator3D_method_get_center_from>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                                          |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`NodePath<class_NodePath>`                             | :ref:`get_center_node<class_SpringBoneSimulator3D_method_get_center_node>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                                          |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                       | :ref:`get_collision_count<class_SpringBoneSimulator3D_method_get_collision_count>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                                  |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`NodePath<class_NodePath>`                             | :ref:`get_collision_path<class_SpringBoneSimulator3D_method_get_collision_path>`\ (\ index\: :ref:`int<class_int>`, collision\: :ref:`int<class_int>`\ ) |const|                                                                 |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                   | :ref:`get_drag<class_SpringBoneSimulator3D_method_get_drag>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                                                        |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Curve<class_Curve>`                                   | :ref:`get_drag_damping_curve<class_SpringBoneSimulator3D_method_get_drag_damping_curve>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                            |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                       | :ref:`get_end_bone<class_SpringBoneSimulator3D_method_get_end_bone>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                                                |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`BoneDirection<enum_SkeletonModifier3D_BoneDirection>` | :ref:`get_end_bone_direction<class_SpringBoneSimulator3D_method_get_end_bone_direction>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                            |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                   | :ref:`get_end_bone_length<class_SpringBoneSimulator3D_method_get_end_bone_length>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                                  |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                 | :ref:`get_end_bone_name<class_SpringBoneSimulator3D_method_get_end_bone_name>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                                      |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                       | :ref:`get_exclude_collision_count<class_SpringBoneSimulator3D_method_get_exclude_collision_count>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                  |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`NodePath<class_NodePath>`                             | :ref:`get_exclude_collision_path<class_SpringBoneSimulator3D_method_get_exclude_collision_path>`\ (\ index\: :ref:`int<class_int>`, collision\: :ref:`int<class_int>`\ ) |const|                                                 |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                   | :ref:`get_gravity<class_SpringBoneSimulator3D_method_get_gravity>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                                                  |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Curve<class_Curve>`                                   | :ref:`get_gravity_damping_curve<class_SpringBoneSimulator3D_method_get_gravity_damping_curve>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                      |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                               | :ref:`get_gravity_direction<class_SpringBoneSimulator3D_method_get_gravity_direction>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                              |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                       | :ref:`get_joint_bone<class_SpringBoneSimulator3D_method_get_joint_bone>`\ (\ index\: :ref:`int<class_int>`, joint\: :ref:`int<class_int>`\ ) |const|                                                                             |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                 | :ref:`get_joint_bone_name<class_SpringBoneSimulator3D_method_get_joint_bone_name>`\ (\ index\: :ref:`int<class_int>`, joint\: :ref:`int<class_int>`\ ) |const|                                                                   |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                       | :ref:`get_joint_count<class_SpringBoneSimulator3D_method_get_joint_count>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                                          |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                   | :ref:`get_joint_drag<class_SpringBoneSimulator3D_method_get_joint_drag>`\ (\ index\: :ref:`int<class_int>`, joint\: :ref:`int<class_int>`\ ) |const|                                                                             |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                   | :ref:`get_joint_gravity<class_SpringBoneSimulator3D_method_get_joint_gravity>`\ (\ index\: :ref:`int<class_int>`, joint\: :ref:`int<class_int>`\ ) |const|                                                                       |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                               | :ref:`get_joint_gravity_direction<class_SpringBoneSimulator3D_method_get_joint_gravity_direction>`\ (\ index\: :ref:`int<class_int>`, joint\: :ref:`int<class_int>`\ ) |const|                                                   |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                   | :ref:`get_joint_radius<class_SpringBoneSimulator3D_method_get_joint_radius>`\ (\ index\: :ref:`int<class_int>`, joint\: :ref:`int<class_int>`\ ) |const|                                                                         |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`RotationAxis<enum_SkeletonModifier3D_RotationAxis>`   | :ref:`get_joint_rotation_axis<class_SpringBoneSimulator3D_method_get_joint_rotation_axis>`\ (\ index\: :ref:`int<class_int>`, joint\: :ref:`int<class_int>`\ ) |const|                                                           |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                               | :ref:`get_joint_rotation_axis_vector<class_SpringBoneSimulator3D_method_get_joint_rotation_axis_vector>`\ (\ index\: :ref:`int<class_int>`, joint\: :ref:`int<class_int>`\ ) |const|                                             |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                   | :ref:`get_joint_stiffness<class_SpringBoneSimulator3D_method_get_joint_stiffness>`\ (\ index\: :ref:`int<class_int>`, joint\: :ref:`int<class_int>`\ ) |const|                                                                   |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                   | :ref:`get_radius<class_SpringBoneSimulator3D_method_get_radius>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                                                    |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Curve<class_Curve>`                                   | :ref:`get_radius_damping_curve<class_SpringBoneSimulator3D_method_get_radius_damping_curve>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                        |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                       | :ref:`get_root_bone<class_SpringBoneSimulator3D_method_get_root_bone>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                                              |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                 | :ref:`get_root_bone_name<class_SpringBoneSimulator3D_method_get_root_bone_name>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                                    |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`RotationAxis<enum_SkeletonModifier3D_RotationAxis>`   | :ref:`get_rotation_axis<class_SpringBoneSimulator3D_method_get_rotation_axis>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                                      |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                               | :ref:`get_rotation_axis_vector<class_SpringBoneSimulator3D_method_get_rotation_axis_vector>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                        |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                   | :ref:`get_stiffness<class_SpringBoneSimulator3D_method_get_stiffness>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                                              |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Curve<class_Curve>`                                   | :ref:`get_stiffness_damping_curve<class_SpringBoneSimulator3D_method_get_stiffness_damping_curve>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                  |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                     | :ref:`is_config_individual<class_SpringBoneSimulator3D_method_is_config_individual>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                                |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                     | :ref:`is_end_bone_extended<class_SpringBoneSimulator3D_method_is_end_bone_extended>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                                |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`reset<class_SpringBoneSimulator3D_method_reset>`\ (\ )                                                                                                                                                                     |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_center_bone<class_SpringBoneSimulator3D_method_set_center_bone>`\ (\ index\: :ref:`int<class_int>`, bone\: :ref:`int<class_int>`\ )                                                                                    |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_center_bone_name<class_SpringBoneSimulator3D_method_set_center_bone_name>`\ (\ index\: :ref:`int<class_int>`, bone_name\: :ref:`String<class_String>`\ )                                                               |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_center_from<class_SpringBoneSimulator3D_method_set_center_from>`\ (\ index\: :ref:`int<class_int>`, center_from\: :ref:`CenterFrom<enum_SpringBoneSimulator3D_CenterFrom>`\ )                                          |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_center_node<class_SpringBoneSimulator3D_method_set_center_node>`\ (\ index\: :ref:`int<class_int>`, node_path\: :ref:`NodePath<class_NodePath>`\ )                                                                     |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_collision_count<class_SpringBoneSimulator3D_method_set_collision_count>`\ (\ index\: :ref:`int<class_int>`, count\: :ref:`int<class_int>`\ )                                                                           |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_collision_path<class_SpringBoneSimulator3D_method_set_collision_path>`\ (\ index\: :ref:`int<class_int>`, collision\: :ref:`int<class_int>`, node_path\: :ref:`NodePath<class_NodePath>`\ )                            |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_drag<class_SpringBoneSimulator3D_method_set_drag>`\ (\ index\: :ref:`int<class_int>`, drag\: :ref:`float<class_float>`\ )                                                                                              |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_drag_damping_curve<class_SpringBoneSimulator3D_method_set_drag_damping_curve>`\ (\ index\: :ref:`int<class_int>`, curve\: :ref:`Curve<class_Curve>`\ )                                                                 |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_enable_all_child_collisions<class_SpringBoneSimulator3D_method_set_enable_all_child_collisions>`\ (\ index\: :ref:`int<class_int>`, enabled\: :ref:`bool<class_bool>`\ )                                               |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_end_bone<class_SpringBoneSimulator3D_method_set_end_bone>`\ (\ index\: :ref:`int<class_int>`, bone\: :ref:`int<class_int>`\ )                                                                                          |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_end_bone_direction<class_SpringBoneSimulator3D_method_set_end_bone_direction>`\ (\ index\: :ref:`int<class_int>`, bone_direction\: :ref:`BoneDirection<enum_SkeletonModifier3D_BoneDirection>`\ )                      |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_end_bone_length<class_SpringBoneSimulator3D_method_set_end_bone_length>`\ (\ index\: :ref:`int<class_int>`, length\: :ref:`float<class_float>`\ )                                                                      |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_end_bone_name<class_SpringBoneSimulator3D_method_set_end_bone_name>`\ (\ index\: :ref:`int<class_int>`, bone_name\: :ref:`String<class_String>`\ )                                                                     |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_exclude_collision_count<class_SpringBoneSimulator3D_method_set_exclude_collision_count>`\ (\ index\: :ref:`int<class_int>`, count\: :ref:`int<class_int>`\ )                                                           |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_exclude_collision_path<class_SpringBoneSimulator3D_method_set_exclude_collision_path>`\ (\ index\: :ref:`int<class_int>`, collision\: :ref:`int<class_int>`, node_path\: :ref:`NodePath<class_NodePath>`\ )            |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_extend_end_bone<class_SpringBoneSimulator3D_method_set_extend_end_bone>`\ (\ index\: :ref:`int<class_int>`, enabled\: :ref:`bool<class_bool>`\ )                                                                       |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_gravity<class_SpringBoneSimulator3D_method_set_gravity>`\ (\ index\: :ref:`int<class_int>`, gravity\: :ref:`float<class_float>`\ )                                                                                     |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_gravity_damping_curve<class_SpringBoneSimulator3D_method_set_gravity_damping_curve>`\ (\ index\: :ref:`int<class_int>`, curve\: :ref:`Curve<class_Curve>`\ )                                                           |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_gravity_direction<class_SpringBoneSimulator3D_method_set_gravity_direction>`\ (\ index\: :ref:`int<class_int>`, gravity_direction\: :ref:`Vector3<class_Vector3>`\ )                                                   |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_individual_config<class_SpringBoneSimulator3D_method_set_individual_config>`\ (\ index\: :ref:`int<class_int>`, enabled\: :ref:`bool<class_bool>`\ )                                                                   |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_joint_drag<class_SpringBoneSimulator3D_method_set_joint_drag>`\ (\ index\: :ref:`int<class_int>`, joint\: :ref:`int<class_int>`, drag\: :ref:`float<class_float>`\ )                                                   |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_joint_gravity<class_SpringBoneSimulator3D_method_set_joint_gravity>`\ (\ index\: :ref:`int<class_int>`, joint\: :ref:`int<class_int>`, gravity\: :ref:`float<class_float>`\ )                                          |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_joint_gravity_direction<class_SpringBoneSimulator3D_method_set_joint_gravity_direction>`\ (\ index\: :ref:`int<class_int>`, joint\: :ref:`int<class_int>`, gravity_direction\: :ref:`Vector3<class_Vector3>`\ )        |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_joint_radius<class_SpringBoneSimulator3D_method_set_joint_radius>`\ (\ index\: :ref:`int<class_int>`, joint\: :ref:`int<class_int>`, radius\: :ref:`float<class_float>`\ )                                             |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_joint_rotation_axis<class_SpringBoneSimulator3D_method_set_joint_rotation_axis>`\ (\ index\: :ref:`int<class_int>`, joint\: :ref:`int<class_int>`, axis\: :ref:`RotationAxis<enum_SkeletonModifier3D_RotationAxis>`\ ) |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_joint_rotation_axis_vector<class_SpringBoneSimulator3D_method_set_joint_rotation_axis_vector>`\ (\ index\: :ref:`int<class_int>`, joint\: :ref:`int<class_int>`, vector\: :ref:`Vector3<class_Vector3>`\ )             |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_joint_stiffness<class_SpringBoneSimulator3D_method_set_joint_stiffness>`\ (\ index\: :ref:`int<class_int>`, joint\: :ref:`int<class_int>`, stiffness\: :ref:`float<class_float>`\ )                                    |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_radius<class_SpringBoneSimulator3D_method_set_radius>`\ (\ index\: :ref:`int<class_int>`, radius\: :ref:`float<class_float>`\ )                                                                                        |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_radius_damping_curve<class_SpringBoneSimulator3D_method_set_radius_damping_curve>`\ (\ index\: :ref:`int<class_int>`, curve\: :ref:`Curve<class_Curve>`\ )                                                             |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_root_bone<class_SpringBoneSimulator3D_method_set_root_bone>`\ (\ index\: :ref:`int<class_int>`, bone\: :ref:`int<class_int>`\ )                                                                                        |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_root_bone_name<class_SpringBoneSimulator3D_method_set_root_bone_name>`\ (\ index\: :ref:`int<class_int>`, bone_name\: :ref:`String<class_String>`\ )                                                                   |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_rotation_axis<class_SpringBoneSimulator3D_method_set_rotation_axis>`\ (\ index\: :ref:`int<class_int>`, axis\: :ref:`RotationAxis<enum_SkeletonModifier3D_RotationAxis>`\ )                                            |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_rotation_axis_vector<class_SpringBoneSimulator3D_method_set_rotation_axis_vector>`\ (\ index\: :ref:`int<class_int>`, vector\: :ref:`Vector3<class_Vector3>`\ )                                                        |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_stiffness<class_SpringBoneSimulator3D_method_set_stiffness>`\ (\ index\: :ref:`int<class_int>`, stiffness\: :ref:`float<class_float>`\ )                                                                               |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_stiffness_damping_curve<class_SpringBoneSimulator3D_method_set_stiffness_damping_curve>`\ (\ index\: :ref:`int<class_int>`, curve\: :ref:`Curve<class_Curve>`\ )                                                       |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **CenterFrom**: `🔗`




The world origin is defined as center.




The [Node3D](class_node3d.md) specified by `set_center_node()` is defined as center.

If [Node3D](class_node3d.md) is not found, the parent [Skeleton3D](class_skeleton3d.md) is treated as center.




The bone pose origin of the parent [Skeleton3D](class_skeleton3d.md) specified by `set_center_bone()` is defined as center.

If [Node3D](class_node3d.md) is not found, the parent [Skeleton3D](class_skeleton3d.md) is treated as center.


----



## Property Descriptions






- |void| **set_external_force**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_external_force**\ (\ )

The constant force that always affected bones. It is equal to the result when the parent [Skeleton3D](class_skeleton3d.md) moves at this speed in the opposite direction.

This is useful for effects such as wind and anti-gravity.


----





- |void| **set_mutable_bone_axes**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **are_bone_axes_mutable**\ (\ )

If `true`, the solver retrieves the bone axis from the bone pose every frame.

If `false`, the solver retrieves the bone axis from the bone rest and caches it, which increases performance slightly, but position changes in the bone pose made before processing this **SpringBoneSimulator3D** are ignored.


----





- |void| **set_setting_count**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_setting_count**\ (\ )

The number of settings.


----



## Method Descriptions





Returns `true` if all child [SpringBoneCollision3D](class_springbonecollision3d.md)\ s are contained in the collision list at `index` in the settings.


----



|void| **clear_collisions**\ (\ index\: [int](class_int.md)\ ) `🔗`

Clears all collisions from the collision list at `index` in the settings when `are_all_child_collisions_enabled()` is `false`.


----



|void| **clear_exclude_collisions**\ (\ index\: [int](class_int.md)\ ) `🔗`

Clears all exclude collisions from the collision list at `index` in the settings when `are_all_child_collisions_enabled()` is `true`.


----



|void| **clear_settings**\ (\ ) `🔗`

Clears all settings.


----




Returns the center bone index of the bone chain.


----




Returns the center bone name of the bone chain.


----




Returns what the center originates from in the bone chain.


----




Returns the center node path of the bone chain.


----




Returns the collision count of the bone chain's collision list when `are_all_child_collisions_enabled()` is `false`.


----




Returns the node path of the [SpringBoneCollision3D](class_springbonecollision3d.md) at `collision` in the bone chain's collision list when `are_all_child_collisions_enabled()` is `false`.


----




Returns the drag force damping curve of the bone chain.


----




Returns the drag force damping curve of the bone chain.


----




Returns the end bone index of the bone chain.


----




Returns the tail direction of the end bone of the bone chain when `is_end_bone_extended()` is `true`.


----




Returns the end bone tail length of the bone chain when `is_end_bone_extended()` is `true`.


----




Returns the end bone name of the bone chain.


----




Returns the exclude collision count of the bone chain's exclude collision list when `are_all_child_collisions_enabled()` is `true`.


----




Returns the node path of the [SpringBoneCollision3D](class_springbonecollision3d.md) at `collision` in the bone chain's exclude collision list when `are_all_child_collisions_enabled()` is `true`.


----




Returns the gravity amount of the bone chain.


----




Returns the gravity amount damping curve of the bone chain.


----




Returns the gravity direction of the bone chain.


----




Returns the bone index at `joint` in the bone chain's joint list.


----




Returns the bone name at `joint` in the bone chain's joint list.


----




Returns the joint count of the bone chain's joint list.


----




Returns the drag force at `joint` in the bone chain's joint list.


----




Returns the gravity amount at `joint` in the bone chain's joint list.


----




Returns the gravity direction at `joint` in the bone chain's joint list.


----




Returns the radius at `joint` in the bone chain's joint list.


----




Returns the rotation axis at `joint` in the bone chain's joint list.


----




Returns the rotation axis vector for the specified joint in the bone chain. This vector represents the axis around which the joint can rotate. It is determined based on the rotation axis set for the joint.

If `get_joint_rotation_axis()` is [SkeletonModifier3D.ROTATION_AXIS_ALL](class_skeletonmodifier3d.md), this method returns `Vector3(0, 0, 0)`.


----




Returns the stiffness force at `joint` in the bone chain's joint list.


----




Returns the joint radius of the bone chain.


----




Returns the joint radius damping curve of the bone chain.


----




Returns the root bone index of the bone chain.


----




Returns the root bone name of the bone chain.


----




Returns the rotation axis of the bone chain.


----




Returns the rotation axis vector of the bone chain. This vector represents the axis around which the bone chain can rotate. It is determined based on the rotation axis set for the bone chain.

If `get_rotation_axis()` is [SkeletonModifier3D.ROTATION_AXIS_ALL](class_skeletonmodifier3d.md), this method returns `Vector3(0, 0, 0)`.


----




Returns the stiffness force of the bone chain.


----




Returns the stiffness force damping curve of the bone chain.


----




Returns `true` if the config can be edited individually for each joint.


----




Returns `true` if the end bone is extended to have a tail.


----



|void| **reset**\ (\ ) `🔗`

Resets a simulating state with respect to the current bone pose.

It is useful to prevent the simulation result getting violent. For example, calling this immediately after a call to [AnimationPlayer.play()](class_animationplayer.md) without a fading, or within the previous [SkeletonModifier3D.modification_processed](class_skeletonmodifier3d.md) signal if it's condition changes significantly.


----



|void| **set_center_bone**\ (\ index\: [int](class_int.md), bone\: [int](class_int.md)\ ) `🔗`

Sets the center bone index of the bone chain.


----



|void| **set_center_bone_name**\ (\ index\: [int](class_int.md), bone_name\: [String](class_string.md)\ ) `🔗`

Sets the center bone name of the bone chain.


----



|void| **set_center_from**\ (\ index\: [int](class_int.md), center_from\: `CenterFrom`\ ) `🔗`

Sets what the center originates from in the bone chain.

Bone movement is calculated based on the difference in relative distance between center and bone in the previous and next frames.

For example, if the parent [Skeleton3D](class_skeleton3d.md) is used as the center, the bones are considered to have not moved if the [Skeleton3D](class_skeleton3d.md) moves in the world.

In this case, only a change in the bone pose is considered to be a bone movement.


----



|void| **set_center_node**\ (\ index\: [int](class_int.md), node_path\: [NodePath](class_nodepath.md)\ ) `🔗`

Sets the center node path of the bone chain.


----



|void| **set_collision_count**\ (\ index\: [int](class_int.md), count\: [int](class_int.md)\ ) `🔗`

Sets the number of collisions in the collision list at `index` in the settings when `are_all_child_collisions_enabled()` is `false`.


----



|void| **set_collision_path**\ (\ index\: [int](class_int.md), collision\: [int](class_int.md), node_path\: [NodePath](class_nodepath.md)\ ) `🔗`

Sets the node path of the [SpringBoneCollision3D](class_springbonecollision3d.md) at `collision` in the bone chain's collision list when `are_all_child_collisions_enabled()` is `false`.


----



|void| **set_drag**\ (\ index\: [int](class_int.md), drag\: [float](class_float.md)\ ) `🔗`

Sets the drag force of the bone chain. The greater the value, the more suppressed the wiggling.

The value is scaled by `set_drag_damping_curve()` and cached in each joint setting in the joint list.


----



|void| **set_drag_damping_curve**\ (\ index\: [int](class_int.md), curve\: [Curve](class_curve.md)\ ) `🔗`

Sets the drag force damping curve of the bone chain.


----



|void| **set_enable_all_child_collisions**\ (\ index\: [int](class_int.md), enabled\: [bool](class_bool.md)\ ) `🔗`

If `enabled` is `true`, all child [SpringBoneCollision3D](class_springbonecollision3d.md)\ s are colliding and `set_exclude_collision_path()` is enabled as an exclusion list at `index` in the settings.

If `enabled` is `false`, you need to manually register all valid collisions with `set_collision_path()`.


----



|void| **set_end_bone**\ (\ index\: [int](class_int.md), bone\: [int](class_int.md)\ ) `🔗`

Sets the end bone index of the bone chain.


----



|void| **set_end_bone_direction**\ (\ index\: [int](class_int.md), bone_direction\: [BoneDirection](class_skeletonmodifier3d.md)\ ) `🔗`

Sets the end bone tail direction of the bone chain when `is_end_bone_extended()` is `true`.


----



|void| **set_end_bone_length**\ (\ index\: [int](class_int.md), length\: [float](class_float.md)\ ) `🔗`

Sets the end bone tail length of the bone chain when `is_end_bone_extended()` is `true`.


----



|void| **set_end_bone_name**\ (\ index\: [int](class_int.md), bone_name\: [String](class_string.md)\ ) `🔗`

Sets the end bone name of the bone chain.

**Note:** End bone must be the root bone or a child of the root bone. If they are the same, the tail must be extended by `set_extend_end_bone()` to jiggle the bone.


----



|void| **set_exclude_collision_count**\ (\ index\: [int](class_int.md), count\: [int](class_int.md)\ ) `🔗`

Sets the number of exclude collisions in the exclude collision list at `index` in the settings when `are_all_child_collisions_enabled()` is `true`.


----



|void| **set_exclude_collision_path**\ (\ index\: [int](class_int.md), collision\: [int](class_int.md), node_path\: [NodePath](class_nodepath.md)\ ) `🔗`

Sets the node path of the [SpringBoneCollision3D](class_springbonecollision3d.md) at `collision` in the bone chain's exclude collision list when `are_all_child_collisions_enabled()` is `true`.


----



|void| **set_extend_end_bone**\ (\ index\: [int](class_int.md), enabled\: [bool](class_bool.md)\ ) `🔗`

If `enabled` is `true`, the end bone is extended to have a tail.

The extended tail config is allocated to the last element in the joint list. In other words, if you set `enabled` to `false`, the config of the last element in the joint list has no effect in the simulated result.


----



|void| **set_gravity**\ (\ index\: [int](class_int.md), gravity\: [float](class_float.md)\ ) `🔗`

Sets the gravity amount of the bone chain. This value is not an acceleration, but a constant velocity of movement in `set_gravity_direction()`.

If `gravity` is not `0`, the modified pose will not return to the original pose since it is always affected by gravity.

The value is scaled by `set_gravity_damping_curve()` and cached in each joint setting in the joint list.


----



|void| **set_gravity_damping_curve**\ (\ index\: [int](class_int.md), curve\: [Curve](class_curve.md)\ ) `🔗`

Sets the gravity amount damping curve of the bone chain.


----



|void| **set_gravity_direction**\ (\ index\: [int](class_int.md), gravity_direction\: [Vector3](class_vector3.md)\ ) `🔗`

Sets the gravity direction of the bone chain. This value is internally normalized and then multiplied by `set_gravity()`.

The value is cached in each joint setting in the joint list.


----



|void| **set_individual_config**\ (\ index\: [int](class_int.md), enabled\: [bool](class_bool.md)\ ) `🔗`

If `enabled` is `true`, the config can be edited individually for each joint.


----



|void| **set_joint_drag**\ (\ index\: [int](class_int.md), joint\: [int](class_int.md), drag\: [float](class_float.md)\ ) `🔗`

Sets the drag force at `joint` in the bone chain's joint list when `is_config_individual()` is `true`.


----



|void| **set_joint_gravity**\ (\ index\: [int](class_int.md), joint\: [int](class_int.md), gravity\: [float](class_float.md)\ ) `🔗`

Sets the gravity amount at `joint` in the bone chain's joint list when `is_config_individual()` is `true`.


----



|void| **set_joint_gravity_direction**\ (\ index\: [int](class_int.md), joint\: [int](class_int.md), gravity_direction\: [Vector3](class_vector3.md)\ ) `🔗`

Sets the gravity direction at `joint` in the bone chain's joint list when `is_config_individual()` is `true`.


----



|void| **set_joint_radius**\ (\ index\: [int](class_int.md), joint\: [int](class_int.md), radius\: [float](class_float.md)\ ) `🔗`

Sets the joint radius at `joint` in the bone chain's joint list when `is_config_individual()` is `true`.


----



|void| **set_joint_rotation_axis**\ (\ index\: [int](class_int.md), joint\: [int](class_int.md), axis\: [RotationAxis](class_skeletonmodifier3d.md)\ ) `🔗`

Sets the rotation axis at `joint` in the bone chain's joint list when `is_config_individual()` is `true`.

The axes are based on the reference pose's space, if `axis` is [SkeletonModifier3D.ROTATION_AXIS_CUSTOM](class_skeletonmodifier3d.md), you can specify any axis.

In here, the reference pose is the bone pose immediately before the simulation.

**Note:** The rotation axis and the forward vector shouldn't be colinear to avoid unintended rotation since **SpringBoneSimulator3D** does not factor in twisting forces.


----



|void| **set_joint_rotation_axis_vector**\ (\ index\: [int](class_int.md), joint\: [int](class_int.md), vector\: [Vector3](class_vector3.md)\ ) `🔗`

Sets the rotation axis vector for the specified joint in the bone chain.

This vector is normalized by an internal process and represents the axis around which the bone chain can rotate.

If the vector length is `0`, it is considered synonymous with [SkeletonModifier3D.ROTATION_AXIS_ALL](class_skeletonmodifier3d.md).


----



|void| **set_joint_stiffness**\ (\ index\: [int](class_int.md), joint\: [int](class_int.md), stiffness\: [float](class_float.md)\ ) `🔗`

Sets the stiffness force at `joint` in the bone chain's joint list when `is_config_individual()` is `true`.


----



|void| **set_radius**\ (\ index\: [int](class_int.md), radius\: [float](class_float.md)\ ) `🔗`

Sets the joint radius of the bone chain. It is used to move and slide with the [SpringBoneCollision3D](class_springbonecollision3d.md) in the collision list.

The value is scaled by `set_radius_damping_curve()` and cached in each joint setting in the joint list.


----



|void| **set_radius_damping_curve**\ (\ index\: [int](class_int.md), curve\: [Curve](class_curve.md)\ ) `🔗`

Sets the joint radius damping curve of the bone chain.


----



|void| **set_root_bone**\ (\ index\: [int](class_int.md), bone\: [int](class_int.md)\ ) `🔗`

Sets the root bone index of the bone chain.


----



|void| **set_root_bone_name**\ (\ index\: [int](class_int.md), bone_name\: [String](class_string.md)\ ) `🔗`

Sets the root bone name of the bone chain.


----



|void| **set_rotation_axis**\ (\ index\: [int](class_int.md), axis\: [RotationAxis](class_skeletonmodifier3d.md)\ ) `🔗`

Sets the rotation axis of the bone chain. If set to a specific axis, it acts like a hinge joint. The value is cached in each joint setting in the joint list.

The axes are based on the reference pose's space, if `axis` is [SkeletonModifier3D.ROTATION_AXIS_CUSTOM](class_skeletonmodifier3d.md), you can specify any axis.

In here, the reference pose is the bone pose immediately before the simulation.

**Note:** The rotation axis vector and the forward vector shouldn't be colinear to avoid unintended rotation since **SpringBoneSimulator3D** does not factor in twisting forces.


----



|void| **set_rotation_axis_vector**\ (\ index\: [int](class_int.md), vector\: [Vector3](class_vector3.md)\ ) `🔗`

Sets the rotation axis vector of the bone chain. The value is cached in each joint setting in the joint list.

This vector is normalized by an internal process and represents the axis around which the bone chain can rotate.

If the vector length is `0`, it is considered synonymous with [SkeletonModifier3D.ROTATION_AXIS_ALL](class_skeletonmodifier3d.md).


----



|void| **set_stiffness**\ (\ index\: [int](class_int.md), stiffness\: [float](class_float.md)\ ) `🔗`

Sets the stiffness force of the bone chain. The greater the value, the faster it recovers to its initial pose.

If `stiffness` is `0`, the modified pose will not return to the original pose.

The value is scaled by `set_stiffness_damping_curve()` and cached in each joint setting in the joint list.


----



|void| **set_stiffness_damping_curve**\ (\ index\: [int](class_int.md), curve\: [Curve](class_curve.md)\ ) `🔗`

Sets the stiffness force damping curve of the bone chain.

Related: [Animation hub](../../Topic%20Hubs/Animation.md) · [Library index](../../INDEX.md) · [SkeletonModifier3D](class_skeletonmodifier3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [Curve](class_curve.md) · [PhysicsServer3D](class_physicsserver3d.md) · [SpringBoneCollision3D](class_springbonecollision3d.md) · [Skeleton3D](class_skeleton3d.md) · [Vector3](class_vector3.md) · [bool](class_bool.md) · [int](class_int.md) · [String](class_string.md) · [NodePath](class_nodepath.md) · [float](class_float.md) · [AnimationPlayer](class_animationplayer.md)
