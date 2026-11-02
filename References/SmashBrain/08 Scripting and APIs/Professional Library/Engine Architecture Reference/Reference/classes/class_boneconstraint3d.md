---
title: "Godot 4.7 - BoneConstraint3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "animation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_boneconstraint3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_boneconstraint3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_boneconstraint3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# BoneConstraint3D


**Inherits:** [SkeletonModifier3D](class_skeletonmodifier3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [AimModifier3D](class_aimmodifier3d.md), [ConvertTransformModifier3D](class_converttransformmodifier3d.md), [CopyTransformModifier3D](class_copytransformmodifier3d.md)

A node that may modify Skeleton3D's bone with associating the two bones.



## Description


Base class of [SkeletonModifier3D](class_skeletonmodifier3d.md) that modifies the bone set in `set_apply_bone()` based on the transform of the bone retrieved by `get_reference_bone()`.

**Note:** Most methods in this class take an `index` parameter. This parameter specifies which setting list entry to return if the IK has multiple entries (e.g. `settings/<index>/amount`).



## Methods




```text
+-----------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                    | :ref:`clear_setting<class_BoneConstraint3D_method_clear_setting>`\ (\ )                                                                                                            |
+-----------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                 | :ref:`get_amount<class_BoneConstraint3D_method_get_amount>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                           |
+-----------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                     | :ref:`get_apply_bone<class_BoneConstraint3D_method_get_apply_bone>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                   |
+-----------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                               | :ref:`get_apply_bone_name<class_BoneConstraint3D_method_get_apply_bone_name>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                         |
+-----------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                     | :ref:`get_reference_bone<class_BoneConstraint3D_method_get_reference_bone>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                           |
+-----------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                               | :ref:`get_reference_bone_name<class_BoneConstraint3D_method_get_reference_bone_name>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                 |
+-----------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`NodePath<class_NodePath>`                           | :ref:`get_reference_node<class_BoneConstraint3D_method_get_reference_node>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                           |
+-----------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`ReferenceType<enum_BoneConstraint3D_ReferenceType>` | :ref:`get_reference_type<class_BoneConstraint3D_method_get_reference_type>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                           |
+-----------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                     | :ref:`get_setting_count<class_BoneConstraint3D_method_get_setting_count>`\ (\ ) |const|                                                                                            |
+-----------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                    | :ref:`set_amount<class_BoneConstraint3D_method_set_amount>`\ (\ index\: :ref:`int<class_int>`, amount\: :ref:`float<class_float>`\ )                                               |
+-----------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                    | :ref:`set_apply_bone<class_BoneConstraint3D_method_set_apply_bone>`\ (\ index\: :ref:`int<class_int>`, bone\: :ref:`int<class_int>`\ )                                             |
+-----------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                    | :ref:`set_apply_bone_name<class_BoneConstraint3D_method_set_apply_bone_name>`\ (\ index\: :ref:`int<class_int>`, bone_name\: :ref:`String<class_String>`\ )                        |
+-----------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                    | :ref:`set_reference_bone<class_BoneConstraint3D_method_set_reference_bone>`\ (\ index\: :ref:`int<class_int>`, bone\: :ref:`int<class_int>`\ )                                     |
+-----------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                    | :ref:`set_reference_bone_name<class_BoneConstraint3D_method_set_reference_bone_name>`\ (\ index\: :ref:`int<class_int>`, bone_name\: :ref:`String<class_String>`\ )                |
+-----------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                    | :ref:`set_reference_node<class_BoneConstraint3D_method_set_reference_node>`\ (\ index\: :ref:`int<class_int>`, node\: :ref:`NodePath<class_NodePath>`\ )                           |
+-----------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                    | :ref:`set_reference_type<class_BoneConstraint3D_method_set_reference_type>`\ (\ index\: :ref:`int<class_int>`, type\: :ref:`ReferenceType<enum_BoneConstraint3D_ReferenceType>`\ ) |
+-----------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                    | :ref:`set_setting_count<class_BoneConstraint3D_method_set_setting_count>`\ (\ count\: :ref:`int<class_int>`\ )                                                                     |
+-----------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **ReferenceType**: `🔗`




The reference target is a bone. In this case, the reference target spaces is local space.




The reference target is a [Node3D](class_node3d.md). In this case, the reference target spaces is model space.

In other words, the reference target's coordinates are treated as if it were placed directly under [Skeleton3D](class_skeleton3d.md) which parent of the **BoneConstraint3D**.


----



## Method Descriptions




|void| **clear_setting**\ (\ ) `🔗`

Clear all settings.


----




Returns the apply amount of the setting at `index`.


----




Returns the apply bone of the setting at `index`. This bone will be modified.


----




Returns the apply bone name of the setting at `index`. This bone will be modified.


----




Returns the reference bone of the setting at `index`.

This bone will be only referenced and not modified by this modifier.


----




Returns the reference bone name of the setting at `index`.

This bone will be only referenced and not modified by this modifier.


----




Returns the reference node path of the setting at `index`.

This node will be only referenced and not modified by this modifier.


----




Returns the reference target type of the setting at `index`. See also `ReferenceType`.


----




Returns the number of settings in the modifier.


----



|void| **set_amount**\ (\ index\: [int](class_int.md), amount\: [float](class_float.md)\ ) `🔗`

Sets the apply amount of the setting at `index` to `amount`.


----



|void| **set_apply_bone**\ (\ index\: [int](class_int.md), bone\: [int](class_int.md)\ ) `🔗`

Sets the apply bone of the setting at `index` to `bone`. This bone will be modified.


----



|void| **set_apply_bone_name**\ (\ index\: [int](class_int.md), bone_name\: [String](class_string.md)\ ) `🔗`

Sets the apply bone of the setting at `index` to `bone_name`. This bone will be modified.


----



|void| **set_reference_bone**\ (\ index\: [int](class_int.md), bone\: [int](class_int.md)\ ) `🔗`

Sets the reference bone of the setting at `index` to `bone`.

This bone will be only referenced and not modified by this modifier.


----



|void| **set_reference_bone_name**\ (\ index\: [int](class_int.md), bone_name\: [String](class_string.md)\ ) `🔗`

Sets the reference bone of the setting at `index` to `bone_name`.

This bone will be only referenced and not modified by this modifier.


----



|void| **set_reference_node**\ (\ index\: [int](class_int.md), node\: [NodePath](class_nodepath.md)\ ) `🔗`

Sets the reference node path of the setting at `index` to `node`.

This node will be only referenced and not modified by this modifier.


----



|void| **set_reference_type**\ (\ index\: [int](class_int.md), type\: `ReferenceType`\ ) `🔗`

Sets the reference target type of the setting at `index` to `type`. See also `ReferenceType`.


----



|void| **set_setting_count**\ (\ count\: [int](class_int.md)\ ) `🔗`

Sets the number of settings in the modifier.

Related: [Animation hub](../../Topic%20Hubs/Animation.md) · [Library index](../../INDEX.md) · [SkeletonModifier3D](class_skeletonmodifier3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [AimModifier3D](class_aimmodifier3d.md) · [ConvertTransformModifier3D](class_converttransformmodifier3d.md) · [CopyTransformModifier3D](class_copytransformmodifier3d.md) · [float](class_float.md) · [int](class_int.md) · [String](class_string.md) · [NodePath](class_nodepath.md) · [Skeleton3D](class_skeleton3d.md)
