---
title: "Godot 4.7 - XRServer"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_xrserver.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_xrserver.rst) · [Unmodified local source](../../Source%20Files/classes/class_xrserver.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# XRServer


**Inherits:** [Object](class_object.md)

Server for AR and VR features.



## Description


The AR/VR server is the heart of our Advanced and Virtual Reality solution and handles all the processing.



## Tutorials


- [XR documentation index](https://docs.godotengine.org/en/4.7/tutorials/xr/index.html)



## Properties




```text
+---------------------------------------+---------------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`bool<class_bool>`               | :ref:`camera_locked_to_origin<class_XRServer_property_camera_locked_to_origin>` | ``false``                                           |
+---------------------------------------+---------------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`XRInterface<class_XRInterface>` | :ref:`primary_interface<class_XRServer_property_primary_interface>`             |                                                     |
+---------------------------------------+---------------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>` | :ref:`world_origin<class_XRServer_property_world_origin>`                       | ``Transform3D(1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0)`` |
+---------------------------------------+---------------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`float<class_float>`             | :ref:`world_scale<class_XRServer_property_world_scale>`                         | ``1.0``                                             |
+---------------------------------------+---------------------------------------------------------------------------------+-----------------------------------------------------+
```




## Methods




```text
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`add_interface<class_XRServer_method_add_interface>`\ (\ interface\: :ref:`XRInterface<class_XRInterface>`\ )                                                      |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`add_tracker<class_XRServer_method_add_tracker>`\ (\ tracker\: :ref:`XRTracker<class_XRTracker>`\ )                                                                |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`center_on_hmd<class_XRServer_method_center_on_hmd>`\ (\ rotation_mode\: :ref:`RotationMode<enum_XRServer_RotationMode>`, keep_height\: :ref:`bool<class_bool>`\ ) |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`clear_reference_frame<class_XRServer_method_clear_reference_frame>`\ (\ )                                                                                         |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`XRInterface<class_XRInterface>`                            | :ref:`find_interface<class_XRServer_method_find_interface>`\ (\ name\: :ref:`String<class_String>`\ ) |const|                                                           |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>`                            | :ref:`get_hmd_transform<class_XRServer_method_get_hmd_transform>`\ (\ )                                                                                                 |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`XRInterface<class_XRInterface>`                            | :ref:`get_interface<class_XRServer_method_get_interface>`\ (\ idx\: :ref:`int<class_int>`\ ) |const|                                                                    |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                            | :ref:`get_interface_count<class_XRServer_method_get_interface_count>`\ (\ ) |const|                                                                                     |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Dictionary<class_Dictionary>`\] | :ref:`get_interfaces<class_XRServer_method_get_interfaces>`\ (\ ) |const|                                                                                               |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>`                            | :ref:`get_reference_frame<class_XRServer_method_get_reference_frame>`\ (\ ) |const|                                                                                     |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`XRTracker<class_XRTracker>`                                | :ref:`get_tracker<class_XRServer_method_get_tracker>`\ (\ tracker_name\: :ref:`StringName<class_StringName>`\ ) |const|                                                 |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Dictionary<class_Dictionary>`                              | :ref:`get_trackers<class_XRServer_method_get_trackers>`\ (\ tracker_types\: :ref:`int<class_int>`\ )                                                                    |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`remove_interface<class_XRServer_method_remove_interface>`\ (\ interface\: :ref:`XRInterface<class_XRInterface>`\ )                                                |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`remove_tracker<class_XRServer_method_remove_tracker>`\ (\ tracker\: :ref:`XRTracker<class_XRTracker>`\ )                                                          |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**interface_added**\ (\ interface_name\: [StringName](class_stringname.md)\ ) `🔗`

Emitted when a new interface has been added.


----



**interface_removed**\ (\ interface_name\: [StringName](class_stringname.md)\ ) `🔗`

Emitted when an interface is removed.


----



**reference_frame_changed**\ (\ ) `🔗`

Emitted when the reference frame transform changes.


----



**tracker_added**\ (\ tracker_name\: [StringName](class_stringname.md), type\: [int](class_int.md)\ ) `🔗`

Emitted when a new tracker has been added. If you don't use a fixed number of controllers or if you're using [XRAnchor3D](class_xranchor3d.md)\ s for an AR solution, it is important to react to this signal to add the appropriate [XRController3D](class_xrcontroller3d.md) or [XRAnchor3D](class_xranchor3d.md) nodes related to this new tracker.


----



**tracker_removed**\ (\ tracker_name\: [StringName](class_stringname.md), type\: [int](class_int.md)\ ) `🔗`

Emitted when a tracker is removed. You should remove any [XRController3D](class_xrcontroller3d.md) or [XRAnchor3D](class_xranchor3d.md) points if applicable. This is not mandatory, the nodes simply become inactive and will be made active again when a new tracker becomes available (i.e. a new controller is switched on that takes the place of the previous one).


----



**tracker_updated**\ (\ tracker_name\: [StringName](class_stringname.md), type\: [int](class_int.md)\ ) `🔗`

Emitted when an existing tracker has been updated. This can happen if the user switches controllers.


----



**world_origin_changed**\ (\ ) `🔗`

Emitted when the world origin transform changes.


----



## Enumerations




enum **TrackerType**: `🔗`




The tracker tracks the location of the player's head. This is usually a location centered between the player's eyes. Note that for handheld AR devices this can be the current location of the device.




The tracker tracks the location of a controller.




The tracker tracks the location of a base station.




The tracker tracks the location and size of an AR anchor.




The tracker tracks the location and joints of a hand.




The tracker tracks the location and joints of a body.




The tracker tracks the expressions of a face.




Used internally to filter trackers of any known type.




Used internally if we haven't set the tracker type yet.




Used internally to select all trackers.


----



enum **RotationMode**: `🔗`




Fully reset the orientation of the HMD. Regardless of what direction the user is looking to in the real world. The user will look dead ahead in the virtual world.




Resets the orientation but keeps the tilt of the device. So if we're looking down, we keep looking down but heading will be reset.




Does not reset the orientation of the HMD, only the position of the player gets centered.


----



## Property Descriptions






- |void| **set_camera_locked_to_origin**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_camera_locked_to_origin**\ (\ )

If set to `true`, the scene will be rendered as if the camera is locked to the [XROrigin3D](class_xrorigin3d.md).

**Note:** This doesn't provide a very comfortable experience for users. This setting exists for doing benchmarking or automated testing, where you want to control what is rendered via code.


----





- |void| **set_primary_interface**\ (\ value\: [XRInterface](class_xrinterface.md)\ )
- [XRInterface](class_xrinterface.md) **get_primary_interface**\ (\ )

The primary [XRInterface](class_xrinterface.md) currently bound to the **XRServer**.


----





- |void| **set_world_origin**\ (\ value\: [Transform3D](class_transform3d.md)\ )
- [Transform3D](class_transform3d.md) **get_world_origin**\ (\ )

The current origin of our tracking space in the virtual world. This is used by the renderer to properly position the camera with new tracking data.

**Note:** This property is managed by the current [XROrigin3D](class_xrorigin3d.md) node. It is exposed for access from GDExtensions.


----





- |void| **set_world_scale**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_world_scale**\ (\ )

The scale of the game world compared to the real world. By default, most AR/VR platforms assume that 1 game unit corresponds to 1 real world meter.


----



## Method Descriptions




|void| **add_interface**\ (\ interface\: [XRInterface](class_xrinterface.md)\ ) `🔗`

Registers an [XRInterface](class_xrinterface.md) object.


----



|void| **add_tracker**\ (\ tracker\: [XRTracker](https://docs.godotengine.org/en/4.7/classes/class_xrtracker.html)\ ) `🔗`

Registers a new [XRTracker](https://docs.godotengine.org/en/4.7/classes/class_xrtracker.html) that tracks a physical object.


----



|void| **center_on_hmd**\ (\ rotation_mode\: `RotationMode`, keep_height\: [bool](class_bool.md)\ ) `🔗`

This is an important function to understand correctly. AR and VR platforms all handle positioning slightly differently.

For platforms that do not offer spatial tracking, our origin point `(0, 0, 0)` is the location of our HMD, but you have little control over the direction the player is facing in the real world.

For platforms that do offer spatial tracking, our origin point depends very much on the system. For OpenVR, our origin point is usually the center of the tracking space, on the ground. For other platforms, it's often the location of the tracking camera.

This method allows you to center your tracker on the location of the HMD. It will take the current location of the HMD and use that to adjust all your tracking data; in essence, realigning the real world to your player's current position in the game world.

For this method to produce usable results, tracking information must be available. This often takes a few frames after starting your game.

You should call this method after a few seconds have passed. For example, when the user requests a realignment of the display holding a designated button on a controller for a short period of time, or when implementing a teleport mechanism.


----



|void| **clear_reference_frame**\ (\ ) `🔗`

Clears the reference frame that was set by previous calls to `center_on_hmd()`.


----




Finds an interface by its `name`. For example, if your project uses capabilities of an AR/VR platform, you can find the interface for that platform by name and initialize it.


----




Returns the primary interface's transformation.


----




Returns the interface registered at the given `idx` index in the list of interfaces.


----




Returns the number of interfaces currently registered with the AR/VR server. If your project supports multiple AR/VR platforms, you can look through the available interface, and either present the user with a selection or simply try to initialize each interface and use the first one that returns `true`.


----




Returns a list of available interfaces the ID and name of each interface.


----




Returns the reference frame transform. Mostly used internally and exposed for GDExtension build interfaces.


----




Returns the positional tracker with the given `tracker_name`.


----




Returns a dictionary of trackers for `tracker_types`.


----



|void| **remove_interface**\ (\ interface\: [XRInterface](class_xrinterface.md)\ ) `🔗`

Removes this `interface`.


----



|void| **remove_tracker**\ (\ tracker\: [XRTracker](https://docs.godotengine.org/en/4.7/classes/class_xrtracker.html)\ ) `🔗`

Removes this `tracker`.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Object](class_object.md) · [bool](class_bool.md) · [XRInterface](class_xrinterface.md) · [Transform3D](class_transform3d.md) · [float](class_float.md) · [String](class_string.md) · [int](class_int.md) · [Array](class_array.md) · [Dictionary](class_dictionary.md) · [StringName](class_stringname.md) · [XRAnchor3D](class_xranchor3d.md) · [XRController3D](class_xrcontroller3d.md) · [XROrigin3D](class_xrorigin3d.md)
