---
title: "Godot 4.7 - OpenXRMarkerTracker"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_openxrmarkertracker.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_openxrmarkertracker.rst) · [Unmodified local source](../../Source%20Files/classes/class_openxrmarkertracker.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# OpenXRMarkerTracker


**Experimental:** This class may be changed or removed in future versions.

**Inherits:** [OpenXRSpatialEntityTracker](class_openxrspatialentitytracker.md) **<** [XRPositionalTracker](class_xrpositionaltracker.md) **<** [XRTracker](https://docs.godotengine.org/en/4.7/classes/class_xrtracker.html) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Spatial entity tracker for our spatial entity marker tracking extension.



## Description


Spatial entity tracker for our OpenXR spatial entity marker tracking extension. These trackers identify entities in our real space detected by a visual marker such as a QRCode or Aruco code, and map their location to our virtual space.



## Properties




```text
+---------------------------------------------------------------------+--------------------------------------------------------------------+-------------------+
| :ref:`Vector2<class_Vector2>`                                       | :ref:`bounds_size<class_OpenXRMarkerTracker_property_bounds_size>` | ``Vector2(0, 0)`` |
+---------------------------------------------------------------------+--------------------------------------------------------------------+-------------------+
| :ref:`int<class_int>`                                               | :ref:`marker_id<class_OpenXRMarkerTracker_property_marker_id>`     | ``0``             |
+---------------------------------------------------------------------+--------------------------------------------------------------------+-------------------+
| :ref:`MarkerType<enum_OpenXRSpatialComponentMarkerList_MarkerType>` | :ref:`marker_type<class_OpenXRMarkerTracker_property_marker_type>` | ``0``             |
+---------------------------------------------------------------------+--------------------------------------------------------------------+-------------------+
```




## Methods




```text
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>` | :ref:`get_marker_data<class_OpenXRMarkerTracker_method_get_marker_data>`\ (\ ) |const|                                      |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`set_marker_data<class_OpenXRMarkerTracker_method_set_marker_data>`\ (\ marker_data\: :ref:`Variant<class_Variant>`\ ) |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_bounds_size**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_bounds_size**\ (\ )

The bounds size for this marker.


----





- |void| **set_marker_id**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_marker_id**\ (\ )

The marker ID for this marker, this is only returned for Aruco and April Tag markers. Call `get_marker_data()` for QRCode markers.


----





- |void| **set_marker_type**\ (\ value\: [MarkerType](https://docs.godotengine.org/en/4.7/classes/class_openxrspatialcomponentmarkerlist.html)\ )
- [MarkerType](https://docs.godotengine.org/en/4.7/classes/class_openxrspatialcomponentmarkerlist.html) **get_marker_type**\ (\ )

The type of marker.


----



## Method Descriptions





Returns the marker data for this marker. This can return a [String](class_string.md) or [PackedByteArray](class_packedbytearray.md). Only applicable to QR Code based markers.


----



|void| **set_marker_data**\ (\ marker_data\: [Variant](class_variant.md)\ ) `🔗`

Sets the marker data for this marker.

**Note:** This should only be set by marker discovery logic.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [OpenXRSpatialEntityTracker](class_openxrspatialentitytracker.md) · [XRPositionalTracker](class_xrpositionaltracker.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Vector2](class_vector2.md) · [int](class_int.md) · [Variant](class_variant.md) · [String](class_string.md) · [PackedByteArray](class_packedbytearray.md)
