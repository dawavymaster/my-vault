---
title: "Godot 4.7 - OpenXRPlaneTracker"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "mathematics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_openxrplanetracker.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_openxrplanetracker.rst) · [Unmodified local source](../../Source%20Files/classes/class_openxrplanetracker.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# OpenXRPlaneTracker


**Experimental:** This class may be changed or removed in future versions.

**Inherits:** [OpenXRSpatialEntityTracker](class_openxrspatialentitytracker.md) **<** [XRPositionalTracker](class_xrpositionaltracker.md) **<** [XRTracker](https://docs.godotengine.org/en/4.7/classes/class_xrtracker.html) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Spatial entity tracker for our spatial entity plane tracking extension.



## Description


Spatial entity tracker for our OpenXR spatial entity plane tracking extension. These trackers identify entities in our real space such as walls, floors, tables, etc. and map their location to our virtual space.



## Properties




```text
+-------------------------------------------------------------------------------------+---------------------------------------------------------------------------+-------------------+
| :ref:`Vector2<class_Vector2>`                                                       | :ref:`bounds_size<class_OpenXRPlaneTracker_property_bounds_size>`         | ``Vector2(0, 0)`` |
+-------------------------------------------------------------------------------------+---------------------------------------------------------------------------+-------------------+
| :ref:`PlaneAlignment<enum_OpenXRSpatialComponentPlaneAlignmentList_PlaneAlignment>` | :ref:`plane_alignment<class_OpenXRPlaneTracker_property_plane_alignment>` | ``0``             |
+-------------------------------------------------------------------------------------+---------------------------------------------------------------------------+-------------------+
| :ref:`String<class_String>`                                                         | :ref:`plane_label<class_OpenXRPlaneTracker_property_plane_label>`         | ``""``            |
+-------------------------------------------------------------------------------------+---------------------------------------------------------------------------+-------------------+
```




## Methods




```text
+---------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`clear_mesh_data<class_OpenXRPlaneTracker_method_clear_mesh_data>`\ (\ )                                                                                                                                                                                             |
+---------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Mesh<class_Mesh>`               | :ref:`get_mesh<class_OpenXRPlaneTracker_method_get_mesh>`\ (\ )                                                                                                                                                                                                           |
+---------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>` | :ref:`get_mesh_offset<class_OpenXRPlaneTracker_method_get_mesh_offset>`\ (\ ) |const|                                                                                                                                                                                     |
+---------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Shape3D<class_Shape3D>`         | :ref:`get_shape<class_OpenXRPlaneTracker_method_get_shape>`\ (\ thickness\: :ref:`float<class_float>` = 0.01\ )                                                                                                                                                           |
+---------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`set_mesh_data<class_OpenXRPlaneTracker_method_set_mesh_data>`\ (\ origin\: :ref:`Transform3D<class_Transform3D>`, vertices\: :ref:`PackedVector2Array<class_PackedVector2Array>`, indices\: :ref:`PackedInt32Array<class_PackedInt32Array>` = PackedInt32Array()\ ) |
+---------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**mesh_changed**\ (\ ) `🔗`

Emitted when our mesh data has changed the mesh instance and collision needs to be updated.


----



## Property Descriptions






- |void| **set_bounds_size**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_bounds_size**\ (\ )

The bounding size of the plane. This is a 2D size.


----





- |void| **set_plane_alignment**\ (\ value\: [PlaneAlignment](https://docs.godotengine.org/en/4.7/classes/class_openxrspatialcomponentplanealignmentlist.html)\ )
- [PlaneAlignment](https://docs.godotengine.org/en/4.7/classes/class_openxrspatialcomponentplanealignmentlist.html) **get_plane_alignment**\ (\ )

The main alignment in space of this plane.


----





- |void| **set_plane_label**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_plane_label**\ (\ )

The semantic label for this plane.


----



## Method Descriptions




|void| **clear_mesh_data**\ (\ ) `🔗`

Clears the mesh data for this tracker. You should only call this if you are handling your own discovery logic.


----




Gets a mesh created from either the mesh data or from our bounding size for this plane.


----




Gets the transform by which to offset the mesh and collision shape from our pose to display these correctly.


----




Gets a collision shape built either from the mesh data or from our bounding size for this plane.


----



|void| **set_mesh_data**\ (\ origin\: [Transform3D](class_transform3d.md), vertices\: [PackedVector2Array](class_packedvector2array.md), indices\: [PackedInt32Array](class_packedint32array.md) = PackedInt32Array()\ ) `🔗`

Sets the mesh data for this plane. You should only call this if you are handling your own discovery logic.

Related: [Mathematics hub](../../Topic%20Hubs/Mathematics.md) · [Library index](../../INDEX.md) · [OpenXRSpatialEntityTracker](class_openxrspatialentitytracker.md) · [XRPositionalTracker](class_xrpositionaltracker.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Vector2](class_vector2.md) · [String](class_string.md) · [Mesh](class_mesh.md) · [Transform3D](class_transform3d.md) · [Shape3D](class_shape3d.md) · [float](class_float.md) · [PackedVector2Array](class_packedvector2array.md) · [PackedInt32Array](class_packedint32array.md)
