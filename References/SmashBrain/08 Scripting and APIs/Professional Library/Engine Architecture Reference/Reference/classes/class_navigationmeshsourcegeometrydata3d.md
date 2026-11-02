---
title: "Godot 4.7 - NavigationMeshSourceGeometryData3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "navigation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_navigationmeshsourcegeometrydata3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_navigationmeshsourcegeometrydata3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_navigationmeshsourcegeometrydata3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# NavigationMeshSourceGeometryData3D


**Experimental:** This class may be changed or removed in future versions.

**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Container for parsed source geometry data used in navigation mesh baking.



## Description


Container for parsed source geometry data used in navigation mesh baking.



## Methods




```text
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`add_faces<class_NavigationMeshSourceGeometryData3D_method_add_faces>`\ (\ faces\: :ref:`PackedVector3Array<class_PackedVector3Array>`, xform\: :ref:`Transform3D<class_Transform3D>`\ )                                                                                                 |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`add_mesh<class_NavigationMeshSourceGeometryData3D_method_add_mesh>`\ (\ mesh\: :ref:`Mesh<class_Mesh>`, xform\: :ref:`Transform3D<class_Transform3D>`\ )                                                                                                                                |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`add_mesh_array<class_NavigationMeshSourceGeometryData3D_method_add_mesh_array>`\ (\ mesh_array\: :ref:`Array<class_Array>`, xform\: :ref:`Transform3D<class_Transform3D>`\ )                                                                                                            |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`add_projected_obstruction<class_NavigationMeshSourceGeometryData3D_method_add_projected_obstruction>`\ (\ vertices\: :ref:`PackedVector3Array<class_PackedVector3Array>`, elevation\: :ref:`float<class_float>`, height\: :ref:`float<class_float>`, carve\: :ref:`bool<class_bool>`\ ) |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`append_arrays<class_NavigationMeshSourceGeometryData3D_method_append_arrays>`\ (\ vertices\: :ref:`PackedFloat32Array<class_PackedFloat32Array>`, indices\: :ref:`PackedInt32Array<class_PackedInt32Array>`\ )                                                                          |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`clear<class_NavigationMeshSourceGeometryData3D_method_clear>`\ (\ )                                                                                                                                                                                                                     |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`clear_projected_obstructions<class_NavigationMeshSourceGeometryData3D_method_clear_projected_obstructions>`\ (\ )                                                                                                                                                                       |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`AABB<class_AABB>`                             | :ref:`get_bounds<class_NavigationMeshSourceGeometryData3D_method_get_bounds>`\ (\ )                                                                                                                                                                                                           |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedInt32Array<class_PackedInt32Array>`     | :ref:`get_indices<class_NavigationMeshSourceGeometryData3D_method_get_indices>`\ (\ ) |const|                                                                                                                                                                                                 |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`                           | :ref:`get_projected_obstructions<class_NavigationMeshSourceGeometryData3D_method_get_projected_obstructions>`\ (\ ) |const|                                                                                                                                                                   |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedFloat32Array<class_PackedFloat32Array>` | :ref:`get_vertices<class_NavigationMeshSourceGeometryData3D_method_get_vertices>`\ (\ ) |const|                                                                                                                                                                                               |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                             | :ref:`has_data<class_NavigationMeshSourceGeometryData3D_method_has_data>`\ (\ )                                                                                                                                                                                                               |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`merge<class_NavigationMeshSourceGeometryData3D_method_merge>`\ (\ other_geometry\: :ref:`NavigationMeshSourceGeometryData3D<class_NavigationMeshSourceGeometryData3D>`\ )                                                                                                               |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`set_indices<class_NavigationMeshSourceGeometryData3D_method_set_indices>`\ (\ indices\: :ref:`PackedInt32Array<class_PackedInt32Array>`\ )                                                                                                                                              |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`set_projected_obstructions<class_NavigationMeshSourceGeometryData3D_method_set_projected_obstructions>`\ (\ projected_obstructions\: :ref:`Array<class_Array>`\ )                                                                                                                       |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`set_vertices<class_NavigationMeshSourceGeometryData3D_method_set_vertices>`\ (\ vertices\: :ref:`PackedFloat32Array<class_PackedFloat32Array>`\ )                                                                                                                                       |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions




|void| **add_faces**\ (\ faces\: [PackedVector3Array](class_packedvector3array.md), xform\: [Transform3D](class_transform3d.md)\ ) `🔗`

Adds an array of vertex positions to the geometry data for navigation mesh baking to form triangulated faces. For each face the array must have three vertex positions in clockwise winding order. Since [NavigationMesh](class_navigationmesh.md) resources have no transform, all vertex positions need to be offset by the node's transform using `xform`.


