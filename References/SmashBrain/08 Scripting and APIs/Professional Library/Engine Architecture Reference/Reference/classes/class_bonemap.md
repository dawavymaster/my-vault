---
title: "Godot 4.7 - BoneMap"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "animation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_bonemap.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_bonemap.rst) · [Unmodified local source](../../Source%20Files/classes/class_bonemap.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# BoneMap


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Describes a mapping of bone names for retargeting [Skeleton3D](class_skeleton3d.md) into common names defined by a [SkeletonProfile](class_skeletonprofile.md).



## Description


This class contains a dictionary that uses a list of bone names in [SkeletonProfile](class_skeletonprofile.md) as key names.

By assigning the actual [Skeleton3D](class_skeleton3d.md) bone name as the key value, it maps the [Skeleton3D](class_skeleton3d.md) to the [SkeletonProfile](class_skeletonprofile.md).



## Tutorials


- [Retargeting 3D Skeletons](../tutorials/assets_pipeline/retargeting_3d_skeletons.md)



## Properties




```text
+-----------------------------------------------+------------------------------------------------+
| :ref:`SkeletonProfile<class_SkeletonProfile>` | :ref:`profile<class_BoneMap_property_profile>` |
+-----------------------------------------------+------------------------------------------------+
```




## Methods




```text
+-------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`StringName<class_StringName>` | :ref:`find_profile_bone_name<class_BoneMap_method_find_profile_bone_name>`\ (\ skeleton_bone_name\: :ref:`StringName<class_StringName>`\ ) |const|                                                  |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`StringName<class_StringName>` | :ref:`get_skeleton_bone_name<class_BoneMap_method_get_skeleton_bone_name>`\ (\ profile_bone_name\: :ref:`StringName<class_StringName>`\ ) |const|                                                   |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                              | :ref:`set_skeleton_bone_name<class_BoneMap_method_set_skeleton_bone_name>`\ (\ profile_bone_name\: :ref:`StringName<class_StringName>`, skeleton_bone_name\: :ref:`StringName<class_StringName>`\ ) |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**bone_map_updated**\ (\ ) `🔗`

This signal is emitted when change the key value in the **BoneMap**. This is used to validate mapping and to update **BoneMap** editor.


----



**profile_updated**\ (\ ) `🔗`

This signal is emitted when change the value in profile or change the reference of profile. This is used to update key names in the **BoneMap** and to redraw the **BoneMap** editor.


----



## Property Descriptions






- |void| **set_profile**\ (\ value\: [SkeletonProfile](class_skeletonprofile.md)\ )
- [SkeletonProfile](class_skeletonprofile.md) **get_profile**\ (\ )

A [SkeletonProfile](class_skeletonprofile.md) of the mapping target. Key names in the **BoneMap** are synchronized with it.


----



## Method Descriptions





Returns a profile bone name having `skeleton_bone_name`. If not found, an empty [StringName](class_stringname.md) will be returned.

In the retargeting process, the returned bone name is the bone name of the target skeleton.


----




Returns a skeleton bone name is mapped to `profile_bone_name`.

In the retargeting process, the returned bone name is the bone name of the source skeleton.


----



|void| **set_skeleton_bone_name**\ (\ profile_bone_name\: [StringName](class_stringname.md), skeleton_bone_name\: [StringName](class_stringname.md)\ ) `🔗`

Maps a skeleton bone name to `profile_bone_name`.

In the retargeting process, the setting bone name is the bone name of the source skeleton.

Related: [Animation hub](../../Topic%20Hubs/Animation.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Skeleton3D](class_skeleton3d.md) · [SkeletonProfile](class_skeletonprofile.md) · [StringName](class_stringname.md) · [Retargeting 3D Skeletons](../tutorials/assets_pipeline/retargeting_3d_skeletons.md)
