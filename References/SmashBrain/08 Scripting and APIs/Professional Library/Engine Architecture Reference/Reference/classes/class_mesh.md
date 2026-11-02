---
title: "Godot 4.7 - Mesh"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_mesh.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_mesh.rst) · [Unmodified local source](../../Source%20Files/classes/class_mesh.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Mesh


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [ArrayMesh](class_arraymesh.md), [ImmediateMesh](class_immediatemesh.md), [PlaceholderMesh](https://docs.godotengine.org/en/4.7/classes/class_placeholdermesh.html), [PrimitiveMesh](class_primitivemesh.md)

A [Resource](class_resource.md) that contains vertex array-based geometry.



## Description


Mesh is a type of [Resource](class_resource.md) that contains vertex array-based geometry, divided in *surfaces*. Each surface contains a completely separate array and a material used to draw it. Design wise, a mesh with multiple surfaces is preferred to a single surface, because objects created in 3D editing software commonly contain multiple materials. The maximum number of surfaces per mesh is [RenderingServer.MAX_MESH_SURFACES](class_renderingserver.md).



## Tutorials


- [3D Material Testers Demo](https://godotengine.org/asset-library/asset/2742)

- [3D Kinematic Character Demo](https://godotengine.org/asset-library/asset/2739)

- [3D Platformer Demo](https://godotengine.org/asset-library/asset/2748)

- [Third Person Shooter (TPS) Demo](https://godotengine.org/asset-library/asset/2710)



## Properties




```text
+---------------------------------+-------------------------------------------------------------------+--------------------+
| :ref:`Vector2i<class_Vector2i>` | :ref:`lightmap_size_hint<class_Mesh_property_lightmap_size_hint>` | ``Vector2i(0, 0)`` |
+---------------------------------+-------------------------------------------------------------------+--------------------+
```




## Methods




```text
+-----------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`AABB<class_AABB>`                                   | :ref:`_get_aabb<class_Mesh_private_method__get_aabb>`\ (\ ) |virtual| |required| |const|                                                                                            |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                     | :ref:`_get_blend_shape_count<class_Mesh_private_method__get_blend_shape_count>`\ (\ ) |virtual| |required| |const|                                                                  |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`StringName<class_StringName>`                       | :ref:`_get_blend_shape_name<class_Mesh_private_method__get_blend_shape_name>`\ (\ index\: :ref:`int<class_int>`\ ) |virtual| |required| |const|                                     |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                     | :ref:`_get_surface_count<class_Mesh_private_method__get_surface_count>`\ (\ ) |virtual| |required| |const|                                                                          |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                    | :ref:`_set_blend_shape_name<class_Mesh_private_method__set_blend_shape_name>`\ (\ index\: :ref:`int<class_int>`, name\: :ref:`StringName<class_StringName>`\ ) |virtual| |required| |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                     | :ref:`_surface_get_array_index_len<class_Mesh_private_method__surface_get_array_index_len>`\ (\ index\: :ref:`int<class_int>`\ ) |virtual| |required| |const|                       |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                     | :ref:`_surface_get_array_len<class_Mesh_private_method__surface_get_array_len>`\ (\ index\: :ref:`int<class_int>`\ ) |virtual| |required| |const|                                   |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`                                 | :ref:`_surface_get_arrays<class_Mesh_private_method__surface_get_arrays>`\ (\ index\: :ref:`int<class_int>`\ ) |virtual| |required| |const|                                         |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Array<class_Array>`\]    | :ref:`_surface_get_blend_shape_arrays<class_Mesh_private_method__surface_get_blend_shape_arrays>`\ (\ index\: :ref:`int<class_int>`\ ) |virtual| |required| |const|                 |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                     | :ref:`_surface_get_format<class_Mesh_private_method__surface_get_format>`\ (\ index\: :ref:`int<class_int>`\ ) |virtual| |required| |const|                                         |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Dictionary<class_Dictionary>`                       | :ref:`_surface_get_lods<class_Mesh_private_method__surface_get_lods>`\ (\ index\: :ref:`int<class_int>`\ ) |virtual| |required| |const|                                             |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Material<class_Material>`                           | :ref:`_surface_get_material<class_Mesh_private_method__surface_get_material>`\ (\ index\: :ref:`int<class_int>`\ ) |virtual| |required| |const|                                     |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                     | :ref:`_surface_get_primitive_type<class_Mesh_private_method__surface_get_primitive_type>`\ (\ index\: :ref:`int<class_int>`\ ) |virtual| |required| |const|                         |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                    | :ref:`_surface_set_material<class_Mesh_private_method__surface_set_material>`\ (\ index\: :ref:`int<class_int>`, material\: :ref:`Material<class_Material>`\ ) |virtual| |required| |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`ConvexPolygonShape3D<class_ConvexPolygonShape3D>`   | :ref:`create_convex_shape<class_Mesh_method_create_convex_shape>`\ (\ clean\: :ref:`bool<class_bool>` = true, simplify\: :ref:`bool<class_bool>` = false\ ) |const|                 |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Mesh<class_Mesh>`                                   | :ref:`create_outline<class_Mesh_method_create_outline>`\ (\ margin\: :ref:`float<class_float>`\ ) |const|                                                                           |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Resource<class_Resource>`                           | :ref:`create_placeholder<class_Mesh_method_create_placeholder>`\ (\ ) |const|                                                                                                       |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`ConcavePolygonShape3D<class_ConcavePolygonShape3D>` | :ref:`create_trimesh_shape<class_Mesh_method_create_trimesh_shape>`\ (\ ) |const|                                                                                                   |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`TriangleMesh<class_TriangleMesh>`                   | :ref:`generate_triangle_mesh<class_Mesh_method_generate_triangle_mesh>`\ (\ ) |const|                                                                                               |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`AABB<class_AABB>`                                   | :ref:`get_aabb<class_Mesh_method_get_aabb>`\ (\ ) |const|                                                                                                                           |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedVector3Array<class_PackedVector3Array>`       | :ref:`get_faces<class_Mesh_method_get_faces>`\ (\ ) |const|                                                                                                                         |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                     | :ref:`get_surface_count<class_Mesh_method_get_surface_count>`\ (\ ) |const|                                                                                                         |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`                                 | :ref:`surface_get_arrays<class_Mesh_method_surface_get_arrays>`\ (\ surf_idx\: :ref:`int<class_int>`\ ) |const|                                                                     |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Array<class_Array>`\]    | :ref:`surface_get_blend_shape_arrays<class_Mesh_method_surface_get_blend_shape_arrays>`\ (\ surf_idx\: :ref:`int<class_int>`\ ) |const|                                             |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Material<class_Material>`                           | :ref:`surface_get_material<class_Mesh_method_surface_get_material>`\ (\ surf_idx\: :ref:`int<class_int>`\ ) |const|                                                                 |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                    | :ref:`surface_set_material<class_Mesh_method_surface_set_material>`\ (\ surf_idx\: :ref:`int<class_int>`, material\: :ref:`Material<class_Material>`\ )                             |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **PrimitiveType**: `🔗`




Render array as points (one vertex equals one point).




Render array as lines (every two vertices a line is created).




Render array as line strip.




Render array as triangles (every three vertices a triangle is created).




Render array as triangle strips.


----



enum **ArrayType**: `🔗`









**Note:** The array has to consist of normal vectors, otherwise they will be normalized by the engine, potentially causing visual discrepancies.




















Contains custom color channel 0. [PackedByteArray](class_packedbytearray.md) if `(format >> Mesh.ARRAY_FORMAT_CUSTOM0_SHIFT) & Mesh.ARRAY_FORMAT_CUSTOM_MASK` is `ARRAY_CUSTOM_RGBA8_UNORM`, `ARRAY_CUSTOM_RGBA8_SNORM`, `ARRAY_CUSTOM_RG_HALF`, or `ARRAY_CUSTOM_RGBA_HALF`. [PackedFloat32Array](class_packedfloat32array.md) otherwise.




Contains custom color channel 1. [PackedByteArray](class_packedbytearray.md) if `(format >> Mesh.ARRAY_FORMAT_CUSTOM1_SHIFT) & Mesh.ARRAY_FORMAT_CUSTOM_MASK` is `ARRAY_CUSTOM_RGBA8_UNORM`, `ARRAY_CUSTOM_RGBA8_SNORM`, `ARRAY_CUSTOM_RG_HALF`, or `ARRAY_CUSTOM_RGBA_HALF`. [PackedFloat32Array](class_packedfloat32array.md) otherwise.




Contains custom color channel 2. [PackedByteArray](class_packedbytearray.md) if `(format >> Mesh.ARRAY_FORMAT_CUSTOM2_SHIFT) & Mesh.ARRAY_FORMAT_CUSTOM_MASK` is `ARRAY_CUSTOM_RGBA8_UNORM`, `ARRAY_CUSTOM_RGBA8_SNORM`, `ARRAY_CUSTOM_RG_HALF`, or `ARRAY_CUSTOM_RGBA_HALF`. [PackedFloat32Array](class_packedfloat32array.md) otherwise.




Contains custom color channel 3. [PackedByteArray](class_packedbytearray.md) if `(format >> Mesh.ARRAY_FORMAT_CUSTOM3_SHIFT) & Mesh.ARRAY_FORMAT_CUSTOM_MASK` is `ARRAY_CUSTOM_RGBA8_UNORM`, `ARRAY_CUSTOM_RGBA8_SNORM`, `ARRAY_CUSTOM_RG_HALF`, or `ARRAY_CUSTOM_RGBA_HALF`. [PackedFloat32Array](class_packedfloat32array.md) otherwise.













For triangles, the index array is interpreted as triples, referring to the vertices of each triangle. For lines, the index array is in pairs indicating the start and end of each line.




Represents the size of the `ArrayType` enum.


----



enum **ArrayCustomFormat**: `🔗`




Indicates this custom channel contains unsigned normalized byte colors from 0 to 1, encoded as [PackedByteArray](class_packedbytearray.md).




Indicates this custom channel contains signed normalized byte colors from -1 to 1, encoded as [PackedByteArray](class_packedbytearray.md).




Indicates this custom channel contains half precision float colors, encoded as [PackedByteArray](class_packedbytearray.md). Only red and green channels are used.




Indicates this custom channel contains half precision float colors, encoded as [PackedByteArray](class_packedbytearray.md).




Indicates this custom channel contains full float colors, in a [PackedFloat32Array](class_packedfloat32array.md). Only the red channel is used.




Indicates this custom channel contains full float colors, in a [PackedFloat32Array](class_packedfloat32array.md). Only red and green channels are used.




Indicates this custom channel contains full float colors, in a [PackedFloat32Array](class_packedfloat32array.md). Only red, green and blue channels are used.




Indicates this custom channel contains full float colors, in a [PackedFloat32Array](class_packedfloat32array.md).




Represents the size of the `ArrayCustomFormat` enum.


----



flags **ArrayFormat**: `🔗`




Mesh array contains vertices. All meshes require a vertex array so this should always be present.




Mesh array contains normals.




Mesh array contains tangents.




Mesh array contains colors.




Mesh array contains UVs.




Mesh array contains second UV.




Mesh array contains custom channel index 0.




Mesh array contains custom channel index 1.




Mesh array contains custom channel index 2.




Mesh array contains custom channel index 3.




Mesh array contains bones.




Mesh array contains bone weights.




Mesh array uses indices.




Mask of mesh channels permitted in blend shapes.




Shift of first custom channel.




Number of format bits per custom channel. See `ArrayCustomFormat`.




Amount to shift `ArrayCustomFormat` for custom channel index 0.




Amount to shift `ArrayCustomFormat` for custom channel index 1.




Amount to shift `ArrayCustomFormat` for custom channel index 2.




Amount to shift `ArrayCustomFormat` for custom channel index 3.




Mask of custom format bits per custom channel. Must be shifted by one of the SHIFT constants. See `ArrayCustomFormat`.




Shift of first compress flag. Compress flags should be passed to [ArrayMesh.add_surface_from_arrays()](class_arraymesh.md) and [SurfaceTool.commit()](class_surfacetool.md).




Flag used to mark that the array contains 2D vertices.




Flag used to mark that the mesh data will use `GL_DYNAMIC_DRAW` on GLES. Unused on Vulkan.




Flag used to mark that the mesh contains up to 8 bone influences per vertex. This flag indicates that `ARRAY_BONES` and `ARRAY_WEIGHTS` elements will have double length.




Flag used to mark that the mesh intentionally contains no vertex array.




Flag used to mark that a mesh is using compressed attributes (vertices, normals, tangents, UVs). When this form of compression is enabled, vertex positions will be packed into an RGBA16UNORM attribute and scaled in the vertex shader. The normal and tangent will be packed into an RG16UNORM representing an axis, and a 16-bit float stored in the A-channel of the vertex. UVs will use 16-bit normalized floats instead of full 32-bit signed floats. When using this compression mode you must use either vertices, normals, and tangents or only vertices. You cannot use normals without tangents. Importers will automatically enable this compression if they can.


----



enum **BlendShapeMode**: `🔗`




Blend shapes are normalized.




Blend shapes are relative to base weight.


----



## Property Descriptions






- |void| **set_lightmap_size_hint**\ (\ value\: [Vector2i](class_vector2i.md)\ )
- [Vector2i](class_vector2i.md) **get_lightmap_size_hint**\ (\ )

Sets a hint to be used for lightmap resolution.


----



## Method Descriptions





Virtual method to override the [AABB](class_aabb.md) for a custom class extending **Mesh**.


----




Virtual method to override the number of blend shapes for a custom class extending **Mesh**.


----




Virtual method to override the retrieval of blend shape names for a custom class extending **Mesh**.


----




Virtual method to override the surface count for a custom class extending **Mesh**.


----



|void| **_set_blend_shape_name**\ (\ index\: [int](class_int.md), name\: [StringName](class_stringname.md)\ ) |virtual| |required| `🔗`

Virtual method to override the names of blend shapes for a custom class extending **Mesh**.


----




Virtual method to override the surface array index length for a custom class extending **Mesh**.


----




Virtual method to override the surface array length for a custom class extending **Mesh**.


----




Virtual method to override the surface arrays for a custom class extending **Mesh**.


----




Virtual method to override the blend shape arrays for a custom class extending **Mesh**.


----




Virtual method to override the surface format for a custom class extending **Mesh**.


----




Virtual method to override the surface LODs for a custom class extending **Mesh**.


----




Virtual method to override the surface material for a custom class extending **Mesh**.


----




Virtual method to override the surface primitive type for a custom class extending **Mesh**.


----



|void| **_surface_set_material**\ (\ index\: [int](class_int.md), material\: [Material](class_material.md)\ ) |virtual| |required| `🔗`

Virtual method to override the setting of a `material` at the given `index` for a custom class extending **Mesh**.


----




Calculate a [ConvexPolygonShape3D](class_convexpolygonshape3d.md) from the mesh.

If `clean` is `true` (default), duplicate and interior vertices are removed automatically. You can set it to `false` to make the process faster if not needed.

If `simplify` is `true`, the geometry can be further simplified to reduce the number of vertices. Disabled by default.


----




Calculate an outline mesh at a defined offset (margin) from the original mesh.

**Note:** This method typically returns the vertices in reverse order (e.g. clockwise to counterclockwise).


----




Creates a placeholder version of this resource ([PlaceholderMesh](https://docs.godotengine.org/en/4.7/classes/class_placeholdermesh.html)).


----




Calculate a [ConcavePolygonShape3D](class_concavepolygonshape3d.md) from the mesh.


----




Generate a [TriangleMesh](class_trianglemesh.md) from the mesh. Considers only surfaces using one of these primitive types: `PRIMITIVE_TRIANGLES`, `PRIMITIVE_TRIANGLE_STRIP`.


----




Returns the smallest [AABB](class_aabb.md) enclosing this mesh in local space. Not affected by `custom_aabb`.

**Note:** This is only implemented for [ArrayMesh](class_arraymesh.md) and [PrimitiveMesh](class_primitivemesh.md).


----




Returns all the vertices that make up the faces of the mesh. Each three vertices represent one triangle.


----




Returns the number of surfaces that the **Mesh** holds. This is equivalent to [MeshInstance3D.get_surface_override_material_count()](class_meshinstance3d.md).


----




Returns the arrays for the vertices, normals, UVs, etc. that make up the requested surface (see [ArrayMesh.add_surface_from_arrays()](class_arraymesh.md)).


----




Returns the blend shape arrays for the requested surface.


----




Returns a [Material](class_material.md) in a given surface. Surface is rendered using this material.

**Note:** This returns the material within the **Mesh** resource, not the [Material](class_material.md) associated to the [MeshInstance3D](class_meshinstance3d.md)'s Surface Material Override properties. To get the [Material](class_material.md) associated to the [MeshInstance3D](class_meshinstance3d.md)'s Surface Material Override properties, use [MeshInstance3D.get_surface_override_material()](class_meshinstance3d.md) instead.


----



|void| **surface_set_material**\ (\ surf_idx\: [int](class_int.md), material\: [Material](class_material.md)\ ) `🔗`

Sets a [Material](class_material.md) for a given surface. Surface will be rendered using this material.

**Note:** This assigns the material within the **Mesh** resource, not the [Material](class_material.md) associated to the [MeshInstance3D](class_meshinstance3d.md)'s Surface Material Override properties. To set the [Material](class_material.md) associated to the [MeshInstance3D](class_meshinstance3d.md)'s Surface Material Override properties, use [MeshInstance3D.set_surface_override_material()](class_meshinstance3d.md) instead.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [ArrayMesh](class_arraymesh.md) · [ImmediateMesh](class_immediatemesh.md) · [PrimitiveMesh](class_primitivemesh.md) · [RenderingServer](class_renderingserver.md) · [Vector2i](class_vector2i.md) · [AABB](class_aabb.md) · [int](class_int.md) · [StringName](class_stringname.md) · [Array](class_array.md) · [Dictionary](class_dictionary.md) · [Material](class_material.md) · [ConvexPolygonShape3D](class_convexpolygonshape3d.md) · [bool](class_bool.md) · [float](class_float.md) · [ConcavePolygonShape3D](class_concavepolygonshape3d.md) · [TriangleMesh](class_trianglemesh.md) · [PackedVector3Array](class_packedvector3array.md) · [PackedVector2Array](class_packedvector2array.md) · [PackedFloat32Array](class_packedfloat32array.md) · [PackedColorArray](class_packedcolorarray.md) · [PackedByteArray](class_packedbytearray.md)
