---
title: "Godot 4.7 - XRPositionalTracker"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_xrpositionaltracker.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_xrpositionaltracker.rst) · [Unmodified local source](../../Source%20Files/classes/class_xrpositionaltracker.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# XRPositionalTracker


**Inherits:** [XRTracker](https://docs.godotengine.org/en/4.7/classes/class_xrtracker.html) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [OpenXRSpatialEntityTracker](class_openxrspatialentitytracker.md), [XRBodyTracker](class_xrbodytracker.md), [XRControllerTracker](https://docs.godotengine.org/en/4.7/classes/class_xrcontrollertracker.html), [XRHandTracker](class_xrhandtracker.md)

A tracked object.



## Description


An instance of this object represents a device that is tracked, such as a controller or anchor point. HMDs aren't represented here as they are handled internally.

As controllers are turned on and the [XRInterface](class_xrinterface.md) detects them, instances of this object are automatically added to this list of active tracking objects accessible through the [XRServer](class_xrserver.md).

The [XRNode3D](class_xrnode3d.md) and [XRAnchor3D](class_xranchor3d.md) both consume objects of this type and should be used in your project. The positional trackers are just under-the-hood objects that make this all work. These are mostly exposed so that GDExtension-based interfaces can interact with them.



## Tutorials


- [XR documentation index](https://docs.godotengine.org/en/4.7/tutorials/xr/index.html)



## Properties




```text
+----------------------------------------------------------+------------------------------------------------------------+--------+
| :ref:`TrackerHand<enum_XRPositionalTracker_TrackerHand>` | :ref:`hand<class_XRPositionalTracker_property_hand>`       | ``0``  |
+----------------------------------------------------------+------------------------------------------------------------+--------+
| :ref:`String<class_String>`                              | :ref:`profile<class_XRPositionalTracker_property_profile>` | ``""`` |
+----------------------------------------------------------+------------------------------------------------------------+--------+
```




## Methods




```text
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>` | :ref:`get_input<class_XRPositionalTracker_method_get_input>`\ (\ name\: :ref:`StringName<class_StringName>`\ ) |const|                                                                                                                                                                                                                              |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`XRPose<class_XRPose>`   | :ref:`get_pose<class_XRPositionalTracker_method_get_pose>`\ (\ name\: :ref:`StringName<class_StringName>`\ ) |const|                                                                                                                                                                                                                                |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`       | :ref:`has_pose<class_XRPositionalTracker_method_has_pose>`\ (\ name\: :ref:`StringName<class_StringName>`\ ) |const|                                                                                                                                                                                                                                |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`invalidate_pose<class_XRPositionalTracker_method_invalidate_pose>`\ (\ name\: :ref:`StringName<class_StringName>`\ )                                                                                                                                                                                                                          |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`set_input<class_XRPositionalTracker_method_set_input>`\ (\ name\: :ref:`StringName<class_StringName>`, value\: :ref:`Variant<class_Variant>`\ )                                                                                                                                                                                               |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`set_pose<class_XRPositionalTracker_method_set_pose>`\ (\ name\: :ref:`StringName<class_StringName>`, transform\: :ref:`Transform3D<class_Transform3D>`, linear_velocity\: :ref:`Vector3<class_Vector3>`, angular_velocity\: :ref:`Vector3<class_Vector3>`, tracking_confidence\: :ref:`TrackingConfidence<enum_XRPose_TrackingConfidence>`\ ) |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**button_pressed**\ (\ action_name\: [String](class_string.md)\ ) `🔗`

Emitted when a button on this tracker is pressed. Note that many XR runtimes allow other inputs to be mapped to buttons.


----



**button_released**\ (\ action_name\: [String](class_string.md)\ ) `🔗`

Emitted when a button on this tracker is released.


----



**input_float_changed**\ (\ action_name\: [String](class_string.md), value\: [float](class_float.md)\ ) `🔗`

Emitted when a trigger or similar input on this tracker changes value.


----



**input_vector2_changed**\ (\ action_name\: [String](class_string.md), vector\: [Vector2](class_vector2.md)\ ) `🔗`

Emitted when a thumbstick or thumbpad on this tracker moves.


----



**pose_changed**\ (\ pose\: [XRPose](class_xrpose.md)\ ) `🔗`

Emitted when the state of a pose tracked by this tracker changes.


----



**pose_lost_tracking**\ (\ pose\: [XRPose](class_xrpose.md)\ ) `🔗`

Emitted when a pose tracked by this tracker stops getting updated tracking data.


----



**profile_changed**\ (\ role\: [String](class_string.md)\ ) `🔗`

Emitted when the profile of our tracker changes.


----



## Enumerations




enum **TrackerHand**: `🔗`




The hand this tracker is held in is unknown or not applicable.




This tracker is the left hand controller.




This tracker is the right hand controller.




Represents the size of the `TrackerHand` enum.


----



## Property Descriptions






- |void| **set_tracker_hand**\ (\ value\: `TrackerHand`\ )
- `TrackerHand` **get_tracker_hand**\ (\ )

Defines which hand this tracker relates to.


----





- |void| **set_tracker_profile**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_tracker_profile**\ (\ )

The profile associated with this tracker, interface dependent but will indicate the type of controller being tracked.


----



## Method Descriptions





**Deprecated:** Use through [XRControllerTracker](https://docs.godotengine.org/en/4.7/classes/class_xrcontrollertracker.html).

Returns an input for this tracker. It can return a boolean, float or [Vector2](class_vector2.md) value depending on whether the input is a button, trigger or thumbstick/thumbpad.


----




Returns the current [XRPose](class_xrpose.md) state object for the bound `name` pose.


----




Returns `true` if the tracker is available and is currently tracking the bound `name` pose.


----



|void| **invalidate_pose**\ (\ name\: [StringName](class_stringname.md)\ ) `🔗`

Marks this pose as invalid, we don't clear the last reported state but it allows users to decide if trackers need to be hidden if we lose tracking or just remain at their last known position.


----



|void| **set_input**\ (\ name\: [StringName](class_stringname.md), value\: [Variant](class_variant.md)\ ) `🔗`

**Deprecated:** Use through [XRControllerTracker](https://docs.godotengine.org/en/4.7/classes/class_xrcontrollertracker.html).

Changes the value for the given input. This method is called by an [XRInterface](class_xrinterface.md) implementation and should not be used directly.


----



|void| **set_pose**\ (\ name\: [StringName](class_stringname.md), transform\: [Transform3D](class_transform3d.md), linear_velocity\: [Vector3](class_vector3.md), angular_velocity\: [Vector3](class_vector3.md), tracking_confidence\: [TrackingConfidence](class_xrpose.md)\ ) `🔗`

Sets the transform, linear velocity, angular velocity and tracking confidence for the given pose. This method is called by an [XRInterface](class_xrinterface.md) implementation and should not be used directly.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [OpenXRSpatialEntityTracker](class_openxrspatialentitytracker.md) · [XRBodyTracker](class_xrbodytracker.md) · [XRHandTracker](class_xrhandtracker.md) · [XRInterface](class_xrinterface.md) · [XRServer](class_xrserver.md) · [XRNode3D](class_xrnode3d.md) · [XRAnchor3D](class_xranchor3d.md) · [String](class_string.md) · [Variant](class_variant.md) · [StringName](class_stringname.md) · [XRPose](class_xrpose.md) · [bool](class_bool.md) · [Transform3D](class_transform3d.md) · [Vector3](class_vector3.md) · [float](class_float.md) · [Vector2](class_vector2.md)
