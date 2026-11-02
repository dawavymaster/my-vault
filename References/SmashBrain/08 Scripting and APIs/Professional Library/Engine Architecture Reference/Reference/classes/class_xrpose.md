---
title: "Godot 4.7 - XRPose"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_xrpose.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_xrpose.rst) · [Unmodified local source](../../Source%20Files/classes/class_xrpose.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# XRPose


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

This object contains all data related to a pose on a tracked object.



## Description


XR runtimes often identify multiple locations on devices such as controllers that are spatially tracked.

Orientation, location, linear velocity and angular velocity are all provided for each pose by the XR runtime. This object contains this state of a pose.



## Tutorials


- [XR documentation index](https://docs.godotengine.org/en/4.7/tutorials/xr/index.html)



## Properties




```text
+-----------------------------------------------------------+-----------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                             | :ref:`angular_velocity<class_XRPose_property_angular_velocity>`       | ``Vector3(0, 0, 0)``                                |
+-----------------------------------------------------------+-----------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`bool<class_bool>`                                   | :ref:`has_tracking_data<class_XRPose_property_has_tracking_data>`     | ``false``                                           |
+-----------------------------------------------------------+-----------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                             | :ref:`linear_velocity<class_XRPose_property_linear_velocity>`         | ``Vector3(0, 0, 0)``                                |
+-----------------------------------------------------------+-----------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`StringName<class_StringName>`                       | :ref:`name<class_XRPose_property_name>`                               | ``&""``                                             |
+-----------------------------------------------------------+-----------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`TrackingConfidence<enum_XRPose_TrackingConfidence>` | :ref:`tracking_confidence<class_XRPose_property_tracking_confidence>` | ``0``                                               |
+-----------------------------------------------------------+-----------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>`                     | :ref:`transform<class_XRPose_property_transform>`                     | ``Transform3D(1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0)`` |
+-----------------------------------------------------------+-----------------------------------------------------------------------+-----------------------------------------------------+
```




## Methods




```text
+---------------------------------------+-----------------------------------------------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>` | :ref:`get_adjusted_transform<class_XRPose_method_get_adjusted_transform>`\ (\ ) |const| |
+---------------------------------------+-----------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **TrackingConfidence**: `🔗`




No tracking information is available for this pose.




Tracking information may be inaccurate or estimated. For example, with inside out tracking this would indicate a controller may be (partially) obscured.




Tracking information is considered accurate and up to date.


----



## Property Descriptions






- |void| **set_angular_velocity**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_angular_velocity**\ (\ )

The angular velocity for this pose.


----





- |void| **set_has_tracking_data**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_has_tracking_data**\ (\ )

If `true` our tracking data is up to date. If `false` we're no longer receiving new tracking data and our state is whatever that last valid state was.


----





- |void| **set_linear_velocity**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_linear_velocity**\ (\ )

The linear velocity of this pose.


----





- |void| **set_name**\ (\ value\: [StringName](class_stringname.md)\ )
- [StringName](class_stringname.md) **get_name**\ (\ )

The name of this pose. Usually, this name is derived from an action map set up by the user. Godot also suggests some pose names that [XRInterface](class_xrinterface.md) objects are expected to implement:

- `root` is the root location, often used for tracked objects that do not have further nodes.

- `aim` is the tip of a controller with its orientation pointing outwards, often used for raycasts.

- `grip` is the location where the user grips the controller.

- `skeleton` is the root location for a hand mesh, when using hand tracking and an animated skeleton is supplied by the XR runtime.


----





- |void| **set_tracking_confidence**\ (\ value\: `TrackingConfidence`\ )
- `TrackingConfidence` **get_tracking_confidence**\ (\ )

The tracking confidence for this pose, provides insight on how accurate the spatial positioning of this record is.


----





- |void| **set_transform**\ (\ value\: [Transform3D](class_transform3d.md)\ )
- [Transform3D](class_transform3d.md) **get_transform**\ (\ )

The transform containing the original and transform as reported by the XR runtime.


----



## Method Descriptions





Returns the `transform` with world scale and our reference frame applied. This is the transform used to position [XRNode3D](class_xrnode3d.md) objects.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Vector3](class_vector3.md) · [bool](class_bool.md) · [StringName](class_stringname.md) · [Transform3D](class_transform3d.md) · [XRInterface](class_xrinterface.md) · [XRNode3D](class_xrnode3d.md)