----



|void| **add_mesh**\ (\ mesh\: [Mesh](class_mesh.md), xform\: [Transform3D](class_transform3d.md)\ ) `🔗`

Adds the geometry data of a [Mesh](class_mesh.md) resource to the navigation mesh baking data. The mesh must have valid triangulated mesh data to be considered. Since [NavigationMesh](class_navigationmesh.md) resources have no transform, all vertex positions need to be offset by the node's transform using `xform`.


----



|void| **add_mesh_array**\ (\ mesh_array\: [Array](class_array.md), xform\: [Transform3D](class_transform3d.md)\ ) `🔗`

Adds an [Array](class_array.md) the size of [Mesh.ARRAY_MAX](class_mesh.md) and with vertices at index [Mesh.ARRAY_VERTEX](class_mesh.md) and indices at index [Mesh.ARRAY_INDEX](class_mesh.md) to the navigation mesh baking data. The array must have valid triangulated mesh data to be considered. Since [NavigationMesh](class_navigationmesh.md) resources have no transform, all vertex positions need to be offset by the node's transform using `xform`.


----



|void| **add_projected_obstruction**\ (\ vertices\: [PackedVector3Array](class_packedvector3array.md), elevation\: [float](class_float.md), height\: [float](class_float.md), carve\: [bool](class_bool.md)\ ) `🔗`

Adds a projected obstruction shape to the source geometry. The `vertices` are considered projected on an xz-axes plane, placed at the global y-axis `elevation` and extruded by `height`. If `carve` is `true` the carved shape will not be affected by additional offsets (e.g. agent radius) of the navigation mesh baking process.


----



|void| **append_arrays**\ (\ vertices\: [PackedFloat32Array](class_packedfloat32array.md), indices\: [PackedInt32Array](class_packedint32array.md)\ ) `🔗`

Appends arrays of `vertices` and `indices` at the end of the existing arrays. Adds the existing index as an offset to the appended indices.


----



|void| **clear**\ (\ ) `🔗`

Clears the internal data.


----



|void| **clear_projected_obstructions**\ (\ ) `🔗`

Clears all projected obstructions.


----




Returns an axis-aligned bounding box that covers all the stored geometry data. The bounds are calculated when calling this function with the result cached until further geometry changes are made.


----




Returns the parsed source geometry data indices array.


----




Returns the projected obstructions as an [Array](class_array.md) of dictionaries. Each [Dictionary](class_dictionary.md) contains the following entries:

- `vertices` - A [PackedFloat32Array](class_packedfloat32array.md) that defines the outline points of the projected shape.

- `elevation` - A [float](class_float.md) that defines the projected shape placement on the y-axis.

- `height` - A [float](class_float.md) that defines how much the projected shape is extruded along the y-axis.

- `carve` - A [bool](class_bool.md) that defines how the obstacle affects the navigation mesh baking. If `true` the projected shape will not be affected by addition offsets, e.g. agent radius.


----




Returns the parsed source geometry data vertices array.


----




Returns `true` when parsed source geometry data exists.


----



|void| **merge**\ (\ other_geometry\: `NavigationMeshSourceGeometryData3D`\ ) `🔗`

Adds the geometry data of another **NavigationMeshSourceGeometryData3D** to the navigation mesh baking data.


----



|void| **set_indices**\ (\ indices\: [PackedInt32Array](class_packedint32array.md)\ ) `🔗`

Sets the parsed source geometry data indices. The indices need to be matched with appropriated vertices.

**Warning:** Inappropriate data can crash the baking process of the involved third-party libraries.


----



|void| **set_projected_obstructions**\ (\ projected_obstructions\: [Array](class_array.md)\ ) `🔗`

Sets the projected obstructions with an Array of Dictionaries with the following key value pairs:




```gdscript
"vertices" : PackedFloat32Array
"elevation" : float
"height" : float
"carve" : bool
```


----



|void| **set_vertices**\ (\ vertices\: [PackedFloat32Array](class_packedfloat32array.md)\ ) `🔗`

Sets the parsed source geometry data vertices. The vertices need to be matched with appropriated indices.

**Warning:** Inappropriate data can crash the baking process of the involved third-party libraries.

Related: [Navigation hub](../../Topic%20Hubs/Navigation.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [PackedVector3Array](class_packedvector3array.md) · [Transform3D](class_transform3d.md) · [Mesh](class_mesh.md) · [Array](class_array.md) · [float](class_float.md) · [bool](class_bool.md) · [PackedFloat32Array](class_packedfloat32array.md) · [PackedInt32Array](class_packedint32array.md) · [AABB](class_aabb.md) · [NavigationMesh](class_navigationmesh.md) · [Dictionary](class_dictionary.md)
