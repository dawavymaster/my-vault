---
title: "Godot 4.7 - SplineIK3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "animation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_splineik3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_splineik3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_splineik3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# SplineIK3D


**Inherits:** [ChainIK3D](class_chainik3d.md) **<** [IKModifier3D](https://docs.godotengine.org/en/4.7/classes/class_ikmodifier3d.html) **<** [SkeletonModifier3D](class_skeletonmodifier3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A [SkeletonModifier3D](class_skeletonmodifier3d.md) for aligning bones along a [Path3D](https://docs.godotengine.org/en/4.7/classes/class_path3d.html).



## Description


A [SkeletonModifier3D](class_skeletonmodifier3d.md) for aligning bones along a [Path3D](https://docs.godotengine.org/en/4.7/classes/class_path3d.html). The smoothness of the fitting depends on the [Curve3D.bake_interval](class_curve3d.md).

If you want the [Path3D](https://docs.godotengine.org/en/4.7/classes/class_path3d.html) to attach to a specific bone, it is recommended to place a [ModifierBoneTarget3D](https://docs.godotengine.org/en/4.7/classes/class_modifierbonetarget3d.html) before the **SplineIK3D** in the [SkeletonModifier3D](class_skeletonmodifier3d.md) list (children of the [Skeleton3D](class_skeleton3d.md)), and then place a [Path3D](https://docs.godotengine.org/en/4.7/classes/class_path3d.html) as the [ModifierBoneTarget3D](https://docs.godotengine.org/en/4.7/classes/class_modifierbonetarget3d.html)'s child.

Bone twist is determined based on the [Curve3D.get_point_tilt()](class_curve3d.md).

If the root bone joint and the start point of the [Curve3D](class_curve3d.md) are separated, it assumes that there is a linear line segment between them. This means that the vector pointing toward the start point of the [Curve3D](class_curve3d.md) takes precedence over the shortest intersection point along the [Curve3D](class_curve3d.md).

If the end bone joint exceeds the path length, it is bent as close as possible to the end point of the [Curve3D](class_curve3d.md).

**Note:** All the methods in this class take an `index` parameter. This parameter specifies which setting list entry to return if the IK has multiple entries (e.g. `settings/<index>/root_bone_name`).



## Properties




```text
+-----------------------+---------------------------------------------------------------+-------+
| :ref:`int<class_int>` | :ref:`setting_count<class_SplineIK3D_property_setting_count>` | ``0`` |
+-----------------------+---------------------------------------------------------------+-------+
```




## Methods




```text
+---------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`NodePath<class_NodePath>` | :ref:`get_path_3d<class_SplineIK3D_method_get_path_3d>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                      |
+---------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`           | :ref:`get_tilt_fade_in<class_SplineIK3D_method_get_tilt_fade_in>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                            |
+---------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`           | :ref:`get_tilt_fade_out<class_SplineIK3D_method_get_tilt_fade_out>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                          |
+---------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`         | :ref:`is_tilt_enabled<class_SplineIK3D_method_is_tilt_enabled>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                              |
+---------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                          | :ref:`set_path_3d<class_SplineIK3D_method_set_path_3d>`\ (\ index\: :ref:`int<class_int>`, path_3d\: :ref:`NodePath<class_NodePath>`\ )   |
+---------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                          | :ref:`set_tilt_enabled<class_SplineIK3D_method_set_tilt_enabled>`\ (\ index\: :ref:`int<class_int>`, enabled\: :ref:`bool<class_bool>`\ ) |
+---------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                          | :ref:`set_tilt_fade_in<class_SplineIK3D_method_set_tilt_fade_in>`\ (\ index\: :ref:`int<class_int>`, size\: :ref:`int<class_int>`\ )      |
+---------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                          | :ref:`set_tilt_fade_out<class_SplineIK3D_method_set_tilt_fade_out>`\ (\ index\: :ref:`int<class_int>`, size\: :ref:`int<class_int>`\ )    |
+---------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_setting_count**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_setting_count**\ (\ )

The number of settings.


----



## Method Descriptions





Returns the node path of the [Path3D](https://docs.godotengine.org/en/4.7/classes/class_path3d.html) which is describing the path.


----




Returns the tilt interpolation method used between the root bone and the start point of the [Curve3D](class_curve3d.md) when they are apart. See also `set_tilt_fade_in()`.


----




Returns the tilt interpolation method used between the end bone and the end point of the [Curve3D](class_curve3d.md) when they are apart. See also `set_tilt_fade_out()`.


----




Returns if the tilt property of the [Curve3D](class_curve3d.md) affects the bone twist.


----



|void| **set_path_3d**\ (\ index\: [int](class_int.md), path_3d\: [NodePath](class_nodepath.md)\ ) `🔗`

Sets the node path of the [Path3D](https://docs.godotengine.org/en/4.7/classes/class_path3d.html) which is describing the path.


----



|void| **set_tilt_enabled**\ (\ index\: [int](class_int.md), enabled\: [bool](class_bool.md)\ ) `🔗`

Sets if the tilt property of the [Curve3D](class_curve3d.md) should affect the bone twist.


----



|void| **set_tilt_fade_in**\ (\ index\: [int](class_int.md), size\: [int](class_int.md)\ ) `🔗`

If `size` is greater than `0`, the tilt is interpolated between `size` start bones from the start point of the [Curve3D](class_curve3d.md) when they are apart.

If `size` is equal `0`, the tilts between the root bone head and the start point of the [Curve3D](class_curve3d.md) are unified with a tilt of the start point of the [Curve3D](class_curve3d.md).

If `size` is less than `0`, the tilts between the root bone and the start point of the [Curve3D](class_curve3d.md) are `0.0`.


----



|void| **set_tilt_fade_out**\ (\ index\: [int](class_int.md), size\: [int](class_int.md)\ ) `🔗`

If `size` is greater than `0`, the tilt is interpolated between `size` end bones from the end point of the [Curve3D](class_curve3d.md) when they are apart.

If `size` is equal `0`, the tilts between the end bone tail and the end point of the [Curve3D](class_curve3d.md) are unified with a tilt of the end point of the [Curve3D](class_curve3d.md).

If `size` is less than `0`, the tilts between the end bone and the end point of the [Curve3D](class_curve3d.md) are `0.0`.

Related: [Animation hub](../../Topic%20Hubs/Animation.md) · [Library index](../../INDEX.md) · [ChainIK3D](class_chainik3d.md) · [SkeletonModifier3D](class_skeletonmodifier3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [Curve3D](class_curve3d.md) · [Skeleton3D](class_skeleton3d.md) · [int](class_int.md) · [NodePath](class_nodepath.md) · [bool](class_bool.md)
