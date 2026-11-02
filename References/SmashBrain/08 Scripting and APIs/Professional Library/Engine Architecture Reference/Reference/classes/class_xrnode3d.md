---
title: "Godot 4.7 - XRNode3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_xrnode3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_xrnode3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_xrnode3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# XRNode3D


**Inherits:** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [XRAnchor3D](class_xranchor3d.md), [XRController3D](class_xrcontroller3d.md)

A 3D node that has its position automatically updated by the [XRServer](class_xrserver.md).



## Description


This node can be bound to a specific pose of an [XRPositionalTracker](class_xrpositionaltracker.md) and will automatically have its [Node3D.transform](class_node3d.md) updated by the [XRServer](class_xrserver.md). Nodes of this type must be added as children of the [XROrigin3D](class_xrorigin3d.md) node.



## Tutorials


- [XR documentation index](https://docs.godotengine.org/en/4.7/tutorials/xr/index.html)



## Properties




```text
+---------------------------------------------------------------------+---------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`PhysicsInterpolationMode<enum_Node_PhysicsInterpolationMode>` | physics_interpolation_mode                                          | ``2`` (overrides :ref:`Node<class_Node_property_physics_interpolation_mode>`) |
+---------------------------------------------------------------------+---------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`StringName<class_StringName>`                                 | :ref:`pose<class_XRNode3D_property_pose>`                           | ``&"default"``                                                                |
+---------------------------------------------------------------------+---------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                             | :ref:`show_when_tracked<class_XRNode3D_property_show_when_tracked>` | ``false``                                                                     |
+---------------------------------------------------------------------+---------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`StringName<class_StringName>`                                 | :ref:`tracker<class_XRNode3D_property_tracker>`                     | ``&""``                                                                       |
+---------------------------------------------------------------------+---------------------------------------------------------------------+-------------------------------------------------------------------------------+
```




## Methods




```text
+-----------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`     | :ref:`get_has_tracking_data<class_XRNode3D_method_get_has_tracking_data>`\ (\ ) |const|                                                                                                                                                                                                 |
+-----------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`     | :ref:`get_is_active<class_XRNode3D_method_get_is_active>`\ (\ ) |const|                                                                                                                                                                                                                 |
+-----------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`XRPose<class_XRPose>` | :ref:`get_pose<class_XRNode3D_method_get_pose>`\ (\ )                                                                                                                                                                                                                                   |
+-----------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                      | :ref:`trigger_haptic_pulse<class_XRNode3D_method_trigger_haptic_pulse>`\ (\ action_name\: :ref:`String<class_String>`, frequency\: :ref:`float<class_float>`, amplitude\: :ref:`float<class_float>`, duration_sec\: :ref:`float<class_float>`, delay_sec\: :ref:`float<class_float>`\ ) |
+-----------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**tracking_changed**\ (\ tracking\: [bool](class_bool.md)\ ) `🔗`

Emitted when the `tracker` starts or stops receiving updated tracking data for the `pose` being tracked. The `tracking` argument indicates whether the tracker is getting updated tracking data.


----



## Property Descriptions






- |void| **set_pose_name**\ (\ value\: [StringName](class_stringname.md)\ )
- [StringName](class_stringname.md) **get_pose_name**\ (\ )

The name of the pose we're bound to. Which poses a tracker supports is not known during design time.

Godot defines number of standard pose names such as `aim` and `grip` but other may be configured within a given [XRInterface](class_xrinterface.md).


----





- |void| **set_show_when_tracked**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_show_when_tracked**\ (\ )

Enables showing the node when tracking starts, and hiding the node when tracking is lost.


----





- |void| **set_tracker**\ (\ value\: [StringName](class_stringname.md)\ )
- [StringName](class_stringname.md) **get_tracker**\ (\ )

The name of the tracker we're bound to. Which trackers are available is not known during design time.

Godot defines a number of standard trackers such as `left_hand` and `right_hand` but others may be configured within a given [XRInterface](class_xrinterface.md).


----



## Method Descriptions





Returns `true` if the `tracker` has current tracking data for the `pose` being tracked.


----




Returns `true` if the `tracker` has been registered and the `pose` is being tracked.


----




Returns the [XRPose](class_xrpose.md) containing the current state of the pose being tracked. This gives access to additional properties of this pose.


----



|void| **trigger_haptic_pulse**\ (\ action_name\: [String](class_string.md), frequency\: [float](class_float.md), amplitude\: [float](class_float.md), duration_sec\: [float](class_float.md), delay_sec\: [float](class_float.md)\ ) `🔗`

Triggers a haptic pulse on a device associated with this interface.

\ `action_name` is the name of the action for this pulse.

\ `frequency` is the frequency of the pulse, set to `0.0` to have the system use a default frequency.

\ `amplitude` is the amplitude of the pulse between `0.0` and `1.0`.

\ `duration_sec` is the duration of the pulse in seconds.

\ `delay_sec` is a delay in seconds before the pulse is given.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [XRAnchor3D](class_xranchor3d.md) · [XRController3D](class_xrcontroller3d.md) · [XRServer](class_xrserver.md) · [XRPositionalTracker](class_xrpositionaltracker.md) · [XROrigin3D](class_xrorigin3d.md) · [StringName](class_stringname.md) · [bool](class_bool.md) · [XRPose](class_xrpose.md) · [String](class_string.md) · [float](class_float.md) · [XRInterface](class_xrinterface.md)
