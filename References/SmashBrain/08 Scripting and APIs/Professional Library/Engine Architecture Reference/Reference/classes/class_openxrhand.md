---
title: "Godot 4.7 - OpenXRHand"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_openxrhand.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_openxrhand.rst) · [Unmodified local source](../../Source%20Files/classes/class_openxrhand.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# OpenXRHand


**Deprecated:** Use [XRHandModifier3D](class_xrhandmodifier3d.md) instead.

**Inherits:** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

Node supporting hand and finger tracking in OpenXR.



## Description


This node enables OpenXR's hand tracking functionality. The node should be a child node of an [XROrigin3D](class_xrorigin3d.md) node, tracking will update its position to the player's tracked hand Palm joint location (the center of the middle finger's metacarpal bone). This node also updates the skeleton of a properly skinned hand or avatar model.

If the skeleton is a hand (one of the hand bones is the root node of the skeleton), then the skeleton will be placed relative to the hand palm location and the hand mesh and skeleton should be children of the OpenXRHand node.

If the hand bones are part of a full skeleton, then the root of the hand will keep its location with the assumption that IK is used to position the hand and arm.

By default the skeleton hand bones are repositioned to match the size of the tracked hand. To preserve the modeled bone sizes change `bone_update` to apply rotation only.



## Properties




```text
+-------------------------------------------------+---------------------------------------------------------------+------------------+
| :ref:`BoneUpdate<enum_OpenXRHand_BoneUpdate>`   | :ref:`bone_update<class_OpenXRHand_property_bone_update>`     | ``0``            |
+-------------------------------------------------+---------------------------------------------------------------+------------------+
| :ref:`Hands<enum_OpenXRHand_Hands>`             | :ref:`hand<class_OpenXRHand_property_hand>`                   | ``0``            |
+-------------------------------------------------+---------------------------------------------------------------+------------------+
| :ref:`NodePath<class_NodePath>`                 | :ref:`hand_skeleton<class_OpenXRHand_property_hand_skeleton>` | ``NodePath("")`` |
+-------------------------------------------------+---------------------------------------------------------------+------------------+
| :ref:`MotionRange<enum_OpenXRHand_MotionRange>` | :ref:`motion_range<class_OpenXRHand_property_motion_range>`   | ``0``            |
+-------------------------------------------------+---------------------------------------------------------------+------------------+
| :ref:`SkeletonRig<enum_OpenXRHand_SkeletonRig>` | :ref:`skeleton_rig<class_OpenXRHand_property_skeleton_rig>`   | ``0``            |
+-------------------------------------------------+---------------------------------------------------------------+------------------+
```



----



## Enumerations




enum **Hands**: `🔗`




Tracking the player's left hand.




Tracking the player's right hand.




Maximum supported hands.


----



enum **MotionRange**: `🔗`




When player grips, hand skeleton will form a full fist.




When player grips, hand skeleton conforms to the controller the player is holding.




Maximum supported motion ranges.


----



enum **SkeletonRig**: `🔗`




An OpenXR compliant skeleton.




A [SkeletonProfileHumanoid](https://docs.godotengine.org/en/4.7/classes/class_skeletonprofilehumanoid.html) compliant skeleton.




Maximum supported hands.


----



enum **BoneUpdate**: `🔗`




The skeletons bones are fully updated (both position and rotation) to match the tracked bones.




The skeletons bones are only rotated to align with the tracked bones, preserving bone length.




Maximum supported bone update mode.


----



## Property Descriptions






- |void| **set_bone_update**\ (\ value\: `BoneUpdate`\ )
- `BoneUpdate` **get_bone_update**\ (\ )

Specify the type of updates to perform on the bone.


----





- |void| **set_hand**\ (\ value\: `Hands`\ )
- `Hands` **get_hand**\ (\ )

Specifies whether this node tracks the left or right hand of the player.


----





- |void| **set_hand_skeleton**\ (\ value\: [NodePath](class_nodepath.md)\ )
- [NodePath](class_nodepath.md) **get_hand_skeleton**\ (\ )

Set a [Skeleton3D](class_skeleton3d.md) node for which the pose positions will be updated.


----





- |void| **set_motion_range**\ (\ value\: `MotionRange`\ )
- `MotionRange` **get_motion_range**\ (\ )

Set the motion range (if supported) limiting the hand motion.


----





- |void| **set_skeleton_rig**\ (\ value\: `SkeletonRig`\ )
- `SkeletonRig` **get_skeleton_rig**\ (\ )

Set the type of skeleton rig the `hand_skeleton` is compliant with.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [XRHandModifier3D](class_xrhandmodifier3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [XROrigin3D](class_xrorigin3d.md) · [NodePath](class_nodepath.md) · [Skeleton3D](class_skeleton3d.md)
