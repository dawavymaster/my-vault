---
title: "Godot 4.7 - ArrayMesh"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_arraymesh.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_arraymesh.rst) · [Unmodified local source](../../Source%20Files/classes/class_arraymesh.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ArrayMesh


**Inherits:** [Mesh](class_mesh.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)




## Description


The **ArrayMesh** is used to construct a [Mesh](class_mesh.md) by specifying the attributes as arrays.

The most basic example is the creation of a single triangle:




```gdscript
var vertices = PackedVector3Array()
vertices.push_back(Vector3(0, 1, 0))
vertices.push_back(Vector3(1, 0, 0))
vertices.push_back(Vector3(0, 0, 1))

# Initialize the ArrayMesh.
var arr_mesh = ArrayMesh.new()
var arrays = []
arrays.resize(Mesh.ARRAY_MAX)
arrays[Mesh.ARRAY_VERTEX] = vertices

# Create the Mesh.
arr_mesh.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, arrays)
var m = MeshInstance3D.new()
m.mesh = arr_mesh
```


```csharp
Vector3[] vertices =
[
    new Vector3(0, 1, 0),
    new Vector3(1, 0, 0),
    new Vector3(0, 0, 1),
];

// Initialize the ArrayMesh.
var arrMesh = new ArrayMesh();
Godot.Collections.Array arrays = [];
arrays.Resize((int)Mesh.ArrayType.Max);
arrays[(int)Mesh.ArrayType.Vertex] = vertices;

// Create the Mesh.
arrMesh.AddSurfaceFromArrays(Mesh.PrimitiveType.Triangles, arrays);
var m = new MeshInstance3D();
m.Mesh = arrMesh;
```

The [MeshInstance3D](class_meshinstance3d.md) is ready to be added to the [SceneTree](class_scenetree.md) to be shown.

See also [ImmediateMesh](class_immediatemesh.md), [MeshDataTool](class_meshdatatool.md) and [SurfaceTool](class_surfacetool.md) for procedural geometry generation.

**Note:** Godot uses clockwise [winding order](https://learnopengl.com/Advanced-OpenGL/Face-culling) for front faces of triangle primitive modes.



## Tutorials


- [Procedural geometry using the ArrayMesh](../tutorials/3d/procedural_geometry/arraymesh.md)



## Properties




```text
+-------------------------------------------------+--------------------------------------------------------------------+----------------------------+
| :ref:`BlendShapeMode<enum_Mesh_BlendShapeMode>` | :ref:`blend_shape_mode<class_ArrayMesh_property_blend_shape_mode>` | ``1``                      |
+-------------------------------------------------+--------------------------------------------------------------------+----------------------------+
| :ref:`AABB<class_AABB>`                         | :ref:`custom_aabb<class_ArrayMesh_property_custom_aabb>`           | ``AABB(0, 0, 0, 0, 0, 0)`` |
+-------------------------------------------------+--------------------------------------------------------------------+----------------------------+
| :ref:`ArrayMesh<class_ArrayMesh>`               | :ref:`shadow_mesh<class_ArrayMesh_property_shadow_mesh>`           |                            |
+-------------------------------------------------+--------------------------------------------------------------------+----------------------------+
```




## Methods




```text
+---------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                  | :ref:`add_blend_shape<class_ArrayMesh_method_add_blend_shape>`\ (\ name\: :ref:`StringName<class_StringName>`\ )                                                                                                                                                                                                                                                                      |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                  | :ref:`add_surface_from_arrays<class_ArrayMesh_method_add_surface_from_arrays>`\ (\ primitive\: :ref:`PrimitiveType<enum_Mesh_PrimitiveType>`, arrays\: :ref:`Array<class_Array>`, blend_shapes\: :ref:`Array<class_Array>`\[:ref:`Array<class_Array>`\] = [], lods\: :ref:`Dictionary<class_Dictionary>` = {}, flags\: |bitfield|\[:ref:`ArrayFormat<enum_Mesh_ArrayFormat>`\] = 0\ ) |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                  | :ref:`clear_blend_shapes<class_ArrayMesh_method_clear_blend_shapes>`\ (\ )                                                                                                                                                                                                                                                                                                            |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                  | :ref:`clear_surfaces<class_ArrayMesh_method_clear_surfaces>`\ (\ )                                                                                                                                                                                                                                                                                                                    |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                   | :ref:`get_blend_shape_count<class_ArrayMesh_method_get_blend_shape_count>`\ (\ ) |const|                                                                                                                                                                                                                                                                                              |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`StringName<class_StringName>`                     | :ref:`get_blend_shape_name<class_ArrayMesh_method_get_blend_shape_name>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                                                                                                                                                                                                 |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`                   | :ref:`lightmap_unwrap<class_ArrayMesh_method_lightmap_unwrap>`\ (\ transform\: :ref:`Transform3D<class_Transform3D>`, texel_size\: :ref:`float<class_float>`\ )                                                                                                                                                                                                                       |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                  | :ref:`regen_normal_maps<class_ArrayMesh_method_regen_normal_maps>`\ (\ )                                                                                                                                                                                                                                                                                                              |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                  | :ref:`set_blend_shape_name<class_ArrayMesh_method_set_blend_shape_name>`\ (\ index\: :ref:`int<class_int>`, name\: :ref:`StringName<class_StringName>`\ )                                                                                                                                                                                                                             |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                   | :ref:`surface_find_by_name<class_ArrayMesh_method_surface_find_by_name>`\ (\ name\: :ref:`String<class_String>`\ ) |const|                                                                                                                                                                                                                                                            |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                   | :ref:`surface_get_array_index_len<class_ArrayMesh_method_surface_get_array_index_len>`\ (\ surf_idx\: :ref:`int<class_int>`\ ) |const|                                                                                                                                                                                                                                                |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                   | :ref:`surface_get_array_len<class_ArrayMesh_method_surface_get_array_len>`\ (\ surf_idx\: :ref:`int<class_int>`\ ) |const|                                                                                                                                                                                                                                                            |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |bitfield|\[:ref:`ArrayFormat<enum_Mesh_ArrayFormat>`\] | :ref:`surface_get_format<class_ArrayMesh_method_surface_get_format>`\ (\ surf_idx\: :ref:`int<class_int>`\ ) |const|                                                                                                                                                                                                                                                                  |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                             | :ref:`surface_get_name<class_ArrayMesh_method_surface_get_name>`\ (\ surf_idx\: :ref:`int<class_int>`\ ) |const|                                                                                                                                                                                                                                                                      |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PrimitiveType<enum_Mesh_PrimitiveType>`           | :ref:`surface_get_primitive_type<class_ArrayMesh_method_surface_get_primitive_type>`\ (\ surf_idx\: :ref:`int<class_int>`\ ) |const|                                                                                                                                                                                                                                                  |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                  | :ref:`surface_remove<class_ArrayMesh_method_surface_remove>`\ (\ surf_idx\: :ref:`int<class_int>`\ )                                                                                                                                                                                                                                                                                  |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                  | :ref:`surface_set_name<class_ArrayMesh_method_surface_set_name>`\ (\ surf_idx\: :ref:`int<class_int>`, name\: :ref:`String<class_String>`\ )                                                                                                                                                                                                                                          |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                  | :ref:`surface_update_attribute_region<class_ArrayMesh_method_surface_update_attribute_region>`\ (\ surf_idx\: :ref:`int<class_int>`, offset\: :ref:`int<class_int>`, data\: :ref:`PackedByteArray<class_PackedByteArray>`\ )                                                                                                                                                          |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                  | :ref:`surface_update_skin_region<class_ArrayMesh_method_surface_update_skin_region>`\ (\ surf_idx\: :ref:`int<class_int>`, offset\: :ref:`int<class_int>`, data\: :ref:`PackedByteArray<class_PackedByteArray>`\ )                                                                                                                                                                    |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                  | :ref:`surface_update_vertex_region<class_ArrayMesh_method_surface_update_vertex_region>`\ (\ surf_idx\: :ref:`int<class_int>`, offset\: :ref:`int<class_int>`, data\: :ref:`PackedByteArray<class_PackedByteArray>`\ )                                                                                                                                                                |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_blend_shape_mode**\ (\ value\: [BlendShapeMode](class_mesh.md)\ )
- [BlendShapeMode](class_mesh.md) **get_blend_shape_mode**\ (\ )

The blend shape mode.


----





- |void| **set_custom_aabb**\ (\ value\: [AABB](class_aabb.md)\ )
- [AABB](class_aabb.md) **get_custom_aabb**\ (\ )

Overrides the [AABB](class_aabb.md) with one defined by user for use with frustum culling. Especially useful to avoid unexpected culling when using a shader to offset vertices.


----





- |void| **set_shadow_mesh**\ (\ value\: `ArrayMesh`\ )
- `ArrayMesh` **get_shadow_mesh**\ (\ )

An optional mesh which can be used for rendering shadows and the depth prepass. Can be used to increase performance by supplying a mesh with fused vertices and only vertex position data (without normals, UVs, colors, etc.).

**Note:** This mesh must have exactly the same vertex positions as the source mesh (including the source mesh's LODs, if present). If vertex positions differ, then the mesh will not draw correctly.


----



## Method Descriptions




|void| **add_blend_shape**\ (\ name\: [StringName](class_stringname.md)\ ) `🔗`

Adds name for a blend shape that will be added with `add_surface_from_arrays()`. Must be called before surface is added.


----



|void| **add_surface_from_arrays**\ (\ primitive\: [PrimitiveType](class_mesh.md), arrays\: [Array](class_array.md), blend_shapes\: [Array](class_array.md)\[[Array](class_array.md)\] = [], lods\: [Dictionary](class_dictionary.md) = {}, flags\: |bitfield|\[[ArrayFormat](class_mesh.md)\] = 0\ ) `🔗`

Creates a new surface. [Mesh.get_surface_count()](class_mesh.md) will become the `surf_idx` for this new surface.

Surfaces are created to be rendered using a `primitive`, which may be any of the values defined in [PrimitiveType](class_mesh.md).

The `arrays` argument is an array of arrays. Each of the [Mesh.ARRAY_MAX](class_mesh.md) elements contains an array with some of the mesh data for this surface as described by the corresponding member of [ArrayType](class_mesh.md) or `null` if it is not used by the surface. For example, `arrays[0]` is the array of vertices. That first vertex sub-array is always required; the others are optional. Adding an index array puts this surface into "index mode" where the vertex and other arrays become the sources of data and the index array defines the vertex order. All sub-arrays must have the same length as the vertex array (or be an exact multiple of the vertex array's length, when multiple elements of a sub-array correspond to a single vertex) or be empty, except for [Mesh.ARRAY_INDEX](class_mesh.md) if it is used.

The `blend_shapes` argument is an array of vertex data for each blend shape. Each element is an array of the same structure as `arrays`, but [Mesh.ARRAY_VERTEX](class_mesh.md), [Mesh.ARRAY_NORMAL](class_mesh.md), and [Mesh.ARRAY_TANGENT](class_mesh.md) are set if and only if they are set in `arrays` and all other entries are `null`.

The `lods` argument is a dictionary with [float](class_float.md) keys and [PackedInt32Array](class_packedint32array.md) values. Each entry in the dictionary represents an LOD level of the surface, where the value is the [Mesh.ARRAY_INDEX](class_mesh.md) array to use for the LOD level and the key is roughly proportional to the distance at which the LOD stats being used. I.e., increasing the key of an LOD also increases the distance that the objects has to be from the camera before the LOD is used.

The `flags` argument is the bitwise OR of, as required: One value of [ArrayCustomFormat](class_mesh.md) left shifted by `ARRAY_FORMAT_CUSTOMn_SHIFT` for each custom channel in use, [Mesh.ARRAY_FLAG_USE_DYNAMIC_UPDATE](class_mesh.md), [Mesh.ARRAY_FLAG_USE_8_BONE_WEIGHTS](class_mesh.md), or [Mesh.ARRAY_FLAG_USES_EMPTY_VERTEX_ARRAY](class_mesh.md).

**Note:** When using indices, it is recommended to only use points, lines, or triangles.


----



|void| **clear_blend_shapes**\ (\ ) `🔗`

Removes all blend shapes from this **ArrayMesh**.


----



|void| **clear_surfaces**\ (\ ) `🔗`

Removes all surfaces from this **ArrayMesh**.


----




Returns the number of blend shapes that the **ArrayMesh** holds.


----




Returns the name of the blend shape at this index.


----




Performs a UV unwrap on the **ArrayMesh** to prepare the mesh for lightmapping.


----



|void| **regen_normal_maps**\ (\ ) `🔗`

Regenerates tangents for each of the **ArrayMesh**'s surfaces.


----



|void| **set_blend_shape_name**\ (\ index\: [int](class_int.md), name\: [StringName](class_stringname.md)\ ) `🔗`

Sets the name of the blend shape at this index.


----




Returns the index of the first surface with this name held within this **ArrayMesh**. If none are found, -1 is returned.


----




Returns the length in indices of the index array in the requested surface (see `add_surface_from_arrays()`).


----




Returns the length in vertices of the vertex array in the requested surface (see `add_surface_from_arrays()`).


----



|bitfield|\[[ArrayFormat](class_mesh.md)\] **surface_get_format**\ (\ surf_idx\: [int](class_int.md)\ ) |const| `🔗`

Returns the format mask of the requested surface (see `add_surface_from_arrays()`).


----




Gets the name assigned to this surface.


----




Returns the primitive type of the requested surface (see `add_surface_from_arrays()`).


----



|void| **surface_remove**\ (\ surf_idx\: [int](class_int.md)\ ) `🔗`

Removes the surface at the given index from the Mesh, shifting surfaces with higher index down by one.


----



|void| **surface_set_name**\ (\ surf_idx\: [int](class_int.md), name\: [String](class_string.md)\ ) `🔗`

Sets a name for a given surface.


----



|void| **surface_update_attribute_region**\ (\ surf_idx\: [int](class_int.md), offset\: [int](class_int.md), data\: [PackedByteArray](class_packedbytearray.md)\ ) `🔗`

Updates the attribute buffer of this mesh's surface with the given `data`. The expected data per attribute is 12 or 8 bytes (4 bytes per float, 2 floats per [Vector2](class_vector2.md), and 3 floats per [Vector3](class_vector3.md)) depending on if the mesh is using [Vector3](class_vector3.md) or [Vector2](class_vector2.md) vertices. This value can be determined with [RenderingServer.mesh_surface_get_format_attribute_stride()](class_renderingserver.md).

The starting point of the updates can be changed with `offset`. The value of `offset` should be a multiple of 12 bytes in most cases to align to each attribute.

A [PackedVector3Array](class_packedvector3array.md) of attribute locations can be converted into a [PackedByteArray](class_packedbytearray.md) using [PackedVector3Array.to_byte_array()](class_packedvector3array.md) for use in `data`.


----



|void| **surface_update_skin_region**\ (\ surf_idx\: [int](class_int.md), offset\: [int](class_int.md), data\: [PackedByteArray](class_packedbytearray.md)\ ) `🔗`

Updates the skin buffer of this mesh's surface with the given `data`. The expected data per skin is 12 or 8 bytes (4 bytes per float, 2 floats per [Vector2](class_vector2.md), and 3 floats per [Vector3](class_vector3.md)) depending on if the mesh is using [Vector3](class_vector3.md) or [Vector2](class_vector2.md) vertices. This value can be determined with [RenderingServer.mesh_surface_get_format_skin_stride()](class_renderingserver.md).

The starting point of the updates can be changed with `offset`. The value of `offset` should be a multiple of 12 bytes in most cases to align to each skin.

A [PackedVector3Array](class_packedvector3array.md) of skin locations can be converted into a [PackedByteArray](class_packedbytearray.md) using [PackedVector3Array.to_byte_array()](class_packedvector3array.md) for use in `data`.


----



|void| **surface_update_vertex_region**\ (\ surf_idx\: [int](class_int.md), offset\: [int](class_int.md), data\: [PackedByteArray](class_packedbytearray.md)\ ) `🔗`

Updates the vertex buffer of this mesh's surface with the given `data`. The expected data per vertex is 12 or 8 bytes (4 bytes per float, 2 floats per [Vector2](class_vector2.md), and 3 floats per [Vector3](class_vector3.md)) depending on if the mesh is using [Vector3](class_vector3.md) or [Vector2](class_vector2.md) vertices. This value can be determined with [RenderingServer.mesh_surface_get_format_vertex_stride()](class_renderingserver.md).

The starting point of the updates can be changed with `offset`. The value of `offset` should be a multiple of 12 bytes in most cases to align to each vertex.

A [PackedVector3Array](class_packedvector3array.md) of vertex locations can be converted into a [PackedByteArray](class_packedbytearray.md) using [PackedVector3Array.to_byte_array()](class_packedvector3array.md) for use in `data`.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Mesh](class_mesh.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [MeshInstance3D](class_meshinstance3d.md) · [SceneTree](class_scenetree.md) · [ImmediateMesh](class_immediatemesh.md) · [MeshDataTool](class_meshdatatool.md) · [SurfaceTool](class_surfacetool.md) · [AABB](class_aabb.md) · [StringName](class_stringname.md) · [Array](class_array.md) · [Dictionary](class_dictionary.md) · [int](class_int.md) · [@GlobalScope](class_@globalscope.md) · [Transform3D](class_transform3d.md) · [float](class_float.md) · [String](class_string.md) · [PackedByteArray](class_packedbytearray.md) · [PackedInt32Array](class_packedint32array.md) · [Vector2](class_vector2.md) · [Vector3](class_vector3.md) · [RenderingServer](class_renderingserver.md) · [PackedVector3Array](class_packedvector3array.md)
