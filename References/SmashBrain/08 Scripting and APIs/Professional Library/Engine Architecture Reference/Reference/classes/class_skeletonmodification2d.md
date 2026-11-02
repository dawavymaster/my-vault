---
title: "Godot 4.7 - SkeletonModification2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "animation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_skeletonmodification2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_skeletonmodification2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_skeletonmodification2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# SkeletonModification2D


**Experimental:** This class may be changed or removed in future versions.

**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [SkeletonModification2DCCDIK](class_skeletonmodification2dccdik.md), [SkeletonModification2DFABRIK](class_skeletonmodification2dfabrik.md), [SkeletonModification2DJiggle](class_skeletonmodification2djiggle.md), [SkeletonModification2DLookAt](class_skeletonmodification2dlookat.md), [SkeletonModification2DPhysicalBones](class_skeletonmodification2dphysicalbones.md), [SkeletonModification2DStackHolder](https://docs.godotengine.org/en/4.7/classes/class_skeletonmodification2dstackholder.html), [SkeletonModification2DTwoBoneIK](class_skeletonmodification2dtwoboneik.md)

Base class for resources that operate on [Bone2D](class_bone2d.md)\ s in a [Skeleton2D](class_skeleton2d.md).



## Description


This resource provides an interface that can be expanded so code that operates on [Bone2D](class_bone2d.md) nodes in a [Skeleton2D](class_skeleton2d.md) can be mixed and matched together to create complex interactions.

This is used to provide Godot with a flexible and powerful Inverse Kinematics solution that can be adapted for many different uses.



## Properties




```text
+-------------------------+-----------------------------------------------------------------------------+----------+
| :ref:`bool<class_bool>` | :ref:`enabled<class_SkeletonModification2D_property_enabled>`               | ``true`` |
+-------------------------+-----------------------------------------------------------------------------+----------+
| :ref:`int<class_int>`   | :ref:`execution_mode<class_SkeletonModification2D_property_execution_mode>` | ``0``    |
+-------------------------+-----------------------------------------------------------------------------+----------+
```




## Methods




```text
+-----------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                | :ref:`_draw_editor_gizmo<class_SkeletonModification2D_private_method__draw_editor_gizmo>`\ (\ ) |virtual|                                                                                                        |
+-----------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                | :ref:`_execute<class_SkeletonModification2D_private_method__execute>`\ (\ delta\: :ref:`float<class_float>`\ ) |virtual|                                                                                         |
+-----------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                | :ref:`_setup_modification<class_SkeletonModification2D_private_method__setup_modification>`\ (\ modification_stack\: :ref:`SkeletonModificationStack2D<class_SkeletonModificationStack2D>`\ ) |virtual|          |
+-----------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                             | :ref:`clamp_angle<class_SkeletonModification2D_method_clamp_angle>`\ (\ angle\: :ref:`float<class_float>`, min\: :ref:`float<class_float>`, max\: :ref:`float<class_float>`, invert\: :ref:`bool<class_bool>`\ ) |
+-----------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                               | :ref:`get_editor_draw_gizmo<class_SkeletonModification2D_method_get_editor_draw_gizmo>`\ (\ ) |const|                                                                                                            |
+-----------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                               | :ref:`get_is_setup<class_SkeletonModification2D_method_get_is_setup>`\ (\ ) |const|                                                                                                                              |
+-----------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`SkeletonModificationStack2D<class_SkeletonModificationStack2D>` | :ref:`get_modification_stack<class_SkeletonModification2D_method_get_modification_stack>`\ (\ )                                                                                                                  |
+-----------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                | :ref:`set_editor_draw_gizmo<class_SkeletonModification2D_method_set_editor_draw_gizmo>`\ (\ draw_gizmo\: :ref:`bool<class_bool>`\ )                                                                              |
+-----------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                | :ref:`set_is_setup<class_SkeletonModification2D_method_set_is_setup>`\ (\ is_setup\: :ref:`bool<class_bool>`\ )                                                                                                  |
+-----------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_enabled**\ (\ )

If `true`, the modification's `_execute()` function will be called by the [SkeletonModificationStack2D](class_skeletonmodificationstack2d.md).


----





- |void| **set_execution_mode**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_execution_mode**\ (\ )

The execution mode for the modification. This tells the modification stack when to execute the modification. Some modifications have settings that are only available in certain execution modes.


----



## Method Descriptions




|void| **_draw_editor_gizmo**\ (\ ) |virtual| `🔗`

Used for drawing **editor-only** modification gizmos. This function will only be called in the Godot editor and can be overridden to draw custom gizmos.

**Note:** You will need to use the Skeleton2D from [SkeletonModificationStack2D.get_skeleton()](class_skeletonmodificationstack2d.md) and it's draw functions, as the **SkeletonModification2D** resource cannot draw on its own.


----



|void| **_execute**\ (\ delta\: [float](class_float.md)\ ) |virtual| `🔗`

Executes the given modification. This is where the modification performs whatever function it is designed to do.


----



|void| **_setup_modification**\ (\ modification_stack\: [SkeletonModificationStack2D](class_skeletonmodificationstack2d.md)\ ) |virtual| `🔗`

Called when the modification is setup. This is where the modification performs initialization.


----




Takes an angle and clamps it so it is within the passed-in `min` and `max` range. `invert` will inversely clamp the angle, clamping it to the range outside of the given bounds.


----




Returns whether this modification will call `_draw_editor_gizmo()` in the Godot editor to draw modification-specific gizmos.


----




Returns whether this modification has been successfully setup or not.


----




Returns the [SkeletonModificationStack2D](class_skeletonmodificationstack2d.md) that this modification is bound to. Through the modification stack, you can access the Skeleton2D the modification is operating on.


----



|void| **set_editor_draw_gizmo**\ (\ draw_gizmo\: [bool](class_bool.md)\ ) `🔗`

Sets whether this modification will call `_draw_editor_gizmo()` in the Godot editor to draw modification-specific gizmos.


----



|void| **set_is_setup**\ (\ is_setup\: [bool](class_bool.md)\ ) `🔗`

Manually allows you to set the setup state of the modification. This function should only rarely be used, as the [SkeletonModificationStack2D](class_skeletonmodificationstack2d.md) the modification is bound to should handle setting the modification up.

Related: [Animation hub](../../Topic%20Hubs/Animation.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [SkeletonModification2DCCDIK](class_skeletonmodification2dccdik.md) · [SkeletonModification2DFABRIK](class_skeletonmodification2dfabrik.md) · [SkeletonModification2DJiggle](class_skeletonmodification2djiggle.md) · [SkeletonModification2DLookAt](class_skeletonmodification2dlookat.md) · [SkeletonModification2DPhysicalBones](class_skeletonmodification2dphysicalbones.md) · [SkeletonModification2DTwoBoneIK](class_skeletonmodification2dtwoboneik.md) · [Bone2D](class_bone2d.md) · [Skeleton2D](class_skeleton2d.md) · [bool](class_bool.md) · [int](class_int.md) · [float](class_float.md) · [SkeletonModificationStack2D](class_skeletonmodificationstack2d.md)
