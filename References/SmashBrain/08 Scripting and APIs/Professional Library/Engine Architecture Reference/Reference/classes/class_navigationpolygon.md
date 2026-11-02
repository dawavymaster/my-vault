---
title: "Godot 4.7 - NavigationPolygon"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "navigation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_navigationpolygon.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_navigationpolygon.rst) · [Unmodified local source](../../Source%20Files/classes/class_navigationpolygon.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# NavigationPolygon


**Experimental:** This class may be changed or removed in future versions.

**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A 2D navigation mesh that describes a traversable surface for pathfinding.



## Description


A navigation mesh can be created either by baking it with the help of the [NavigationServer2D](class_navigationserver2d.md), or by adding vertices and convex polygon indices arrays manually.

To bake a navigation mesh at least one outline needs to be added that defines the outer bounds of the baked area.




```gdscript
var new_navigation_mesh = NavigationPolygon.new()
var bounding_outline = PackedVector2Array([Vector2(0, 0), Vector2(0, 50), Vector2(50, 50), Vector2(50, 0)])
new_navigation_mesh.add_outline(bounding_outline)
NavigationServer2D.bake_from_source_geometry_data(new_navigation_mesh, NavigationMeshSourceGeometryData2D.new());
$NavigationRegion2D.navigation_polygon = new_navigation_mesh
```


```csharp
var newNavigationMesh = new NavigationPolygon();
Vector2[] boundingOutline = [new Vector2(0, 0), new Vector2(0, 50), new Vector2(50, 50), new Vector2(50, 0)];
newNavigationMesh.AddOutline(boundingOutline);
NavigationServer2D.BakeFromSourceGeometryData(newNavigationMesh, new NavigationMeshSourceGeometryData2D());
GetNode<NavigationRegion2D>("NavigationRegion2D").NavigationPolygon = newNavigationMesh;
```

Adding vertices and polygon indices manually.




```gdscript
var new_navigation_mesh = NavigationPolygon.new()
var new_vertices = PackedVector2Array([Vector2(0, 0), Vector2(0, 50), Vector2(50, 50), Vector2(50, 0)])
new_navigation_mesh.vertices = new_vertices
var new_polygon_indices = PackedInt32Array([0, 1, 2, 3])
new_navigation_mesh.add_polygon(new_polygon_indices)
$NavigationRegion2D.navigation_polygon = new_navigation_mesh
```


```csharp
var newNavigationMesh = new NavigationPolygon();
Vector2[] newVertices = [new Vector2(0, 0), new Vector2(0, 50), new Vector2(50, 50), new Vector2(50, 0)];
newNavigationMesh.Vertices = newVertices;
int[] newPolygonIndices = [0, 1, 2, 3];
newNavigationMesh.AddPolygon(newPolygonIndices);
GetNode<NavigationRegion2D>("NavigationRegion2D").NavigationPolygon = newNavigationMesh;
```



## Tutorials


- [Using NavigationMeshes](../tutorials/navigation/navigation_using_navigationmeshes.md)

