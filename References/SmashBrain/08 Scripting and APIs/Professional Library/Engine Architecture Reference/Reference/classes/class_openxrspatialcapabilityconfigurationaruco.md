---
title: "Godot 4.7 - OpenXRSpatialCapabilityConfigurationAruco"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "data-and-assets"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_openxrspatialcapabilityconfigurationaruco.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_openxrspatialcapabilityconfigurationaruco.rst) · [Unmodified local source](../../Source%20Files/classes/class_openxrspatialcapabilityconfigurationaruco.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# OpenXRSpatialCapabilityConfigurationAruco


**Experimental:** This class may be changed or removed in future versions.

**Inherits:** [OpenXRSpatialCapabilityConfigurationBaseHeader](https://docs.godotengine.org/en/4.7/classes/class_openxrspatialcapabilityconfigurationbaseheader.html) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Configuration header for Aruco markers.



## Description


Configuration header for Aruco markers. Pass this to [OpenXRSpatialEntityExtension.create_spatial_context()](class_openxrspatialentityextension.md) to create a spatial context that can detect Aruco markers.



## Properties




```text
+----------------------------------------------------------------------------+----------------------------------------------------------------------------------------+--------+
| :ref:`ArucoDict<enum_OpenXRSpatialCapabilityConfigurationAruco_ArucoDict>` | :ref:`aruco_dict<class_OpenXRSpatialCapabilityConfigurationAruco_property_aruco_dict>` | ``16`` |
+----------------------------------------------------------------------------+----------------------------------------------------------------------------------------+--------+
```




## Methods




```text
+-------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedInt64Array<class_PackedInt64Array>` | :ref:`get_enabled_components<class_OpenXRSpatialCapabilityConfigurationAruco_method_get_enabled_components>`\ (\ ) |const| |
+-------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **ArucoDict**: `🔗`




4 by 4 pixel Aruco marker dictionary with 50 IDs.




4 by 4 pixel Aruco marker dictionary with 100 IDs.




4 by 4 pixel Aruco marker dictionary with 250 IDs.




4 by 4 pixel Aruco marker dictionary with 1000 IDs.




5 by 5 pixel Aruco marker dictionary with 50 IDs.




5 by 5 pixel Aruco marker dictionary with 100 IDs.




5 by 5 pixel Aruco marker dictionary with 250 IDs.




5 by 5 pixel Aruco marker dictionary with 1000 IDs.




6 by 6 pixel Aruco marker dictionary with 50 IDs.




6 by 6 pixel Aruco marker dictionary with 100 IDs.




6 by 6 pixel Aruco marker dictionary with 250 IDs.




6 by 6 pixel Aruco marker dictionary with 1000 IDs.




7 by 7 pixel Aruco marker dictionary with 50 IDs.




7 by 7 pixel Aruco marker dictionary with 100 IDs.




7 by 7 pixel Aruco marker dictionary with 250 IDs.




7 by 7 pixel Aruco marker dictionary with 1000 IDs.


----



## Property Descriptions






- |void| **set_aruco_dict**\ (\ value\: `ArucoDict`\ )
- `ArucoDict` **get_aruco_dict**\ (\ )

Dictionary to use to decode Aruco markers.

**Note:** Must be set before using this configuration to create a spatial context.


----



## Method Descriptions





Returns the components enabled by this configuration.

**Note:** Only valid after this configuration was used to create a spatial context.

Related: [Data and Assets hub](../../Topic%20Hubs/Data%20and%20Assets.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [OpenXRSpatialEntityExtension](class_openxrspatialentityextension.md) · [PackedInt64Array](class_packedint64array.md)
