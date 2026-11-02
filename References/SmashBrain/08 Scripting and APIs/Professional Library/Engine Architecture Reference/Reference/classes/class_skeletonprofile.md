---
title: "Godot 4.7 - SkeletonProfile"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "animation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_skeletonprofile.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_skeletonprofile.rst) · [Unmodified local source](../../Source%20Files/classes/class_skeletonprofile.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# SkeletonProfile


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [SkeletonProfileHumanoid](https://docs.godotengine.org/en/4.7/classes/class_skeletonprofilehumanoid.html)

Base class for a profile of a virtual skeleton used as a target for retargeting.



## Description


This resource is used in [EditorScenePostImport](class_editorscenepostimport.md). Some parameters are referring to bones in [Skeleton3D](class_skeleton3d.md), [Skin](class_skin.md), [Animation](class_animation.md), and some other nodes are rewritten based on the parameters of **SkeletonProfile**.

**Note:** These parameters need to be set only when creating a custom profile. In [SkeletonProfileHumanoid](https://docs.godotengine.org/en/4.7/classes/class_skeletonprofilehumanoid.html), they are defined internally as read-only values.



## Tutorials


- [Retargeting 3D Skeletons](../tutorials/assets_pipeline/retargeting_3d_skeletons.md)



## Properties




```text
+-------------------------------------+------------------------------------------------------------------------+---------+
| :ref:`int<class_int>`               | :ref:`bone_size<class_SkeletonProfile_property_bone_size>`             | ``0``   |
+-------------------------------------+------------------------------------------------------------------------+---------+
| :ref:`int<class_int>`               | :ref:`group_size<class_SkeletonProfile_property_group_size>`           | ``0``   |
+-------------------------------------+------------------------------------------------------------------------+---------+
| :ref:`StringName<class_StringName>` | :ref:`root_bone<class_SkeletonProfile_property_root_bone>`             | ``&""`` |
+-------------------------------------+------------------------------------------------------------------------+---------+
| :ref:`StringName<class_StringName>` | :ref:`scale_base_bone<class_SkeletonProfile_property_scale_base_bone>` | ``&""`` |
+-------------------------------------+------------------------------------------------------------------------+---------+
```




## Methods




```text
+----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                    | :ref:`find_bone<class_SkeletonProfile_method_find_bone>`\ (\ bone_name\: :ref:`StringName<class_StringName>`\ ) |const|                                                                       |
+----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`StringName<class_StringName>`                      | :ref:`get_bone_name<class_SkeletonProfile_method_get_bone_name>`\ (\ bone_idx\: :ref:`int<class_int>`\ ) |const|                                                                              |
+----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`StringName<class_StringName>`                      | :ref:`get_bone_parent<class_SkeletonProfile_method_get_bone_parent>`\ (\ bone_idx\: :ref:`int<class_int>`\ ) |const|                                                                          |
+----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`StringName<class_StringName>`                      | :ref:`get_bone_tail<class_SkeletonProfile_method_get_bone_tail>`\ (\ bone_idx\: :ref:`int<class_int>`\ ) |const|                                                                              |
+----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`StringName<class_StringName>`                      | :ref:`get_group<class_SkeletonProfile_method_get_group>`\ (\ bone_idx\: :ref:`int<class_int>`\ ) |const|                                                                                      |
+----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`StringName<class_StringName>`                      | :ref:`get_group_name<class_SkeletonProfile_method_get_group_name>`\ (\ group_idx\: :ref:`int<class_int>`\ ) |const|                                                                           |
+----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`                            | :ref:`get_handle_offset<class_SkeletonProfile_method_get_handle_offset>`\ (\ bone_idx\: :ref:`int<class_int>`\ ) |const|                                                                      |
+----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>`                    | :ref:`get_reference_pose<class_SkeletonProfile_method_get_reference_pose>`\ (\ bone_idx\: :ref:`int<class_int>`\ ) |const|                                                                    |
+----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`TailDirection<enum_SkeletonProfile_TailDirection>` | :ref:`get_tail_direction<class_SkeletonProfile_method_get_tail_direction>`\ (\ bone_idx\: :ref:`int<class_int>`\ ) |const|                                                                    |
+----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>`                        | :ref:`get_texture<class_SkeletonProfile_method_get_texture>`\ (\ group_idx\: :ref:`int<class_int>`\ ) |const|                                                                                 |
+----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                  | :ref:`is_required<class_SkeletonProfile_method_is_required>`\ (\ bone_idx\: :ref:`int<class_int>`\ ) |const|                                                                                  |
+----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                   | :ref:`set_bone_name<class_SkeletonProfile_method_set_bone_name>`\ (\ bone_idx\: :ref:`int<class_int>`, bone_name\: :ref:`StringName<class_StringName>`\ )                                     |
+----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                   | :ref:`set_bone_parent<class_SkeletonProfile_method_set_bone_parent>`\ (\ bone_idx\: :ref:`int<class_int>`, bone_parent\: :ref:`StringName<class_StringName>`\ )                               |
+----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                   | :ref:`set_bone_tail<class_SkeletonProfile_method_set_bone_tail>`\ (\ bone_idx\: :ref:`int<class_int>`, bone_tail\: :ref:`StringName<class_StringName>`\ )                                     |
+----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                   | :ref:`set_group<class_SkeletonProfile_method_set_group>`\ (\ bone_idx\: :ref:`int<class_int>`, group\: :ref:`StringName<class_StringName>`\ )                                                 |
+----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                   | :ref:`set_group_name<class_SkeletonProfile_method_set_group_name>`\ (\ group_idx\: :ref:`int<class_int>`, group_name\: :ref:`StringName<class_StringName>`\ )                                 |
+----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                   | :ref:`set_handle_offset<class_SkeletonProfile_method_set_handle_offset>`\ (\ bone_idx\: :ref:`int<class_int>`, handle_offset\: :ref:`Vector2<class_Vector2>`\ )                               |
+----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                   | :ref:`set_reference_pose<class_SkeletonProfile_method_set_reference_pose>`\ (\ bone_idx\: :ref:`int<class_int>`, bone_name\: :ref:`Transform3D<class_Transform3D>`\ )                         |
+----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                   | :ref:`set_required<class_SkeletonProfile_method_set_required>`\ (\ bone_idx\: :ref:`int<class_int>`, required\: :ref:`bool<class_bool>`\ )                                                    |
+----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                   | :ref:`set_tail_direction<class_SkeletonProfile_method_set_tail_direction>`\ (\ bone_idx\: :ref:`int<class_int>`, tail_direction\: :ref:`TailDirection<enum_SkeletonProfile_TailDirection>`\ ) |
+----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                   | :ref:`set_texture<class_SkeletonProfile_method_set_texture>`\ (\ group_idx\: :ref:`int<class_int>`, texture\: :ref:`Texture2D<class_Texture2D>`\ )                                            |
+----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**profile_updated**\ (\ ) `🔗`

This signal is emitted when change the value in profile. This is used to update key name in the [BoneMap](class_bonemap.md) and to redraw the [BoneMap](class_bonemap.md) editor.

**Note:** This signal is not connected directly to editor to simplify the reference, instead it is passed on to editor through the [BoneMap](class_bonemap.md).


----



## Enumerations




enum **TailDirection**: `🔗`




Direction to the average coordinates of bone children.




Direction to the coordinates of specified bone child.




Direction is not calculated.


----



## Property Descriptions






- |void| **set_bone_size**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_bone_size**\ (\ )

The amount of bones in retargeting section's [BoneMap](class_bonemap.md) editor. For example, [SkeletonProfileHumanoid](https://docs.godotengine.org/en/4.7/classes/class_skeletonprofilehumanoid.html) has 56 bones.

The size of elements in [BoneMap](class_bonemap.md) updates when changing this property in it's assigned **SkeletonProfile**.


----





- |void| **set_group_size**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_group_size**\ (\ )

The amount of groups of bones in retargeting section's [BoneMap](class_bonemap.md) editor. For example, [SkeletonProfileHumanoid](https://docs.godotengine.org/en/4.7/classes/class_skeletonprofilehumanoid.html) has 4 groups.

This property exists to separate the bone list into several sections in the editor.


----





- |void| **set_root_bone**\ (\ value\: [StringName](class_stringname.md)\ )
- [StringName](class_stringname.md) **get_root_bone**\ (\ )

A bone name that will be used as the root bone in [AnimationTree](class_animationtree.md). This should be the bone of the parent of hips that exists at the world origin.


----





- |void| **set_scale_base_bone**\ (\ value\: [StringName](class_stringname.md)\ )
- [StringName](class_stringname.md) **get_scale_base_bone**\ (\ )

A bone name which will use model's height as the coefficient for normalization. For example, [SkeletonProfileHumanoid](https://docs.godotengine.org/en/4.7/classes/class_skeletonprofilehumanoid.html) defines it as `Hips`.


----



## Method Descriptions





Returns the bone index that matches `bone_name` as its name.


----




Returns the name of the bone at `bone_idx` that will be the key name in the [BoneMap](class_bonemap.md).

In the retargeting process, the returned bone name is the bone name of the target skeleton.


----




Returns the name of the bone which is the parent to the bone at `bone_idx`. The result is empty if the bone has no parent.


----




Returns the name of the bone which is the tail of the bone at `bone_idx`.


----




Returns the group of the bone at `bone_idx`.


----




Returns the name of the group at `group_idx` that will be the drawing group in the [BoneMap](class_bonemap.md) editor.


----




Returns the offset of the bone at `bone_idx` that will be the button position in the [BoneMap](class_bonemap.md) editor.

This is the offset with origin at the top left corner of the square.


----




Returns the reference pose transform for bone `bone_idx`.


----




Returns the tail direction of the bone at `bone_idx`.


----




Returns the texture of the group at `group_idx` that will be the drawing group background image in the [BoneMap](class_bonemap.md) editor.


----




Returns whether the bone at `bone_idx` is required for retargeting.

This value is used by the bone map editor. If this method returns `true`, and no bone is assigned, the handle color will be red on the bone map editor.


----



|void| **set_bone_name**\ (\ bone_idx\: [int](class_int.md), bone_name\: [StringName](class_stringname.md)\ ) `🔗`

Sets the name of the bone at `bone_idx` that will be the key name in the [BoneMap](class_bonemap.md).

In the retargeting process, the setting bone name is the bone name of the target skeleton.


----



|void| **set_bone_parent**\ (\ bone_idx\: [int](class_int.md), bone_parent\: [StringName](class_stringname.md)\ ) `🔗`

Sets the bone with name `bone_parent` as the parent of the bone at `bone_idx`. If an empty string is passed, then the bone has no parent.


----



|void| **set_bone_tail**\ (\ bone_idx\: [int](class_int.md), bone_tail\: [StringName](class_stringname.md)\ ) `🔗`

Sets the bone with name `bone_tail` as the tail of the bone at `bone_idx`.


----



|void| **set_group**\ (\ bone_idx\: [int](class_int.md), group\: [StringName](class_stringname.md)\ ) `🔗`

Sets the group of the bone at `bone_idx`.


----



|void| **set_group_name**\ (\ group_idx\: [int](class_int.md), group_name\: [StringName](class_stringname.md)\ ) `🔗`

Sets the name of the group at `group_idx` that will be the drawing group in the [BoneMap](class_bonemap.md) editor.


----



|void| **set_handle_offset**\ (\ bone_idx\: [int](class_int.md), handle_offset\: [Vector2](class_vector2.md)\ ) `🔗`

Sets the offset of the bone at `bone_idx` that will be the button position in the [BoneMap](class_bonemap.md) editor.

This is the offset with origin at the top left corner of the square.


----



|void| **set_reference_pose**\ (\ bone_idx\: [int](class_int.md), bone_name\: [Transform3D](class_transform3d.md)\ ) `🔗`

Sets the reference pose transform for bone `bone_idx`.


----



|void| **set_required**\ (\ bone_idx\: [int](class_int.md), required\: [bool](class_bool.md)\ ) `🔗`

Sets the required status for bone `bone_idx` to `required`.


----



|void| **set_tail_direction**\ (\ bone_idx\: [int](class_int.md), tail_direction\: `TailDirection`\ ) `🔗`

Sets the tail direction of the bone at `bone_idx`.

**Note:** This only specifies the method of calculation. The actual coordinates required should be stored in an external skeleton, so the calculation itself needs to be done externally.


----



|void| **set_texture**\ (\ group_idx\: [int](class_int.md), texture\: [Texture2D](class_texture2d.md)\ ) `🔗`

Sets the texture of the group at `group_idx` that will be the drawing group background image in the [BoneMap](class_bonemap.md) editor.

Related: [Animation hub](../../Topic%20Hubs/Animation.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [EditorScenePostImport](class_editorscenepostimport.md) · [Skeleton3D](class_skeleton3d.md) · [Skin](class_skin.md) · [Animation](class_animation.md) · [int](class_int.md) · [StringName](class_stringname.md) · [Vector2](class_vector2.md) · [Transform3D](class_transform3d.md) · [Texture2D](class_texture2d.md) · [bool](class_bool.md) · [BoneMap](class_bonemap.md) · [AnimationTree](class_animationtree.md) · [Retargeting 3D Skeletons](../tutorials/assets_pipeline/retargeting_3d_skeletons.md)
