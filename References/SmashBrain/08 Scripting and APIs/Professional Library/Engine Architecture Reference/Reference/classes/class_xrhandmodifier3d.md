---
title: "Godot 4.7 - XRHandModifier3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_xrhandmodifier3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_xrhandmodifier3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_xrhandmodifier3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# XRHandModifier3D


**Inherits:** [SkeletonModifier3D](class_skeletonmodifier3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A node for driving hand meshes from [XRHandTracker](class_xrhandtracker.md) data.



## Description


This node uses hand tracking data from an [XRHandTracker](class_xrhandtracker.md) to pose the skeleton of a hand mesh.

Positioning of hands is performed by creating an [XRNode3D](class_xrnode3d.md) ancestor of the hand mesh driven by the same [XRHandTracker](class_xrhandtracker.md).

The hand tracking position-data is scaled by [Skeleton3D.motion_scale](class_skeleton3d.md) when applied to the skeleton, which can be used to adjust the tracked hand to match the scale of the hand model.



## Tutorials


- [XR documentation index](https://docs.godotengine.org/en/4.7/tutorials/xr/index.html)



## Properties




```text
+-----------------------------------------------------+-------------------------------------------------------------------+--------------------------------+
| :ref:`BoneUpdate<enum_XRHandModifier3D_BoneUpdate>` | :ref:`bone_update<class_XRHandModifier3D_property_bone_update>`   | ``0``                          |
+-----------------------------------------------------+-------------------------------------------------------------------+--------------------------------+
| :ref:`StringName<class_StringName>`                 | :ref:`hand_tracker<class_XRHandModifier3D_property_hand_tracker>` | ``&"/user/hand_tracker/left"`` |
+-----------------------------------------------------+-------------------------------------------------------------------+--------------------------------+
```



----



## Enumerations




enum **BoneUpdate**: `🔗`




The skeleton's bones are fully updated (both position and rotation) to match the tracked bones.




The skeleton's bones are only rotated to align with the tracked bones, preserving bone length.




Represents the size of the `BoneUpdate` enum.


----



## Property Descriptions






- |void| **set_bone_update**\ (\ value\: `BoneUpdate`\ )
- `BoneUpdate` **get_bone_update**\ (\ )

Specifies the type of updates to perform on the bones.


----





- |void| **set_hand_tracker**\ (\ value\: [StringName](class_stringname.md)\ )
- [StringName](class_stringname.md) **get_hand_tracker**\ (\ )

The name of the [XRHandTracker](class_xrhandtracker.md) registered with [XRServer](class_xrserver.md) to obtain the hand tracking data from.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [SkeletonModifier3D](class_skeletonmodifier3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [XRHandTracker](class_xrhandtracker.md) · [XRNode3D](class_xrnode3d.md) · [Skeleton3D](class_skeleton3d.md) · [StringName](class_stringname.md) · [XRServer](class_xrserver.md)
