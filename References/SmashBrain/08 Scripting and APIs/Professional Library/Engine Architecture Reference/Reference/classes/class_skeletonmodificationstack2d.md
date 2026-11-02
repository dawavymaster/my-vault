---
title: "Godot 4.7 - SkeletonModificationStack2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "animation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_skeletonmodificationstack2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_skeletonmodificationstack2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_skeletonmodificationstack2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# SkeletonModificationStack2D


**Experimental:** This class may be changed or removed in future versions.

**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A resource that holds a stack of [SkeletonModification2D](class_skeletonmodification2d.md)\ s.



## Description


This resource is used by the Skeleton and holds a stack of [SkeletonModification2D](class_skeletonmodification2d.md)\ s.

This controls the order of the modifications and how they are applied. Modification order is especially important for full-body IK setups, as you need to execute the modifications in the correct order to get the desired results. For example, you want to execute a modification on the spine *before* the arms on a humanoid skeleton.

This resource also controls how strongly all of the modifications are applied to the [Skeleton2D](class_skeleton2d.md).



## Properties




```text
+---------------------------+------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`enabled<class_SkeletonModificationStack2D_property_enabled>`                       | ``false`` |
+---------------------------+------------------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`     | :ref:`modification_count<class_SkeletonModificationStack2D_property_modification_count>` | ``0``     |
+---------------------------+------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`strength<class_SkeletonModificationStack2D_property_strength>`                     | ``1.0``   |
+---------------------------+------------------------------------------------------------------------------------------+-----------+
```




## Methods




```text
+-------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`add_modification<class_SkeletonModificationStack2D_method_add_modification>`\ (\ modification\: :ref:`SkeletonModification2D<class_SkeletonModification2D>`\ )                                  |
+-------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`delete_modification<class_SkeletonModificationStack2D_method_delete_modification>`\ (\ mod_idx\: :ref:`int<class_int>`\ )                                                                       |
+-------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`enable_all_modifications<class_SkeletonModificationStack2D_method_enable_all_modifications>`\ (\ enabled\: :ref:`bool<class_bool>`\ )                                                           |
+-------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`execute<class_SkeletonModificationStack2D_method_execute>`\ (\ delta\: :ref:`float<class_float>`, execution_mode\: :ref:`int<class_int>`\ )                                                     |
+-------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                     | :ref:`get_is_setup<class_SkeletonModificationStack2D_method_get_is_setup>`\ (\ ) |const|                                                                                                              |
+-------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`SkeletonModification2D<class_SkeletonModification2D>` | :ref:`get_modification<class_SkeletonModificationStack2D_method_get_modification>`\ (\ mod_idx\: :ref:`int<class_int>`\ ) |const|                                                                     |
+-------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Skeleton2D<class_Skeleton2D>`                         | :ref:`get_skeleton<class_SkeletonModificationStack2D_method_get_skeleton>`\ (\ ) |const|                                                                                                              |
+-------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_modification<class_SkeletonModificationStack2D_method_set_modification>`\ (\ mod_idx\: :ref:`int<class_int>`, modification\: :ref:`SkeletonModification2D<class_SkeletonModification2D>`\ ) |
+-------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`setup<class_SkeletonModificationStack2D_method_setup>`\ (\ )                                                                                                                                    |
+-------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_enabled**\ (\ )

If `true`, the modification's in the stack will be called. This is handled automatically through the [Skeleton2D](class_skeleton2d.md) node.


----





- |void| **set_modification_count**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_modification_count**\ (\ )

The number of modifications in the stack.


----





- |void| **set_strength**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_strength**\ (\ )

The interpolation strength of the modifications in stack. A value of `0` will make it where the modifications are not applied, a strength of `0.5` will be half applied, and a strength of `1` will allow the modifications to be fully applied and override the [Skeleton2D](class_skeleton2d.md) [Bone2D](class_bone2d.md) poses.


----



## Method Descriptions




|void| **add_modification**\ (\ modification\: [SkeletonModification2D](class_skeletonmodification2d.md)\ ) `🔗`

Adds the passed-in [SkeletonModification2D](class_skeletonmodification2d.md) to the stack.


----



|void| **delete_modification**\ (\ mod_idx\: [int](class_int.md)\ ) `🔗`

Deletes the [SkeletonModification2D](class_skeletonmodification2d.md) at the index position `mod_idx`, if it exists.


----



|void| **enable_all_modifications**\ (\ enabled\: [bool](class_bool.md)\ ) `🔗`

Enables all [SkeletonModification2D](class_skeletonmodification2d.md)\ s in the stack.


----



|void| **execute**\ (\ delta\: [float](class_float.md), execution_mode\: [int](class_int.md)\ ) `🔗`

Executes all of the [SkeletonModification2D](class_skeletonmodification2d.md)\ s in the stack that use the same execution mode as the passed-in `execution_mode`, starting from index `0` to `modification_count`.

**Note:** The order of the modifications can matter depending on the modifications. For example, modifications on a spine should operate before modifications on the arms in order to get proper results.


----




Returns a boolean that indicates whether the modification stack is setup and can execute.


----




Returns the [SkeletonModification2D](class_skeletonmodification2d.md) at the passed-in index, `mod_idx`.


----




Returns the [Skeleton2D](class_skeleton2d.md) node that the SkeletonModificationStack2D is bound to.


----



|void| **set_modification**\ (\ mod_idx\: [int](class_int.md), modification\: [SkeletonModification2D](class_skeletonmodification2d.md)\ ) `🔗`

Sets the modification at `mod_idx` to the passed-in modification, `modification`.


----



|void| **setup**\ (\ ) `🔗`

Sets up the modification stack so it can execute. This function should be called by [Skeleton2D](class_skeleton2d.md) and shouldn't be manually called unless you know what you are doing.

Related: [Animation hub](../../Topic%20Hubs/Animation.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [SkeletonModification2D](class_skeletonmodification2d.md) · [Skeleton2D](class_skeleton2d.md) · [bool](class_bool.md) · [int](class_int.md) · [float](class_float.md) · [Bone2D](class_bone2d.md)