- [Navigation Polygon 2D Demo](https://godotengine.org/asset-library/asset/2722)



## Properties




```text
+------------------------------------------------------------------------+------------------------------------------------------------------------------------------------+-------------------------------------------------+
| :ref:`float<class_float>`                                              | :ref:`agent_radius<class_NavigationPolygon_property_agent_radius>`                             | ``10.0``                                        |
+------------------------------------------------------------------------+------------------------------------------------------------------------------------------------+-------------------------------------------------+
| :ref:`Rect2<class_Rect2>`                                              | :ref:`baking_rect<class_NavigationPolygon_property_baking_rect>`                               | ``Rect2(0, 0, 0, 0)``                           |
+------------------------------------------------------------------------+------------------------------------------------------------------------------------------------+-------------------------------------------------+
| :ref:`Vector2<class_Vector2>`                                          | :ref:`baking_rect_offset<class_NavigationPolygon_property_baking_rect_offset>`                 | ``Vector2(0, 0)``                               |
+------------------------------------------------------------------------+------------------------------------------------------------------------------------------------+-------------------------------------------------+
| :ref:`float<class_float>`                                              | :ref:`border_size<class_NavigationPolygon_property_border_size>`                               | ``0.0``                                         |
+------------------------------------------------------------------------+------------------------------------------------------------------------------------------------+-------------------------------------------------+
| :ref:`float<class_float>`                                              | :ref:`cell_size<class_NavigationPolygon_property_cell_size>`                                   | ``1.0``                                         |
+------------------------------------------------------------------------+------------------------------------------------------------------------------------------------+-------------------------------------------------+
| :ref:`int<class_int>`                                                  | :ref:`parsed_collision_mask<class_NavigationPolygon_property_parsed_collision_mask>`           | ``4294967295``                                  |
+------------------------------------------------------------------------+------------------------------------------------------------------------------------------------+-------------------------------------------------+
| :ref:`ParsedGeometryType<enum_NavigationPolygon_ParsedGeometryType>`   | :ref:`parsed_geometry_type<class_NavigationPolygon_property_parsed_geometry_type>`             | ``2``                                           |
+------------------------------------------------------------------------+------------------------------------------------------------------------------------------------+-------------------------------------------------+
| :ref:`SamplePartitionType<enum_NavigationPolygon_SamplePartitionType>` | :ref:`sample_partition_type<class_NavigationPolygon_property_sample_partition_type>`           | ``0``                                           |
+------------------------------------------------------------------------+------------------------------------------------------------------------------------------------+-------------------------------------------------+
| :ref:`StringName<class_StringName>`                                    | :ref:`source_geometry_group_name<class_NavigationPolygon_property_source_geometry_group_name>` | ``&"navigation_polygon_source_geometry_group"`` |
+------------------------------------------------------------------------+------------------------------------------------------------------------------------------------+-------------------------------------------------+
| :ref:`SourceGeometryMode<enum_NavigationPolygon_SourceGeometryMode>`   | :ref:`source_geometry_mode<class_NavigationPolygon_property_source_geometry_mode>`             | ``0``                                           |
+------------------------------------------------------------------------+------------------------------------------------------------------------------------------------+-------------------------------------------------+
```




## Methods




```text
+-----------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`add_outline<class_NavigationPolygon_method_add_outline>`\ (\ outline\: :ref:`PackedVector2Array<class_PackedVector2Array>`\ )                                                  |
+-----------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`add_outline_at_index<class_NavigationPolygon_method_add_outline_at_index>`\ (\ outline\: :ref:`PackedVector2Array<class_PackedVector2Array>`, index\: :ref:`int<class_int>`\ ) |
+-----------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`add_polygon<class_NavigationPolygon_method_add_polygon>`\ (\ polygon\: :ref:`PackedInt32Array<class_PackedInt32Array>`\ )                                                      |
+-----------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`clear<class_NavigationPolygon_method_clear>`\ (\ )                                                                                                                             |
+-----------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`clear_outlines<class_NavigationPolygon_method_clear_outlines>`\ (\ )                                                                                                           |
+-----------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`clear_polygons<class_NavigationPolygon_method_clear_polygons>`\ (\ )                                                                                                           |
+-----------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`NavigationMesh<class_NavigationMesh>`         | :ref:`get_navigation_mesh<class_NavigationPolygon_method_get_navigation_mesh>`\ (\ )                                                                                                 |
+-----------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedVector2Array<class_PackedVector2Array>` | :ref:`get_outline<class_NavigationPolygon_method_get_outline>`\ (\ idx\: :ref:`int<class_int>`\ ) |const|                                                                            |
+-----------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                               | :ref:`get_outline_count<class_NavigationPolygon_method_get_outline_count>`\ (\ ) |const|                                                                                             |
+-----------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                             | :ref:`get_parsed_collision_mask_value<class_NavigationPolygon_method_get_parsed_collision_mask_value>`\ (\ layer_number\: :ref:`int<class_int>`\ ) |const|                           |
+-----------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedInt32Array<class_PackedInt32Array>`     | :ref:`get_polygon<class_NavigationPolygon_method_get_polygon>`\ (\ idx\: :ref:`int<class_int>`\ )                                                                                    |
+-----------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                               | :ref:`get_polygon_count<class_NavigationPolygon_method_get_polygon_count>`\ (\ ) |const|                                                                                             |
+-----------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedVector2Array<class_PackedVector2Array>` | :ref:`get_vertices<class_NavigationPolygon_method_get_vertices>`\ (\ ) |const|                                                                                                       |
+-----------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`make_polygons_from_outlines<class_NavigationPolygon_method_make_polygons_from_outlines>`\ (\ )                                                                                 |
+-----------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`remove_outline<class_NavigationPolygon_method_remove_outline>`\ (\ idx\: :ref:`int<class_int>`\ )                                                                              |
+-----------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`set_outline<class_NavigationPolygon_method_set_outline>`\ (\ idx\: :ref:`int<class_int>`, outline\: :ref:`PackedVector2Array<class_PackedVector2Array>`\ )                     |
+-----------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`set_parsed_collision_mask_value<class_NavigationPolygon_method_set_parsed_collision_mask_value>`\ (\ layer_number\: :ref:`int<class_int>`, value\: :ref:`bool<class_bool>`\ )  |
+-----------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`set_vertices<class_NavigationPolygon_method_set_vertices>`\ (\ vertices\: :ref:`PackedVector2Array<class_PackedVector2Array>`\ )                                               |
+-----------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **SamplePartitionType**: `🔗`




Convex partitioning that results in a navigation mesh with convex polygons.




Triangulation partitioning that results in a navigation mesh with triangle polygons.




Represents the size of the `SamplePartitionType` enum.


----



enum **ParsedGeometryType**: `🔗`




Parses mesh instances as obstruction geometry. This includes [Polygon2D](class_polygon2d.md), [MeshInstance2D](class_meshinstance2d.md), [MultiMeshInstance2D](https://docs.godotengine.org/en/4.7/classes/class_multimeshinstance2d.html), and [TileMap](class_tilemap.md) nodes.

Meshes are only parsed when they use a 2D vertices surface format.




Parses [StaticBody2D](class_staticbody2d.md) and [TileMap](class_tilemap.md) colliders as obstruction geometry. The collider should be in any of the layers specified by `parsed_collision_mask`.




Both `PARSED_GEOMETRY_MESH_INSTANCES` and `PARSED_GEOMETRY_STATIC_COLLIDERS`.




Represents the size of the `ParsedGeometryType` enum.


----



enum **SourceGeometryMode**: `🔗`




Scans the child nodes of the root node recursively for geometry.




Scans nodes in a group and their child nodes recursively for geometry. The group is specified by `source_geometry_group_name`.




Uses nodes in a group for geometry. The group is specified by `source_geometry_group_name`.




Represents the size of the `SourceGeometryMode` enum.


----



## Property Descriptions






- |void| **set_agent_radius**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_agent_radius**\ (\ )

The distance to erode/shrink the walkable surface when baking the navigation mesh.

**Note:** The radius must be equal or higher than `0.0`. If the radius is `0.0`, it won't be possible to fix invalid outline overlaps and other precision errors during the baking process. As a result, some obstacles may be excluded incorrectly from the final navigation mesh, or may delete the navigation mesh's polygons.


----





- |void| **set_baking_rect**\ (\ value\: [Rect2](class_rect2.md)\ )
- [Rect2](class_rect2.md) **get_baking_rect**\ (\ )

If the baking [Rect2](class_rect2.md) has an area the navigation mesh baking will be restricted to its enclosing area.


----





- |void| **set_baking_rect_offset**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_baking_rect_offset**\ (\ )

The position offset applied to the `baking_rect` [Rect2](class_rect2.md).


----





- |void| **set_border_size**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_border_size**\ (\ )

The size of the non-navigable border around the bake bounding area defined by the `baking_rect` [Rect2](class_rect2.md).

In conjunction with the `baking_rect` the border size can be used to bake tile aligned navigation meshes without the tile edges being shrunk by `agent_radius`.


----





- |void| **set_cell_size**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_cell_size**\ (\ )

The cell size used to rasterize the navigation mesh vertices. Must match with the cell size on the navigation map.


----





- |void| **set_parsed_collision_mask**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_parsed_collision_mask**\ (\ )

The physics layers to scan for static colliders.

Only used when `parsed_geometry_type` is `PARSED_GEOMETRY_STATIC_COLLIDERS` or `PARSED_GEOMETRY_BOTH`.


----





- |void| **set_parsed_geometry_type**\ (\ value\: `ParsedGeometryType`\ )
- `ParsedGeometryType` **get_parsed_geometry_type**\ (\ )

Determines which type of nodes will be parsed as geometry.


----





- |void| **set_sample_partition_type**\ (\ value\: `SamplePartitionType`\ )
- `SamplePartitionType` **get_sample_partition_type**\ (\ )

Partitioning algorithm for creating the navigation mesh polys.


----





- |void| **set_source_geometry_group_name**\ (\ value\: [StringName](class_stringname.md)\ )
- [StringName](class_stringname.md) **get_source_geometry_group_name**\ (\ )

The group name of nodes that should be parsed for baking source geometry.

Only used when `source_geometry_mode` is `SOURCE_GEOMETRY_GROUPS_WITH_CHILDREN` or `SOURCE_GEOMETRY_GROUPS_EXPLICIT`.


----





- |void| **set_source_geometry_mode**\ (\ value\: `SourceGeometryMode`\ )
- `SourceGeometryMode` **get_source_geometry_mode**\ (\ )

The source of the geometry used when baking.


----



## Method Descriptions




|void| **add_outline**\ (\ outline\: [PackedVector2Array](class_packedvector2array.md)\ ) `🔗`

Appends a [PackedVector2Array](class_packedvector2array.md) that contains the vertices of an outline to the internal array that contains all the outlines.


----



|void| **add_outline_at_index**\ (\ outline\: [PackedVector2Array](class_packedvector2array.md), index\: [int](class_int.md)\ ) `🔗`

Adds a [PackedVector2Array](class_packedvector2array.md) that contains the vertices of an outline to the internal array that contains all the outlines at a fixed position.


----



|void| **add_polygon**\ (\ polygon\: [PackedInt32Array](class_packedint32array.md)\ ) `🔗`

Adds a polygon using the indices of the vertices you get when calling `get_vertices()`.


----



|void| **clear**\ (\ ) `🔗`

Clears the internal arrays for vertices and polygon indices.


----



|void| **clear_outlines**\ (\ ) `🔗`

Clears the array of the outlines, but it doesn't clear the vertices and the polygons that were created by them.


----



|void| **clear_polygons**\ (\ ) `🔗`

Clears the array of polygons, but it doesn't clear the array of outlines and vertices.


----




Returns the [NavigationMesh](class_navigationmesh.md) resulting from this navigation polygon. This navigation mesh can be used to update the navigation mesh of a region with the [NavigationServer3D.region_set_navigation_mesh()](class_navigationserver3d.md) API directly.


----




Returns a [PackedVector2Array](class_packedvector2array.md) containing the vertices of an outline that was created in the editor or by script.


----




Returns the number of outlines that were created in the editor or by script.


----




Returns whether or not the specified layer of the `parsed_collision_mask` is enabled, given a `layer_number` between 1 and 32.


----




Returns a [PackedInt32Array](class_packedint32array.md) containing the indices of the vertices of a created polygon.


----




Returns the count of all polygons.


----




Returns a [PackedVector2Array](class_packedvector2array.md) containing all the vertices being used to create the polygons.


----



|void| **make_polygons_from_outlines**\ (\ ) `🔗`

**Deprecated:** Use [NavigationServer2D.parse_source_geometry_data()](class_navigationserver2d.md) and [NavigationServer2D.bake_from_source_geometry_data()](class_navigationserver2d.md) instead.

Creates polygons from the outlines added in the editor or by script.


----



|void| **remove_outline**\ (\ idx\: [int](class_int.md)\ ) `🔗`

Removes an outline created in the editor or by script. You have to call `make_polygons_from_outlines()` for the polygons to update.


----



|void| **set_outline**\ (\ idx\: [int](class_int.md), outline\: [PackedVector2Array](class_packedvector2array.md)\ ) `🔗`

Changes an outline created in the editor or by script. You have to call `make_polygons_from_outlines()` for the polygons to update.


----



|void| **set_parsed_collision_mask_value**\ (\ layer_number\: [int](class_int.md), value\: [bool](class_bool.md)\ ) `🔗`

Based on `value`, enables or disables the specified layer in the `parsed_collision_mask`, given a `layer_number` between 1 and 32.


----



|void| **set_vertices**\ (\ vertices\: [PackedVector2Array](class_packedvector2array.md)\ ) `🔗`

Sets the vertices that can be then indexed to create polygons with the `add_polygon()` method.

Related: [Navigation hub](../../Topic%20Hubs/Navigation.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [NavigationServer2D](class_navigationserver2d.md) · [float](class_float.md) · [Rect2](class_rect2.md) · [Vector2](class_vector2.md) · [int](class_int.md) · [StringName](class_stringname.md) · [PackedVector2Array](class_packedvector2array.md) · [PackedInt32Array](class_packedint32array.md) · [NavigationMesh](class_navigationmesh.md) · [bool](class_bool.md) · [Polygon2D](class_polygon2d.md) · [MeshInstance2D](class_meshinstance2d.md) · [TileMap](class_tilemap.md) · [StaticBody2D](class_staticbody2d.md) · [NavigationServer3D](class_navigationserver3d.md) · [Using navigation meshes](../tutorials/navigation/navigation_using_navigationmeshes.md)
