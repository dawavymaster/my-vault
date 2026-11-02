---
title: "Godot 4.7 - NavigationMesh"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "navigation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_navigationmesh.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_navigationmesh.rst) · [Unmodified local source](../../Source%20Files/classes/class_navigationmesh.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# NavigationMesh


**Experimental:** This class may be changed or removed in future versions.

**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A navigation mesh that defines traversable areas and obstacles.



## Description


A navigation mesh is a collection of polygons that define which areas of an environment are traversable to aid agents in pathfinding through complicated spaces.



## Tutorials


- [Using NavigationMeshes](../tutorials/navigation/navigation_using_navigationmeshes.md)

- [3D Navigation Demo](https://godotengine.org/asset-library/asset/2743)



## Properties




```text
+---------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`float<class_float>`                                           | :ref:`agent_height<class_NavigationMesh_property_agent_height>`                                         | ``1.5``                             |
+---------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`float<class_float>`                                           | :ref:`agent_max_climb<class_NavigationMesh_property_agent_max_climb>`                                   | ``0.25``                            |
+---------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`float<class_float>`                                           | :ref:`agent_max_slope<class_NavigationMesh_property_agent_max_slope>`                                   | ``45.0``                            |
+---------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`float<class_float>`                                           | :ref:`agent_radius<class_NavigationMesh_property_agent_radius>`                                         | ``0.5``                             |
+---------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`float<class_float>`                                           | :ref:`border_size<class_NavigationMesh_property_border_size>`                                           | ``0.0``                             |
+---------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`float<class_float>`                                           | :ref:`cell_height<class_NavigationMesh_property_cell_height>`                                           | ``0.25``                            |
+---------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`float<class_float>`                                           | :ref:`cell_size<class_NavigationMesh_property_cell_size>`                                               | ``0.25``                            |
+---------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`float<class_float>`                                           | :ref:`detail_sample_distance<class_NavigationMesh_property_detail_sample_distance>`                     | ``6.0``                             |
+---------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`float<class_float>`                                           | :ref:`detail_sample_max_error<class_NavigationMesh_property_detail_sample_max_error>`                   | ``1.0``                             |
+---------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`float<class_float>`                                           | :ref:`edge_max_error<class_NavigationMesh_property_edge_max_error>`                                     | ``1.3``                             |
+---------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`float<class_float>`                                           | :ref:`edge_max_length<class_NavigationMesh_property_edge_max_length>`                                   | ``0.0``                             |
+---------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`AABB<class_AABB>`                                             | :ref:`filter_baking_aabb<class_NavigationMesh_property_filter_baking_aabb>`                             | ``AABB(0, 0, 0, 0, 0, 0)``          |
+---------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Vector3<class_Vector3>`                                       | :ref:`filter_baking_aabb_offset<class_NavigationMesh_property_filter_baking_aabb_offset>`               | ``Vector3(0, 0, 0)``                |
+---------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`bool<class_bool>`                                             | :ref:`filter_ledge_spans<class_NavigationMesh_property_filter_ledge_spans>`                             | ``false``                           |
+---------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`bool<class_bool>`                                             | :ref:`filter_low_hanging_obstacles<class_NavigationMesh_property_filter_low_hanging_obstacles>`         | ``false``                           |
+---------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`bool<class_bool>`                                             | :ref:`filter_walkable_low_height_spans<class_NavigationMesh_property_filter_walkable_low_height_spans>` | ``false``                           |
+---------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`                                               | :ref:`geometry_collision_mask<class_NavigationMesh_property_geometry_collision_mask>`                   | ``4294967295``                      |
+---------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`ParsedGeometryType<enum_NavigationMesh_ParsedGeometryType>`   | :ref:`geometry_parsed_geometry_type<class_NavigationMesh_property_geometry_parsed_geometry_type>`       | ``2``                               |
+---------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`SourceGeometryMode<enum_NavigationMesh_SourceGeometryMode>`   | :ref:`geometry_source_geometry_mode<class_NavigationMesh_property_geometry_source_geometry_mode>`       | ``0``                               |
+---------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StringName<class_StringName>`                                 | :ref:`geometry_source_group_name<class_NavigationMesh_property_geometry_source_group_name>`             | ``&"navigation_mesh_source_group"`` |
+---------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`float<class_float>`                                           | :ref:`region_merge_size<class_NavigationMesh_property_region_merge_size>`                               | ``20.0``                            |
+---------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`float<class_float>`                                           | :ref:`region_min_size<class_NavigationMesh_property_region_min_size>`                                   | ``2.0``                             |
+---------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`SamplePartitionType<enum_NavigationMesh_SamplePartitionType>` | :ref:`sample_partition_type<class_NavigationMesh_property_sample_partition_type>`                       | ``0``                               |
+---------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`float<class_float>`                                           | :ref:`vertices_per_polygon<class_NavigationMesh_property_vertices_per_polygon>`                         | ``6.0``                             |
+---------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------+-------------------------------------+
```




## Methods




```text
+-----------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`add_polygon<class_NavigationMesh_method_add_polygon>`\ (\ polygon\: :ref:`PackedInt32Array<class_PackedInt32Array>`\ )                                       |
+-----------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`clear<class_NavigationMesh_method_clear>`\ (\ )                                                                                                              |
+-----------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`clear_polygons<class_NavigationMesh_method_clear_polygons>`\ (\ )                                                                                            |
+-----------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`create_from_mesh<class_NavigationMesh_method_create_from_mesh>`\ (\ mesh\: :ref:`Mesh<class_Mesh>`\ )                                                        |
+-----------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                             | :ref:`get_collision_mask_value<class_NavigationMesh_method_get_collision_mask_value>`\ (\ layer_number\: :ref:`int<class_int>`\ ) |const|                          |
+-----------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedInt32Array<class_PackedInt32Array>`     | :ref:`get_polygon<class_NavigationMesh_method_get_polygon>`\ (\ idx\: :ref:`int<class_int>`\ )                                                                     |
+-----------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                               | :ref:`get_polygon_count<class_NavigationMesh_method_get_polygon_count>`\ (\ ) |const|                                                                              |
+-----------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedVector3Array<class_PackedVector3Array>` | :ref:`get_vertices<class_NavigationMesh_method_get_vertices>`\ (\ ) |const|                                                                                        |
+-----------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`set_collision_mask_value<class_NavigationMesh_method_set_collision_mask_value>`\ (\ layer_number\: :ref:`int<class_int>`, value\: :ref:`bool<class_bool>`\ ) |
+-----------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`set_vertices<class_NavigationMesh_method_set_vertices>`\ (\ vertices\: :ref:`PackedVector3Array<class_PackedVector3Array>`\ )                                |
+-----------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **SamplePartitionType**: `🔗`




Watershed partitioning. Generally the best choice if you precompute the navigation mesh, use this if you have large open areas.




Monotone partitioning. Use this if you want fast navigation mesh generation.




Layer partitioning. Good choice to use for tiled navigation mesh with medium and small sized tiles.




Represents the size of the `SamplePartitionType` enum.


----



enum **ParsedGeometryType**: `🔗`




Parses mesh instances as geometry. This includes [MeshInstance3D](class_meshinstance3d.md), [CSGShape3D](class_csgshape3d.md), and [GridMap](class_gridmap.md) nodes.




Parses [StaticBody3D](class_staticbody3d.md) colliders as geometry. The collider should be in any of the layers specified by `geometry_collision_mask`.




Both `PARSED_GEOMETRY_MESH_INSTANCES` and `PARSED_GEOMETRY_STATIC_COLLIDERS`.




Represents the size of the `ParsedGeometryType` enum.


----



enum **SourceGeometryMode**: `🔗`




Scans the child nodes of the root node recursively for geometry.




Scans nodes in a group and their child nodes recursively for geometry. The group is specified by `geometry_source_group_name`.




Uses nodes in a group for geometry. The group is specified by `geometry_source_group_name`.




Represents the size of the `SourceGeometryMode` enum.


----



## Property Descriptions






- |void| **set_agent_height**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_agent_height**\ (\ )

The minimum floor to ceiling height that will still allow the floor area to be considered walkable.

**Note:** While baking, this value will be rounded up to the nearest multiple of `cell_height`.


----





- |void| **set_agent_max_climb**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_agent_max_climb**\ (\ )

The minimum ledge height that is considered to still be traversable.

**Note:** While baking, this value will be rounded down to the nearest multiple of `cell_height`.


----





- |void| **set_agent_max_slope**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_agent_max_slope**\ (\ )

The maximum slope that is considered walkable, in degrees.


----





- |void| **set_agent_radius**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_agent_radius**\ (\ )

The distance to erode/shrink the walkable area of the heightfield away from obstructions.

**Note:** While baking, this value will be rounded up to the nearest multiple of `cell_size`.

**Note:** The radius must be equal or higher than `0.0`. If the radius is `0.0`, it won't be possible to fix invalid outline overlaps and other precision errors during the baking process. As a result, some obstacles may be excluded incorrectly from the final navigation mesh, or may delete the navigation mesh's polygons.


----





- |void| **set_border_size**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_border_size**\ (\ )

The size of the non-navigable border around the bake bounding area.

In conjunction with the `filter_baking_aabb` and a `edge_max_error` value at `1.0` or below the border size can be used to bake tile aligned navigation meshes without the tile edges being shrunk by `agent_radius`.

**Note:** If this value is not `0.0`, it will be rounded up to the nearest multiple of `cell_size` during baking.


----





- |void| **set_cell_height**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_cell_height**\ (\ )

The cell height used to rasterize the navigation mesh vertices on the Y axis. Must match with the cell height on the navigation map.


----





- |void| **set_cell_size**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_cell_size**\ (\ )

The cell size used to rasterize the navigation mesh vertices on the XZ plane. Must match with the cell size on the navigation map.


----





- |void| **set_detail_sample_distance**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_detail_sample_distance**\ (\ )

The sampling distance to use when generating the detail mesh, in cell unit.


----





- |void| **set_detail_sample_max_error**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_detail_sample_max_error**\ (\ )

The maximum distance the detail mesh surface should deviate from heightfield, in cell unit.


----





- |void| **set_edge_max_error**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_edge_max_error**\ (\ )

The maximum distance a simplified contour's border edges should deviate the original raw contour.


----





- |void| **set_edge_max_length**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_edge_max_length**\ (\ )

The maximum allowed length for contour edges along the border of the mesh. A value of `0.0` disables this feature.

**Note:** While baking, this value will be rounded up to the nearest multiple of `cell_size`.


----





- |void| **set_filter_baking_aabb**\ (\ value\: [AABB](class_aabb.md)\ )
- [AABB](class_aabb.md) **get_filter_baking_aabb**\ (\ )

If the baking [AABB](class_aabb.md) has a volume the navigation mesh baking will be restricted to its enclosing area.


----





- |void| **set_filter_baking_aabb_offset**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_filter_baking_aabb_offset**\ (\ )

The position offset applied to the `filter_baking_aabb` [AABB](class_aabb.md).


----





- |void| **set_filter_ledge_spans**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_filter_ledge_spans**\ (\ )

If `true`, marks spans that are ledges as non-walkable.


----





- |void| **set_filter_low_hanging_obstacles**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_filter_low_hanging_obstacles**\ (\ )

If `true`, marks non-walkable spans as walkable if their maximum is within `agent_max_climb` of a walkable neighbor.


----





- |void| **set_filter_walkable_low_height_spans**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_filter_walkable_low_height_spans**\ (\ )

If `true`, marks walkable spans as not walkable if the clearance above the span is less than `agent_height`.


----





- |void| **set_collision_mask**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_collision_mask**\ (\ )

The physics layers to scan for static colliders.

Only used when `geometry_parsed_geometry_type` is `PARSED_GEOMETRY_STATIC_COLLIDERS` or `PARSED_GEOMETRY_BOTH`.


----





- |void| **set_parsed_geometry_type**\ (\ value\: `ParsedGeometryType`\ )
- `ParsedGeometryType` **get_parsed_geometry_type**\ (\ )

Determines which type of nodes will be parsed as geometry.


----





- |void| **set_source_geometry_mode**\ (\ value\: `SourceGeometryMode`\ )
- `SourceGeometryMode` **get_source_geometry_mode**\ (\ )

The source of the geometry used when baking.


----





- |void| **set_source_group_name**\ (\ value\: [StringName](class_stringname.md)\ )
- [StringName](class_stringname.md) **get_source_group_name**\ (\ )

The name of the group to scan for geometry.

Only used when `geometry_source_geometry_mode` is `SOURCE_GEOMETRY_GROUPS_WITH_CHILDREN` or `SOURCE_GEOMETRY_GROUPS_EXPLICIT`.


----





- |void| **set_region_merge_size**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_region_merge_size**\ (\ )

Any regions with a size smaller than this will be merged with larger regions if possible.

**Note:** This value will be squared to calculate the number of cells. For example, a value of 20 will set the number of cells to 400.


----





- |void| **set_region_min_size**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_region_min_size**\ (\ )

The minimum size of a region for it to be created.

**Note:** This value will be squared to calculate the minimum number of cells allowed to form isolated island areas. For example, a value of 8 will set the number of cells to 64.


----





- |void| **set_sample_partition_type**\ (\ value\: `SamplePartitionType`\ )
- `SamplePartitionType` **get_sample_partition_type**\ (\ )

Partitioning algorithm for creating the navigation mesh polys.


----





- |void| **set_vertices_per_polygon**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_vertices_per_polygon**\ (\ )

The maximum number of vertices allowed for polygons generated during the contour to polygon conversion process.


----



## Method Descriptions




|void| **add_polygon**\ (\ polygon\: [PackedInt32Array](class_packedint32array.md)\ ) `🔗`

Adds a polygon using the indices of the vertices you get when calling `get_vertices()`.


----



|void| **clear**\ (\ ) `🔗`

Clears the internal arrays for vertices and polygon indices.


----



|void| **clear_polygons**\ (\ ) `🔗`

Clears the array of polygons, but it doesn't clear the array of vertices.


----



|void| **create_from_mesh**\ (\ mesh\: [Mesh](class_mesh.md)\ ) `🔗`

Initializes the navigation mesh by setting the vertices and indices according to a [Mesh](class_mesh.md).

**Note:** The given `mesh` must be of type [Mesh.PRIMITIVE_TRIANGLES](class_mesh.md) and have an index array.


----




Returns whether or not the specified layer of the `geometry_collision_mask` is enabled, given a `layer_number` between 1 and 32.


----




Returns a [PackedInt32Array](class_packedint32array.md) containing the indices of the vertices of a created polygon.


----




Returns the number of polygons in the navigation mesh.


----




Returns a [PackedVector3Array](class_packedvector3array.md) containing all the vertices being used to create the polygons.


----



|void| **set_collision_mask_value**\ (\ layer_number\: [int](class_int.md), value\: [bool](class_bool.md)\ ) `🔗`

Based on `value`, enables or disables the specified layer in the `geometry_collision_mask`, given a `layer_number` between 1 and 32.


----



|void| **set_vertices**\ (\ vertices\: [PackedVector3Array](class_packedvector3array.md)\ ) `🔗`

Sets the vertices that can be then indexed to create polygons with the `add_polygon()` method.

Related: [Navigation hub](../../Topic%20Hubs/Navigation.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [float](class_float.md) · [AABB](class_aabb.md) · [Vector3](class_vector3.md) · [bool](class_bool.md) · [int](class_int.md) · [StringName](class_stringname.md) · [PackedInt32Array](class_packedint32array.md) · [Mesh](class_mesh.md) · [PackedVector3Array](class_packedvector3array.md) · [MeshInstance3D](class_meshinstance3d.md) · [CSGShape3D](class_csgshape3d.md) · [GridMap](class_gridmap.md) · [StaticBody3D](class_staticbody3d.md) · [Using navigation meshes](../tutorials/navigation/navigation_using_navigationmeshes.md)
