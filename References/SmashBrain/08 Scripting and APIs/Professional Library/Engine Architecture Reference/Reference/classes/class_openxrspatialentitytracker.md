---
title: "Godot 4.7 - OpenXRSpatialEntityTracker"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_openxrspatialentitytracker.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_openxrspatialentitytracker.rst) · [Unmodified local source](../../Source%20Files/classes/class_openxrspatialentitytracker.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# OpenXRSpatialEntityTracker


**Experimental:** This class may be changed or removed in future versions.

**Inherits:** [XRPositionalTracker](class_xrpositionaltracker.md) **<** [XRTracker](https://docs.godotengine.org/en/4.7/classes/class_xrtracker.html) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [OpenXRAnchorTracker](https://docs.godotengine.org/en/4.7/classes/class_openxranchortracker.html), [OpenXRMarkerTracker](class_openxrmarkertracker.md), [OpenXRPlaneTracker](class_openxrplanetracker.md)

Base class for Positional trackers managed by OpenXR's spatial entity extensions.



## Description


These are trackers created and managed by OpenXR's spatial entity extensions that give access to specific data related to OpenXR's spatial entities. They will always be of type `TRACKER_ANCHOR`.



## Properties




```text
+---------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------+-------------------------------------------------------------------+
| :ref:`RID<class_RID>`                                                           | :ref:`entity<class_OpenXRSpatialEntityTracker_property_entity>`                                 | ``RID()``                                                         |
+---------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------+-------------------------------------------------------------------+
| :ref:`EntityTrackingState<enum_OpenXRSpatialEntityTracker_EntityTrackingState>` | :ref:`spatial_tracking_state<class_OpenXRSpatialEntityTracker_property_spatial_tracking_state>` | ``2``                                                             |
+---------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------+-------------------------------------------------------------------+
| :ref:`TrackerType<enum_XRServer_TrackerType>`                                   | type                                                                                            | ``8`` (overrides :ref:`XRTracker<class_XRTracker_property_type>`) |
+---------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------+-------------------------------------------------------------------+
```




## Methods




```text
+-------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`add_next<class_OpenXRSpatialEntityTracker_method_add_next>`\ (\ next\: :ref:`OpenXRStructureBase<class_OpenXRStructureBase>`\ )       |
+-------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`OpenXRStructureBase<class_OpenXRStructureBase>` | :ref:`get_next<class_OpenXRSpatialEntityTracker_method_get_next>`\ (\ ) |const|                                                             |
+-------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`RID<class_RID>`                                 | :ref:`get_spatial_context<class_OpenXRSpatialEntityTracker_method_get_spatial_context>`\ (\ ) |const|                                       |
+-------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`remove_next<class_OpenXRSpatialEntityTracker_method_remove_next>`\ (\ next\: :ref:`OpenXRStructureBase<class_OpenXRStructureBase>`\ ) |
+-------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`set_spatial_context<class_OpenXRSpatialEntityTracker_method_set_spatial_context>`\ (\ spatial_context\: :ref:`RID<class_RID>`\ )      |
+-------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**next_changed**\ (\ ) `🔗`

Emitted when the next-chain changes, from either `add_next()` or `remove_next()`.


----



**spatial_tracking_state_changed**\ (\ spatial_tracking_state\: [int](class_int.md)\ ) `🔗`


	There is currently no description for this signal. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----



## Enumerations




enum **EntityTrackingState**: `🔗`




This anchor has stopped tracking.




Tracking is currently paused.




This anchor is currently being tracked.


----



## Property Descriptions






- |void| **set_entity**\ (\ value\: [RID](class_rid.md)\ )
- [RID](class_rid.md) **get_entity**\ (\ )

The spatial entity associated with this tracker.


----





- |void| **set_spatial_tracking_state**\ (\ value\: `EntityTrackingState`\ )
- `EntityTrackingState` **get_spatial_tracking_state**\ (\ )

The spatial tracking state for this tracker.


----



## Method Descriptions




|void| **add_next**\ (\ next\: [OpenXRStructureBase](https://docs.godotengine.org/en/4.7/classes/class_openxrstructurebase.html)\ ) `🔗`

Adds a new [OpenXRStructureBase](https://docs.godotengine.org/en/4.7/classes/class_openxrstructurebase.html) to the next-chain.

\ `get_next()` will return this `next` until either `add_next()` is called again or it's removed in `remove_next()`.


----




Gets the head [OpenXRStructureBase](https://docs.godotengine.org/en/4.7/classes/class_openxrstructurebase.html) in the next-chain.

See also `add_next()` and `remove_next()`.


----




Gets the spatial context used to create this **OpenXRSpatialEntityTracker**.


----



|void| **remove_next**\ (\ next\: [OpenXRStructureBase](https://docs.godotengine.org/en/4.7/classes/class_openxrstructurebase.html)\ ) `🔗`

Removes a `next` object previously added in `add_next()` from the next-chain.


----



|void| **set_spatial_context**\ (\ spatial_context\: [RID](class_rid.md)\ ) `🔗`

Sets the spatial context used to create this tracker.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [XRPositionalTracker](class_xrpositionaltracker.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [OpenXRMarkerTracker](class_openxrmarkertracker.md) · [OpenXRPlaneTracker](class_openxrplanetracker.md) · [RID](class_rid.md) · [XRServer](class_xrserver.md) · [int](class_int.md)
