---
title: "Godot 4.7 - RetargetModifier3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_retargetmodifier3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_retargetmodifier3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_retargetmodifier3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# RetargetModifier3D


**Inherits:** [SkeletonModifier3D](class_skeletonmodifier3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A modifier to transfer parent skeleton poses (or global poses) to child skeletons in model space with different rests.



## Description


Retrieves the pose (or global pose) relative to the parent Skeleton's rest in model space and transfers it to the child Skeleton.

This modifier rewrites the pose of the child skeleton directly in the parent skeleton's update process. This means that it overwrites the mapped bone pose set in the normal process on the target skeleton. If you want to set the target skeleton bone pose after retargeting, you will need to add a [SkeletonModifier3D](class_skeletonmodifier3d.md) child to the target skeleton and thereby modify the pose.

**Note:** When the `use_global_pose` is enabled, even if it is an unmapped bone, it can cause visual problems because the global pose is applied ignoring the parent bone's pose **if it has mapped bone children**. See also `use_global_pose`.



## Properties




```text
+---------------------------------------------------------------------------+---------------------------------------------------------------------------+-----------+
| |bitfield|\[:ref:`TransformFlag<enum_RetargetModifier3D_TransformFlag>`\] | :ref:`enable<class_RetargetModifier3D_property_enable>`                   | ``7``     |
+---------------------------------------------------------------------------+---------------------------------------------------------------------------+-----------+
| :ref:`SkeletonProfile<class_SkeletonProfile>`                             | :ref:`profile<class_RetargetModifier3D_property_profile>`                 |           |
+---------------------------------------------------------------------------+---------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                                   | :ref:`use_global_pose<class_RetargetModifier3D_property_use_global_pose>` | ``false`` |
+---------------------------------------------------------------------------+---------------------------------------------------------------------------+-----------+
```




## Methods




```text
+-------------------------+----------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`is_position_enabled<class_RetargetModifier3D_method_is_position_enabled>`\ (\ ) |const|                              |
+-------------------------+----------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`is_rotation_enabled<class_RetargetModifier3D_method_is_rotation_enabled>`\ (\ ) |const|                              |
+-------------------------+----------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`is_scale_enabled<class_RetargetModifier3D_method_is_scale_enabled>`\ (\ ) |const|                                    |
+-------------------------+----------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`set_position_enabled<class_RetargetModifier3D_method_set_position_enabled>`\ (\ enabled\: :ref:`bool<class_bool>`\ ) |
+-------------------------+----------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`set_rotation_enabled<class_RetargetModifier3D_method_set_rotation_enabled>`\ (\ enabled\: :ref:`bool<class_bool>`\ ) |
+-------------------------+----------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`set_scale_enabled<class_RetargetModifier3D_method_set_scale_enabled>`\ (\ enabled\: :ref:`bool<class_bool>`\ )       |
+-------------------------+----------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




flags **TransformFlag**: `🔗`




If set, allows to retarget the position.




If set, allows to retarget the rotation.




If set, allows to retarget the scale.




If set, allows to retarget the position/rotation/scale.


----



## Property Descriptions




|bitfield|\[`TransformFlag`\] **enable** = `7` `🔗`


- |void| **set_enable_flags**\ (\ value\: |bitfield|\[`TransformFlag`\]\ )
- |bitfield|\[`TransformFlag`\] **get_enable_flags**\ (\ )

Flags to control the process of the transform elements individually when `use_global_pose` is disabled.


----





- |void| **set_profile**\ (\ value\: [SkeletonProfile](class_skeletonprofile.md)\ )
- [SkeletonProfile](class_skeletonprofile.md) **get_profile**\ (\ )



----





- |void| **set_use_global_pose**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_using_global_pose**\ (\ )

If `false`, in case the target skeleton has fewer bones than the source skeleton, the source bone parent's transform will be ignored.

Instead, it is possible to retarget between models with different body shapes, and position, rotation, and scale can be retargeted separately.

If `true`, retargeting is performed taking into account global pose.

In case the target skeleton has fewer bones than the source skeleton, the source bone parent's transform is taken into account. However, bone length between skeletons must match exactly, if not, the bones will be forced to expand or shrink.

This is useful for using dummy bone with length `0` to match postures when retargeting between models with different number of bones.


----



## Method Descriptions





Returns `true` if `enable` has `TRANSFORM_FLAG_POSITION`.


----




Returns `true` if `enable` has `TRANSFORM_FLAG_ROTATION`.


----




Returns `true` if `enable` has `TRANSFORM_FLAG_SCALE`.


----



|void| **set_position_enabled**\ (\ enabled\: [bool](class_bool.md)\ ) `🔗`

Sets `TRANSFORM_FLAG_POSITION` into `enable`.


----



|void| **set_rotation_enabled**\ (\ enabled\: [bool](class_bool.md)\ ) `🔗`

Sets `TRANSFORM_FLAG_ROTATION` into `enable`.


----



|void| **set_scale_enabled**\ (\ enabled\: [bool](class_bool.md)\ ) `🔗`

Sets `TRANSFORM_FLAG_SCALE` into `enable`.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [SkeletonModifier3D](class_skeletonmodifier3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [SkeletonProfile](class_skeletonprofile.md) · [bool](class_bool.md)
