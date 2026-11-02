---
title: "Godot 4.7 - LimitAngularVelocityModifier3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_limitangularvelocitymodifier3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_limitangularvelocitymodifier3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_limitangularvelocitymodifier3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# LimitAngularVelocityModifier3D


**Inherits:** [SkeletonModifier3D](class_skeletonmodifier3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

Limit bone rotation angular velocity.



## Description


This modifier limits bone rotation angular velocity by comparing poses between previous and current frame.

You can add bone chains by specifying their root and end bones, then add the bones between them to a list. Modifier processes either that list or the bones excluding those in the list depending on the option `exclude`.

**Note:** Most methods in this class take an `index` parameter. This parameter specifies which setting list entry to return if the IK has multiple entries (e.g. `settings/<index>/root_bone_name`).



## Properties




```text
+---------------------------+-------------------------------------------------------------------------------------------------+---------------+
| :ref:`int<class_int>`     | :ref:`chain_count<class_LimitAngularVelocityModifier3D_property_chain_count>`                   | ``0``         |
+---------------------------+-------------------------------------------------------------------------------------------------+---------------+
| :ref:`bool<class_bool>`   | :ref:`exclude<class_LimitAngularVelocityModifier3D_property_exclude>`                           | ``false``     |
+---------------------------+-------------------------------------------------------------------------------------------------+---------------+
| :ref:`int<class_int>`     | :ref:`joint_count<class_LimitAngularVelocityModifier3D_property_joint_count>`                   | ``0``         |
+---------------------------+-------------------------------------------------------------------------------------------------+---------------+
| :ref:`float<class_float>` | :ref:`max_angular_velocity<class_LimitAngularVelocityModifier3D_property_max_angular_velocity>` | ``6.2831855`` |
+---------------------------+-------------------------------------------------------------------------------------------------+---------------+
```




## Methods




```text
+-----------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                      | :ref:`clear_chains<class_LimitAngularVelocityModifier3D_method_clear_chains>`\ (\ )                                                                                     |
+-----------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`       | :ref:`get_end_bone<class_LimitAngularVelocityModifier3D_method_get_end_bone>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                              |
+-----------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>` | :ref:`get_end_bone_name<class_LimitAngularVelocityModifier3D_method_get_end_bone_name>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                    |
+-----------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`       | :ref:`get_root_bone<class_LimitAngularVelocityModifier3D_method_get_root_bone>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                            |
+-----------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>` | :ref:`get_root_bone_name<class_LimitAngularVelocityModifier3D_method_get_root_bone_name>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                  |
+-----------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                      | :ref:`reset<class_LimitAngularVelocityModifier3D_method_reset>`\ (\ )                                                                                                   |
+-----------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                      | :ref:`set_end_bone<class_LimitAngularVelocityModifier3D_method_set_end_bone>`\ (\ index\: :ref:`int<class_int>`, bone\: :ref:`int<class_int>`\ )                        |
+-----------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                      | :ref:`set_end_bone_name<class_LimitAngularVelocityModifier3D_method_set_end_bone_name>`\ (\ index\: :ref:`int<class_int>`, bone_name\: :ref:`String<class_String>`\ )   |
+-----------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                      | :ref:`set_root_bone<class_LimitAngularVelocityModifier3D_method_set_root_bone>`\ (\ index\: :ref:`int<class_int>`, bone\: :ref:`int<class_int>`\ )                      |
+-----------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                      | :ref:`set_root_bone_name<class_LimitAngularVelocityModifier3D_method_set_root_bone_name>`\ (\ index\: :ref:`int<class_int>`, bone_name\: :ref:`String<class_String>`\ ) |
+-----------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_chain_count**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_chain_count**\ (\ )

The number of chains.


----





- |void| **set_exclude**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_exclude**\ (\ )

If `true`, the modifier processes bones not included in the bone list.

If `false`, the bones processed by the modifier are equal to the bone list.


----




The number of joints in the list which created by chains dynamically.


----





- |void| **set_max_angular_velocity**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_max_angular_velocity**\ (\ )

The maximum angular velocity per second.


----



## Method Descriptions




|void| **clear_chains**\ (\ ) `🔗`

Clear all chains.


----




Returns the end bone index of the bone chain.


----




Returns the end bone name of the bone chain.


----




Returns the root bone index of the bone chain.


----




Returns the root bone name of the bone chain.


----



|void| **reset**\ (\ ) `🔗`

Sets the reference pose for angle comparison to the current pose with the influence of constraints removed. This function is automatically triggered when joints change or upon activation.


----



|void| **set_end_bone**\ (\ index\: [int](class_int.md), bone\: [int](class_int.md)\ ) `🔗`

Sets the end bone index of the bone chain.


----



|void| **set_end_bone_name**\ (\ index\: [int](class_int.md), bone_name\: [String](class_string.md)\ ) `🔗`

Sets the end bone name of the bone chain.

**Note:** End bone must be the root bone or a child of the root bone.


----



|void| **set_root_bone**\ (\ index\: [int](class_int.md), bone\: [int](class_int.md)\ ) `🔗`

Sets the root bone index of the bone chain.


----



|void| **set_root_bone_name**\ (\ index\: [int](class_int.md), bone_name\: [String](class_string.md)\ ) `🔗`

Sets the root bone name of the bone chain.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [SkeletonModifier3D](class_skeletonmodifier3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [int](class_int.md) · [bool](class_bool.md) · [float](class_float.md) · [String](class_string.md)
