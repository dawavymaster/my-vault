---
title: "Godot 4.7 - XRBodyModifier3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_xrbodymodifier3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_xrbodymodifier3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_xrbodymodifier3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# XRBodyModifier3D


**Experimental:** This class may be changed or removed in future versions.

**Inherits:** [SkeletonModifier3D](class_skeletonmodifier3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A node for driving body meshes from [XRBodyTracker](class_xrbodytracker.md) data.



## Description


This node uses body tracking data from an [XRBodyTracker](class_xrbodytracker.md) to pose the skeleton of a body mesh.

Positioning of the body is performed by creating an [XRNode3D](class_xrnode3d.md) ancestor of the body mesh driven by the same [XRBodyTracker](class_xrbodytracker.md).

The body tracking position-data is scaled by [Skeleton3D.motion_scale](class_skeleton3d.md) when applied to the skeleton, which can be used to adjust the tracked body to match the scale of the body model.



## Tutorials


- [XR documentation index](https://docs.godotengine.org/en/4.7/tutorials/xr/index.html)



## Properties




```text
+-------------------------------------------------------------------+-------------------------------------------------------------------+---------------------------+
| :ref:`StringName<class_StringName>`                               | :ref:`body_tracker<class_XRBodyModifier3D_property_body_tracker>` | ``&"/user/body_tracker"`` |
+-------------------------------------------------------------------+-------------------------------------------------------------------+---------------------------+
| |bitfield|\[:ref:`BodyUpdate<enum_XRBodyModifier3D_BodyUpdate>`\] | :ref:`body_update<class_XRBodyModifier3D_property_body_update>`   | ``7``                     |
+-------------------------------------------------------------------+-------------------------------------------------------------------+---------------------------+
| :ref:`BoneUpdate<enum_XRBodyModifier3D_BoneUpdate>`               | :ref:`bone_update<class_XRBodyModifier3D_property_bone_update>`   | ``0``                     |
+-------------------------------------------------------------------+-------------------------------------------------------------------+---------------------------+
```



----



## Enumerations




flags **BodyUpdate**: `🔗`




The skeleton's upper body joints are updated.




The skeleton's lower body joints are updated.




The skeleton's hand joints are updated.


----



enum **BoneUpdate**: `🔗`




The skeleton's bones are fully updated (both position and rotation) to match the tracked bones.




The skeleton's bones are only rotated to align with the tracked bones, preserving bone length.




Represents the size of the `BoneUpdate` enum.


----



## Property Descriptions






- |void| **set_body_tracker**\ (\ value\: [StringName](class_stringname.md)\ )
- [StringName](class_stringname.md) **get_body_tracker**\ (\ )

The name of the [XRBodyTracker](class_xrbodytracker.md) registered with [XRServer](class_xrserver.md) to obtain the body tracking data from.


----



|bitfield|\[`BodyUpdate`\] **body_update** = `7` `🔗`


- |void| **set_body_update**\ (\ value\: |bitfield|\[`BodyUpdate`\]\ )
- |bitfield|\[`BodyUpdate`\] **get_body_update**\ (\ )

Specifies the body parts to update.


----





- |void| **set_bone_update**\ (\ value\: `BoneUpdate`\ )
- `BoneUpdate` **get_bone_update**\ (\ )

Specifies the type of updates to perform on the bones.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [SkeletonModifier3D](class_skeletonmodifier3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [XRBodyTracker](class_xrbodytracker.md) · [XRNode3D](class_xrnode3d.md) · [Skeleton3D](class_skeleton3d.md) · [StringName](class_stringname.md) · [XRServer](class_xrserver.md)
