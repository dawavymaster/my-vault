---
title: "Godot 4.7 - CopyTransformModifier3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "mathematics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_copytransformmodifier3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_copytransformmodifier3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_copytransformmodifier3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# CopyTransformModifier3D


**Inherits:** [BoneConstraint3D](class_boneconstraint3d.md) **<** [SkeletonModifier3D](class_skeletonmodifier3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A [SkeletonModifier3D](class_skeletonmodifier3d.md) that apply transform to the bone which copied from reference.



## Description


Apply the copied transform of the bone set by [BoneConstraint3D.set_reference_bone()](class_boneconstraint3d.md) to the bone set by [BoneConstraint3D.set_apply_bone()](class_boneconstraint3d.md) with processing it with some masks and options.

There are 4 ways to apply the transform, depending on the combination of `set_relative()` and `set_additive()`.

**Relative + Additive:**\ 

- Extract reference pose relative to the rest and add it to the apply bone's pose.

**Relative + Not Additive:**\ 

- Extract reference pose relative to the rest and add it to the apply bone's rest.

**Not Relative + Additive:**\ 

- Extract reference pose absolutely and add it to the apply bone's pose.

**Not Relative + Not Additive:**\ 

- Extract reference pose absolutely and the apply bone's pose is replaced with it.

**Note:** Relative option is available only in the case [BoneConstraint3D.get_reference_type()](class_boneconstraint3d.md) is [BoneConstraint3D.REFERENCE_TYPE_BONE](class_boneconstraint3d.md). See also [ReferenceType](class_boneconstraint3d.md).



## Properties




```text
+-----------------------+----------------------------------------------------------------------------+-------+
| :ref:`int<class_int>` | :ref:`setting_count<class_CopyTransformModifier3D_property_setting_count>` | ``0`` |
+-----------------------+----------------------------------------------------------------------------+-------+
```




## Methods




```text
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |bitfield|\[:ref:`AxisFlag<enum_CopyTransformModifier3D_AxisFlag>`\]           | :ref:`get_axis_flags<class_CopyTransformModifier3D_method_get_axis_flags>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                      |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |bitfield|\[:ref:`TransformFlag<enum_CopyTransformModifier3D_TransformFlag>`\] | :ref:`get_copy_flags<class_CopyTransformModifier3D_method_get_copy_flags>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                      |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |bitfield|\[:ref:`AxisFlag<enum_CopyTransformModifier3D_AxisFlag>`\]           | :ref:`get_invert_flags<class_CopyTransformModifier3D_method_get_invert_flags>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                  |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                        | :ref:`is_additive<class_CopyTransformModifier3D_method_is_additive>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                            |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                        | :ref:`is_axis_x_enabled<class_CopyTransformModifier3D_method_is_axis_x_enabled>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                        | :ref:`is_axis_x_inverted<class_CopyTransformModifier3D_method_is_axis_x_inverted>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                              |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                        | :ref:`is_axis_y_enabled<class_CopyTransformModifier3D_method_is_axis_y_enabled>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                        | :ref:`is_axis_y_inverted<class_CopyTransformModifier3D_method_is_axis_y_inverted>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                              |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                        | :ref:`is_axis_z_enabled<class_CopyTransformModifier3D_method_is_axis_z_enabled>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                        | :ref:`is_axis_z_inverted<class_CopyTransformModifier3D_method_is_axis_z_inverted>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                              |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                        | :ref:`is_position_copying<class_CopyTransformModifier3D_method_is_position_copying>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                            |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                        | :ref:`is_relative<class_CopyTransformModifier3D_method_is_relative>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                            |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                        | :ref:`is_rotation_copying<class_CopyTransformModifier3D_method_is_rotation_copying>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                            |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                        | :ref:`is_scale_copying<class_CopyTransformModifier3D_method_is_scale_copying>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                  |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                         | :ref:`set_additive<class_CopyTransformModifier3D_method_set_additive>`\ (\ index\: :ref:`int<class_int>`, enabled\: :ref:`bool<class_bool>`\ )                                                               |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                         | :ref:`set_axis_flags<class_CopyTransformModifier3D_method_set_axis_flags>`\ (\ index\: :ref:`int<class_int>`, axis_flags\: |bitfield|\[:ref:`AxisFlag<enum_CopyTransformModifier3D_AxisFlag>`\]\ )           |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                         | :ref:`set_axis_x_enabled<class_CopyTransformModifier3D_method_set_axis_x_enabled>`\ (\ index\: :ref:`int<class_int>`, enabled\: :ref:`bool<class_bool>`\ )                                                   |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                         | :ref:`set_axis_x_inverted<class_CopyTransformModifier3D_method_set_axis_x_inverted>`\ (\ index\: :ref:`int<class_int>`, enabled\: :ref:`bool<class_bool>`\ )                                                 |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                         | :ref:`set_axis_y_enabled<class_CopyTransformModifier3D_method_set_axis_y_enabled>`\ (\ index\: :ref:`int<class_int>`, enabled\: :ref:`bool<class_bool>`\ )                                                   |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                         | :ref:`set_axis_y_inverted<class_CopyTransformModifier3D_method_set_axis_y_inverted>`\ (\ index\: :ref:`int<class_int>`, enabled\: :ref:`bool<class_bool>`\ )                                                 |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                         | :ref:`set_axis_z_enabled<class_CopyTransformModifier3D_method_set_axis_z_enabled>`\ (\ index\: :ref:`int<class_int>`, enabled\: :ref:`bool<class_bool>`\ )                                                   |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                         | :ref:`set_axis_z_inverted<class_CopyTransformModifier3D_method_set_axis_z_inverted>`\ (\ index\: :ref:`int<class_int>`, enabled\: :ref:`bool<class_bool>`\ )                                                 |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                         | :ref:`set_copy_flags<class_CopyTransformModifier3D_method_set_copy_flags>`\ (\ index\: :ref:`int<class_int>`, copy_flags\: |bitfield|\[:ref:`TransformFlag<enum_CopyTransformModifier3D_TransformFlag>`\]\ ) |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                         | :ref:`set_copy_position<class_CopyTransformModifier3D_method_set_copy_position>`\ (\ index\: :ref:`int<class_int>`, enabled\: :ref:`bool<class_bool>`\ )                                                     |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                         | :ref:`set_copy_rotation<class_CopyTransformModifier3D_method_set_copy_rotation>`\ (\ index\: :ref:`int<class_int>`, enabled\: :ref:`bool<class_bool>`\ )                                                     |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                         | :ref:`set_copy_scale<class_CopyTransformModifier3D_method_set_copy_scale>`\ (\ index\: :ref:`int<class_int>`, enabled\: :ref:`bool<class_bool>`\ )                                                           |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                         | :ref:`set_invert_flags<class_CopyTransformModifier3D_method_set_invert_flags>`\ (\ index\: :ref:`int<class_int>`, axis_flags\: |bitfield|\[:ref:`AxisFlag<enum_CopyTransformModifier3D_AxisFlag>`\]\ )       |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                         | :ref:`set_relative<class_CopyTransformModifier3D_method_set_relative>`\ (\ index\: :ref:`int<class_int>`, enabled\: :ref:`bool<class_bool>`\ )                                                               |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




flags **TransformFlag**: `🔗`




If set, allows to copy the position.




If set, allows to copy the rotation.




If set, allows to copy the scale.




If set, allows to copy the position/rotation/scale.


----



flags **AxisFlag**: `🔗`




If set, allows to process the X-axis.




If set, allows to process the Y-axis.




If set, allows to process the Z-axis.




If set, allows to process the all axes.


----



## Property Descriptions






- |void| **set_setting_count**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_setting_count**\ (\ )

The number of settings in the modifier.


----



## Method Descriptions




|bitfield|\[`AxisFlag`\] **get_axis_flags**\ (\ index\: [int](class_int.md)\ ) |const| `🔗`

Returns the axis flags of the setting at `index`.


----



|bitfield|\[`TransformFlag`\] **get_copy_flags**\ (\ index\: [int](class_int.md)\ ) |const| `🔗`

Returns the copy flags of the setting at `index`.


----



|bitfield|\[`AxisFlag`\] **get_invert_flags**\ (\ index\: [int](class_int.md)\ ) |const| `🔗`

Returns the invert flags of the setting at `index`.


----




Returns `true` if the additive option is enabled in the setting at `index`.


----




Returns `true` if the enable flags has the flag for the X-axis in the setting at `index`. See also `set_axis_flags()`.


----




Returns `true` if the invert flags has the flag for the X-axis in the setting at `index`. See also `set_invert_flags()`.


----




Returns `true` if the enable flags has the flag for the Y-axis in the setting at `index`. See also `set_axis_flags()`.


----




Returns `true` if the invert flags has the flag for the Y-axis in the setting at `index`. See also `set_invert_flags()`.


----




Returns `true` if the enable flags has the flag for the Z-axis in the setting at `index`. See also `set_axis_flags()`.


----




Returns `true` if the invert flags has the flag for the Z-axis in the setting at `index`. See also `set_invert_flags()`.


----




Returns `true` if the copy flags has the flag for the position in the setting at `index`. See also `set_copy_flags()`.


----




Returns `true` if the relative option is enabled in the setting at `index`.


----




Returns `true` if the copy flags has the flag for the rotation in the setting at `index`. See also `set_copy_flags()`.


----




Returns `true` if the copy flags has the flag for the scale in the setting at `index`. See also `set_copy_flags()`.


----



|void| **set_additive**\ (\ index\: [int](class_int.md), enabled\: [bool](class_bool.md)\ ) `🔗`

Sets additive option in the setting at `index` to `enabled`. This mainly affects the process of applying transform to the [BoneConstraint3D.set_apply_bone()](class_boneconstraint3d.md).

If sets `enabled` to `true`, the processed transform is added to the pose of the current apply bone.

If sets `enabled` to `false`, the pose of the current apply bone is replaced with the processed transform. However, if set `set_relative()` to `true`, the transform is relative to rest.


----



|void| **set_axis_flags**\ (\ index\: [int](class_int.md), axis_flags\: |bitfield|\[`AxisFlag`\]\ ) `🔗`

Sets the flags to copy axes. If the flag is valid, the axis is copied.


----



|void| **set_axis_x_enabled**\ (\ index\: [int](class_int.md), enabled\: [bool](class_bool.md)\ ) `🔗`

If sets `enabled` to `true`, the X-axis will be copied.


----



|void| **set_axis_x_inverted**\ (\ index\: [int](class_int.md), enabled\: [bool](class_bool.md)\ ) `🔗`

If sets `enabled` to `true`, the X-axis will be inverted.


----



|void| **set_axis_y_enabled**\ (\ index\: [int](class_int.md), enabled\: [bool](class_bool.md)\ ) `🔗`

If sets `enabled` to `true`, the Y-axis will be copied.


----



|void| **set_axis_y_inverted**\ (\ index\: [int](class_int.md), enabled\: [bool](class_bool.md)\ ) `🔗`

If sets `enabled` to `true`, the Y-axis will be inverted.


----



|void| **set_axis_z_enabled**\ (\ index\: [int](class_int.md), enabled\: [bool](class_bool.md)\ ) `🔗`

If sets `enabled` to `true`, the Z-axis will be copied.


----



|void| **set_axis_z_inverted**\ (\ index\: [int](class_int.md), enabled\: [bool](class_bool.md)\ ) `🔗`

If sets `enabled` to `true`, the Z-axis will be inverted.


----



|void| **set_copy_flags**\ (\ index\: [int](class_int.md), copy_flags\: |bitfield|\[`TransformFlag`\]\ ) `🔗`

Sets the flags to process the transform operations. If the flag is valid, the transform operation is processed.

**Note:** If the rotation is valid for only one axis, it respects the roll of the valid axis. If the rotation is valid for two axes, it discards the roll of the invalid axis.


----



|void| **set_copy_position**\ (\ index\: [int](class_int.md), enabled\: [bool](class_bool.md)\ ) `🔗`

If sets `enabled` to `true`, the position will be copied.


----



|void| **set_copy_rotation**\ (\ index\: [int](class_int.md), enabled\: [bool](class_bool.md)\ ) `🔗`

If sets `enabled` to `true`, the rotation will be copied.


----



|void| **set_copy_scale**\ (\ index\: [int](class_int.md), enabled\: [bool](class_bool.md)\ ) `🔗`

If sets `enabled` to `true`, the scale will be copied.


----



|void| **set_invert_flags**\ (\ index\: [int](class_int.md), axis_flags\: |bitfield|\[`AxisFlag`\]\ ) `🔗`

Sets the flags to inverte axes. If the flag is valid, the axis is copied.

**Note:** An inverted scale means an inverse number, not a negative scale. For example, inverting `2.0` means `0.5`.

**Note:** An inverted rotation flips the elements of the quaternion. For example, a two-axis inversion will flip the roll of each axis, and a three-axis inversion will flip the final orientation. However, be aware that flipping only one axis may cause unintended rotation by the unflipped axes, due to the characteristics of the quaternion.


----



|void| **set_relative**\ (\ index\: [int](class_int.md), enabled\: [bool](class_bool.md)\ ) `🔗`

Sets relative option in the setting at `index` to `enabled`.

If sets `enabled` to `true`, the extracted and applying transform is relative to the rest.

If sets `enabled` to `false`, the extracted transform is absolute.

Related: [Mathematics hub](../../Topic%20Hubs/Mathematics.md) · [Library index](../../INDEX.md) · [BoneConstraint3D](class_boneconstraint3d.md) · [SkeletonModifier3D](class_skeletonmodifier3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [int](class_int.md) · [bool](class_bool.md)
