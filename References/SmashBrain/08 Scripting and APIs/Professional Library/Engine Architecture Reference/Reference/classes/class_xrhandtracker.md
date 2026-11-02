---
title: "Godot 4.7 - XRHandTracker"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_xrhandtracker.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_xrhandtracker.rst) · [Unmodified local source](../../Source%20Files/classes/class_xrhandtracker.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# XRHandTracker


**Inherits:** [XRPositionalTracker](class_xrpositionaltracker.md) **<** [XRTracker](https://docs.godotengine.org/en/4.7/classes/class_xrtracker.html) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A tracked hand in XR.



## Description


A hand tracking system will create an instance of this object and add it to the [XRServer](class_xrserver.md). This tracking system will then obtain skeleton data, convert it to the Godot Humanoid hand skeleton and store this data on the **XRHandTracker** object.

Use [XRHandModifier3D](class_xrhandmodifier3d.md) to animate a hand mesh using hand tracking data.



## Tutorials


- [XR documentation index](https://docs.godotengine.org/en/4.7/tutorials/xr/index.html)



## Properties




```text
+------------------------------------------------------------------+--------------------------------------------------------------------------------+---------------------------------------------------------------------------------------+
| :ref:`TrackerHand<enum_XRPositionalTracker_TrackerHand>`         | hand                                                                           | ``1`` (overrides :ref:`XRPositionalTracker<class_XRPositionalTracker_property_hand>`) |
+------------------------------------------------------------------+--------------------------------------------------------------------------------+---------------------------------------------------------------------------------------+
| :ref:`HandTrackingSource<enum_XRHandTracker_HandTrackingSource>` | :ref:`hand_tracking_source<class_XRHandTracker_property_hand_tracking_source>` | ``0``                                                                                 |
+------------------------------------------------------------------+--------------------------------------------------------------------------------+---------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`has_tracking_data<class_XRHandTracker_property_has_tracking_data>`       | ``false``                                                                             |
+------------------------------------------------------------------+--------------------------------------------------------------------------------+---------------------------------------------------------------------------------------+
| :ref:`TrackerType<enum_XRServer_TrackerType>`                    | type                                                                           | ``16`` (overrides :ref:`XRTracker<class_XRTracker_property_type>`)                    |
+------------------------------------------------------------------+--------------------------------------------------------------------------------+---------------------------------------------------------------------------------------+
```




## Methods




```text
+------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                                          | :ref:`get_hand_joint_angular_velocity<class_XRHandTracker_method_get_hand_joint_angular_velocity>`\ (\ joint\: :ref:`HandJoint<enum_XRHandTracker_HandJoint>`\ ) |const|                                                   |
+------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |bitfield|\[:ref:`HandJointFlags<enum_XRHandTracker_HandJointFlags>`\] | :ref:`get_hand_joint_flags<class_XRHandTracker_method_get_hand_joint_flags>`\ (\ joint\: :ref:`HandJoint<enum_XRHandTracker_HandJoint>`\ ) |const|                                                                         |
+------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                                          | :ref:`get_hand_joint_linear_velocity<class_XRHandTracker_method_get_hand_joint_linear_velocity>`\ (\ joint\: :ref:`HandJoint<enum_XRHandTracker_HandJoint>`\ ) |const|                                                     |
+------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                              | :ref:`get_hand_joint_radius<class_XRHandTracker_method_get_hand_joint_radius>`\ (\ joint\: :ref:`HandJoint<enum_XRHandTracker_HandJoint>`\ ) |const|                                                                       |
+------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>`                                  | :ref:`get_hand_joint_transform<class_XRHandTracker_method_get_hand_joint_transform>`\ (\ joint\: :ref:`HandJoint<enum_XRHandTracker_HandJoint>`\ ) |const|                                                                 |
+------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                 | :ref:`set_hand_joint_angular_velocity<class_XRHandTracker_method_set_hand_joint_angular_velocity>`\ (\ joint\: :ref:`HandJoint<enum_XRHandTracker_HandJoint>`, angular_velocity\: :ref:`Vector3<class_Vector3>`\ )         |
+------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                 | :ref:`set_hand_joint_flags<class_XRHandTracker_method_set_hand_joint_flags>`\ (\ joint\: :ref:`HandJoint<enum_XRHandTracker_HandJoint>`, flags\: |bitfield|\[:ref:`HandJointFlags<enum_XRHandTracker_HandJointFlags>`\]\ ) |
+------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                 | :ref:`set_hand_joint_linear_velocity<class_XRHandTracker_method_set_hand_joint_linear_velocity>`\ (\ joint\: :ref:`HandJoint<enum_XRHandTracker_HandJoint>`, linear_velocity\: :ref:`Vector3<class_Vector3>`\ )            |
+------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                 | :ref:`set_hand_joint_radius<class_XRHandTracker_method_set_hand_joint_radius>`\ (\ joint\: :ref:`HandJoint<enum_XRHandTracker_HandJoint>`, radius\: :ref:`float<class_float>`\ )                                           |
+------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                 | :ref:`set_hand_joint_transform<class_XRHandTracker_method_set_hand_joint_transform>`\ (\ joint\: :ref:`HandJoint<enum_XRHandTracker_HandJoint>`, transform\: :ref:`Transform3D<class_Transform3D>`\ )                      |
+------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **HandTrackingSource**: `🔗`




The source of hand tracking data is unknown.




The source of hand tracking data is unobstructed, meaning that an accurate method of hand tracking is used. These include optical hand tracking, data gloves, etc.




The source of hand tracking data is a controller, meaning that joint positions are inferred from controller inputs.




No hand tracking data is tracked, this either means the hand is obscured, the controller is turned off, or tracking is not supported for the current input type.




Represents the size of the `HandTrackingSource` enum.


----



enum **HandJoint**: `🔗`




Palm joint.




Wrist joint.




Thumb metacarpal joint.




Thumb phalanx proximal joint.




Thumb phalanx distal joint.




Thumb tip joint.




Index finger metacarpal joint.




Index finger phalanx proximal joint.




Index finger phalanx intermediate joint.




Index finger phalanx distal joint.




Index finger tip joint.




Middle finger metacarpal joint.




Middle finger phalanx proximal joint.




Middle finger phalanx intermediate joint.




Middle finger phalanx distal joint.




Middle finger tip joint.




Ring finger metacarpal joint.




Ring finger phalanx proximal joint.




Ring finger phalanx intermediate joint.




Ring finger phalanx distal joint.




Ring finger tip joint.




Pinky finger metacarpal joint.




Pinky finger phalanx proximal joint.




Pinky finger phalanx intermediate joint.




Pinky finger phalanx distal joint.




Pinky finger tip joint.




Represents the size of the `HandJoint` enum.


----



flags **HandJointFlags**: `🔗`




The hand joint's orientation data is valid.




The hand joint's orientation is actively tracked. May not be set if tracking has been temporarily lost.




The hand joint's position data is valid.




The hand joint's position is actively tracked. May not be set if tracking has been temporarily lost.




The hand joint's linear velocity data is valid.




The hand joint's angular velocity data is valid.


----



## Property Descriptions






- |void| **set_hand_tracking_source**\ (\ value\: `HandTrackingSource`\ )
- `HandTrackingSource` **get_hand_tracking_source**\ (\ )

The source of the hand tracking data.


----





- |void| **set_has_tracking_data**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_has_tracking_data**\ (\ )

If `true`, the hand tracking data is valid.


----



## Method Descriptions





Returns the angular velocity for the given hand joint.


----



|bitfield|\[`HandJointFlags`\] **get_hand_joint_flags**\ (\ joint\: `HandJoint`\ ) |const| `🔗`

Returns flags about the validity of the tracking data for the given hand joint.


----




Returns the linear velocity for the given hand joint.


----




Returns the radius of the given hand joint.


----




Returns the transform for the given hand joint.


----



|void| **set_hand_joint_angular_velocity**\ (\ joint\: `HandJoint`, angular_velocity\: [Vector3](class_vector3.md)\ ) `🔗`

Sets the angular velocity for the given hand joint.


----



|void| **set_hand_joint_flags**\ (\ joint\: `HandJoint`, flags\: |bitfield|\[`HandJointFlags`\]\ ) `🔗`

Sets flags about the validity of the tracking data for the given hand joint.


----



|void| **set_hand_joint_linear_velocity**\ (\ joint\: `HandJoint`, linear_velocity\: [Vector3](class_vector3.md)\ ) `🔗`

Sets the linear velocity for the given hand joint.


----



|void| **set_hand_joint_radius**\ (\ joint\: `HandJoint`, radius\: [float](class_float.md)\ ) `🔗`

Sets the radius of the given hand joint.


----



|void| **set_hand_joint_transform**\ (\ joint\: `HandJoint`, transform\: [Transform3D](class_transform3d.md)\ ) `🔗`

Sets the transform for the given hand joint.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [XRPositionalTracker](class_xrpositionaltracker.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [XRServer](class_xrserver.md) · [XRHandModifier3D](class_xrhandmodifier3d.md) · [bool](class_bool.md) · [Vector3](class_vector3.md) · [float](class_float.md) · [Transform3D](class_transform3d.md)
