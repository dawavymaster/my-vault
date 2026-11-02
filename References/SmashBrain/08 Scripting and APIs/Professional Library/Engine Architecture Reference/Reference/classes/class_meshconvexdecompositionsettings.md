---
title: "Godot 4.7 - MeshConvexDecompositionSettings"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_meshconvexdecompositionsettings.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_meshconvexdecompositionsettings.rst) · [Unmodified local source](../../Source%20Files/classes/class_meshconvexdecompositionsettings.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# MeshConvexDecompositionSettings


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Parameters to be used with a [Mesh](class_mesh.md) convex decomposition operation.



## Description


Parameters to be used with a [Mesh](class_mesh.md) convex decomposition operation.



## Properties




```text
+--------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------+------------+
| :ref:`bool<class_bool>`                                | :ref:`convex_hull_approximation<class_MeshConvexDecompositionSettings_property_convex_hull_approximation>`               | ``true``   |
+--------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------+------------+
| :ref:`int<class_int>`                                  | :ref:`convex_hull_downsampling<class_MeshConvexDecompositionSettings_property_convex_hull_downsampling>`                 | ``4``      |
+--------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------+------------+
| :ref:`float<class_float>`                              | :ref:`max_concavity<class_MeshConvexDecompositionSettings_property_max_concavity>`                                       | ``1.0``    |
+--------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------+------------+
| :ref:`int<class_int>`                                  | :ref:`max_convex_hulls<class_MeshConvexDecompositionSettings_property_max_convex_hulls>`                                 | ``1``      |
+--------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------+------------+
| :ref:`int<class_int>`                                  | :ref:`max_num_vertices_per_convex_hull<class_MeshConvexDecompositionSettings_property_max_num_vertices_per_convex_hull>` | ``32``     |
+--------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------+------------+
| :ref:`float<class_float>`                              | :ref:`min_volume_per_convex_hull<class_MeshConvexDecompositionSettings_property_min_volume_per_convex_hull>`             | ``0.0001`` |
+--------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------+------------+
| :ref:`Mode<enum_MeshConvexDecompositionSettings_Mode>` | :ref:`mode<class_MeshConvexDecompositionSettings_property_mode>`                                                         | ``0``      |
+--------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------+------------+
| :ref:`bool<class_bool>`                                | :ref:`normalize_mesh<class_MeshConvexDecompositionSettings_property_normalize_mesh>`                                     | ``false``  |
+--------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------+------------+
| :ref:`int<class_int>`                                  | :ref:`plane_downsampling<class_MeshConvexDecompositionSettings_property_plane_downsampling>`                             | ``4``      |
+--------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------+------------+
| :ref:`bool<class_bool>`                                | :ref:`project_hull_vertices<class_MeshConvexDecompositionSettings_property_project_hull_vertices>`                       | ``true``   |
+--------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------+------------+
| :ref:`int<class_int>`                                  | :ref:`resolution<class_MeshConvexDecompositionSettings_property_resolution>`                                             | ``10000``  |
+--------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------+------------+
| :ref:`float<class_float>`                              | :ref:`revolution_axes_clipping_bias<class_MeshConvexDecompositionSettings_property_revolution_axes_clipping_bias>`       | ``0.05``   |
+--------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------+------------+
| :ref:`float<class_float>`                              | :ref:`symmetry_planes_clipping_bias<class_MeshConvexDecompositionSettings_property_symmetry_planes_clipping_bias>`       | ``0.05``   |
+--------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------+------------+
```



----



## Enumerations




enum **Mode**: `🔗`




Constant for voxel-based approximate convex decomposition.




Constant for tetrahedron-based approximate convex decomposition.


----



## Property Descriptions






- |void| **set_convex_hull_approximation**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_convex_hull_approximation**\ (\ )

If `true`, uses approximation for computing convex hulls.


----





- |void| **set_convex_hull_downsampling**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_convex_hull_downsampling**\ (\ )

Controls the precision of the convex-hull generation process during the clipping plane selection stage. Ranges from `1` to `16`.


----





- |void| **set_max_concavity**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_max_concavity**\ (\ )

Maximum concavity. Ranges from `0.0` to `1.0`.


----





- |void| **set_max_convex_hulls**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_max_convex_hulls**\ (\ )

The maximum number of convex hulls to produce from the merge operation.


----





- |void| **set_max_num_vertices_per_convex_hull**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_max_num_vertices_per_convex_hull**\ (\ )

Controls the maximum number of triangles per convex-hull. Ranges from `4` to `1024`.


----





- |void| **set_min_volume_per_convex_hull**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_min_volume_per_convex_hull**\ (\ )

Controls the adaptive sampling of the generated convex-hulls. Ranges from `0.0` to `0.01`.


----





- |void| **set_mode**\ (\ value\: `Mode`\ )
- `Mode` **get_mode**\ (\ )

Mode for the approximate convex decomposition.


----





- |void| **set_normalize_mesh**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_normalize_mesh**\ (\ )

If `true`, normalizes the mesh before applying the convex decomposition.


----





- |void| **set_plane_downsampling**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_plane_downsampling**\ (\ )

Controls the granularity of the search for the "best" clipping plane. Ranges from `1` to `16`.


----





- |void| **set_project_hull_vertices**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_project_hull_vertices**\ (\ )

If `true`, projects output convex hull vertices onto the original source mesh to increase floating-point accuracy of the results.


----





- |void| **set_resolution**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_resolution**\ (\ )

Maximum number of voxels generated during the voxelization stage.


----





- |void| **set_revolution_axes_clipping_bias**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_revolution_axes_clipping_bias**\ (\ )

Controls the bias toward clipping along revolution axes. Ranges from `0.0` to `1.0`.


----





- |void| **set_symmetry_planes_clipping_bias**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_symmetry_planes_clipping_bias**\ (\ )

Controls the bias toward clipping along symmetry planes. Ranges from `0.0` to `1.0`.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Mesh](class_mesh.md) · [bool](class_bool.md) · [int](class_int.md) · [float](class_float.md)
