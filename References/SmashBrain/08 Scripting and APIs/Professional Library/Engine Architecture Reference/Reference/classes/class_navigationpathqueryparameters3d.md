---
title: "Godot 4.7 - NavigationPathQueryParameters3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "navigation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_navigationpathqueryparameters3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_navigationpathqueryparameters3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_navigationpathqueryparameters3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# NavigationPathQueryParameters3D


**Experimental:** This class may be changed or removed in future versions.

**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Provides parameters for 3D navigation path queries.



## Description


By changing various properties of this object, such as the start and target position, you can configure path queries to the [NavigationServer3D](class_navigationserver3d.md).



## Tutorials


- [Using NavigationPathQueryObjects](../tutorials/navigation/navigation_using_navigationpathqueryobjects.md)



## Properties




```text
+------------------------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`Array<class_Array>`\[:ref:`RID<class_RID>`\]                                             | :ref:`excluded_regions<class_NavigationPathQueryParameters3D_property_excluded_regions>`                 | ``[]``               |
+------------------------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`Array<class_Array>`\[:ref:`RID<class_RID>`\]                                             | :ref:`included_regions<class_NavigationPathQueryParameters3D_property_included_regions>`                 | ``[]``               |
+------------------------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`RID<class_RID>`                                                                          | :ref:`map<class_NavigationPathQueryParameters3D_property_map>`                                           | ``RID()``            |
+------------------------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+----------------------+
| |bitfield|\[:ref:`PathMetadataFlags<enum_NavigationPathQueryParameters3D_PathMetadataFlags>`\] | :ref:`metadata_flags<class_NavigationPathQueryParameters3D_property_metadata_flags>`                     | ``7``                |
+------------------------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`int<class_int>`                                                                          | :ref:`navigation_layers<class_NavigationPathQueryParameters3D_property_navigation_layers>`               | ``1``                |
+------------------------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`PathPostProcessing<enum_NavigationPathQueryParameters3D_PathPostProcessing>`             | :ref:`path_postprocessing<class_NavigationPathQueryParameters3D_property_path_postprocessing>`           | ``0``                |
+------------------------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                                                                      | :ref:`path_return_max_length<class_NavigationPathQueryParameters3D_property_path_return_max_length>`     | ``0.0``              |
+------------------------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                                                                      | :ref:`path_return_max_radius<class_NavigationPathQueryParameters3D_property_path_return_max_radius>`     | ``0.0``              |
+------------------------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                                                                      | :ref:`path_search_max_distance<class_NavigationPathQueryParameters3D_property_path_search_max_distance>` | ``0.0``              |
+------------------------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`int<class_int>`                                                                          | :ref:`path_search_max_polygons<class_NavigationPathQueryParameters3D_property_path_search_max_polygons>` | ``4096``             |
+------------------------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`PathfindingAlgorithm<enum_NavigationPathQueryParameters3D_PathfindingAlgorithm>`         | :ref:`pathfinding_algorithm<class_NavigationPathQueryParameters3D_property_pathfinding_algorithm>`       | ``0``                |
+------------------------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                                                                      | :ref:`simplify_epsilon<class_NavigationPathQueryParameters3D_property_simplify_epsilon>`                 | ``0.0``              |
+------------------------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`bool<class_bool>`                                                                        | :ref:`simplify_path<class_NavigationPathQueryParameters3D_property_simplify_path>`                       | ``false``            |
+------------------------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`Vector3<class_Vector3>`                                                                  | :ref:`start_position<class_NavigationPathQueryParameters3D_property_start_position>`                     | ``Vector3(0, 0, 0)`` |
+------------------------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`Vector3<class_Vector3>`                                                                  | :ref:`target_position<class_NavigationPathQueryParameters3D_property_target_position>`                   | ``Vector3(0, 0, 0)`` |
+------------------------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+----------------------+
```



----



## Enumerations




enum **PathfindingAlgorithm**: `🔗`




The path query uses the default A\* pathfinding algorithm.


----



enum **PathPostProcessing**: `🔗`




Applies a funnel algorithm to the raw path corridor found by the pathfinding algorithm. This will result in the shortest path possible inside the path corridor. This postprocessing very much depends on the navigation mesh polygon layout and the created corridor. Especially tile- or gridbased layouts can face artificial corners with diagonal movement due to a jagged path corridor imposed by the cell shapes.




Centers every path position in the middle of the traveled navigation mesh polygon edge. This creates better paths for tile- or gridbased layouts that restrict the movement to the cells center.




Applies no postprocessing and returns the raw path corridor as found by the pathfinding algorithm.


----



flags **PathMetadataFlags**: `🔗`




Don't include any additional metadata about the returned path.




Include the type of navigation primitive (region or link) that each point of the path goes through.




Include the [RID](class_rid.md)\ s of the regions and links that each point of the path goes through.




Include the `ObjectID`\ s of the [Object](class_object.md)\ s which manage the regions and links each point of the path goes through.




Include all available metadata about the returned path.


----



## Property Descriptions






- |void| **set_excluded_regions**\ (\ value\: [Array](class_array.md)\[[RID](class_rid.md)\]\ )
- [Array](class_array.md)\[[RID](class_rid.md)\] **get_excluded_regions**\ (\ )

The list of region [RID](class_rid.md)\ s that will be excluded from the path query. Use [NavigationRegion3D.get_rid()](class_navigationregion3d.md) to get the [RID](class_rid.md) associated with a [NavigationRegion3D](class_navigationregion3d.md) node.

**Note:** The returned array is copied and any changes to it will not update the original property value. To update the value you need to modify the returned array, and then set it to the property again.


----





- |void| **set_included_regions**\ (\ value\: [Array](class_array.md)\[[RID](class_rid.md)\]\ )
- [Array](class_array.md)\[[RID](class_rid.md)\] **get_included_regions**\ (\ )

The list of region [RID](class_rid.md)\ s that will be included by the path query. Use [NavigationRegion3D.get_rid()](class_navigationregion3d.md) to get the [RID](class_rid.md) associated with a [NavigationRegion3D](class_navigationregion3d.md) node. If left empty all regions are included. If a region ends up being both included and excluded at the same time it will be excluded.

**Note:** The returned array is copied and any changes to it will not update the original property value. To update the value you need to modify the returned array, and then set it to the property again.


----





- |void| **set_map**\ (\ value\: [RID](class_rid.md)\ )
- [RID](class_rid.md) **get_map**\ (\ )

The navigation map [RID](class_rid.md) used in the path query.


----



|bitfield|\[`PathMetadataFlags`\] **metadata_flags** = `7` `🔗`


- |void| **set_metadata_flags**\ (\ value\: |bitfield|\[`PathMetadataFlags`\]\ )
- |bitfield|\[`PathMetadataFlags`\] **get_metadata_flags**\ (\ )

Additional information to include with the navigation path.


----





- |void| **set_navigation_layers**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_navigation_layers**\ (\ )

The navigation layers the query will use (as a bitmask).


----





- |void| **set_path_postprocessing**\ (\ value\: `PathPostProcessing`\ )
- `PathPostProcessing` **get_path_postprocessing**\ (\ )

The path postprocessing applied to the raw path corridor found by the `pathfinding_algorithm`.


----





- |void| **set_path_return_max_length**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_path_return_max_length**\ (\ )

The maximum allowed length of the returned path in world units. A path will be clipped when going over this length. A value of `0` or below counts as disabled.


----





- |void| **set_path_return_max_radius**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_path_return_max_radius**\ (\ )

The maximum allowed radius in world units that the returned path can be from the path start. The path will be clipped when going over this radius. A value of `0` or below counts as disabled.

**Note:** This will perform a sphere shaped clip operation on the path with the first path position being the sphere's center position.


----





- |void| **set_path_search_max_distance**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_path_search_max_distance**\ (\ )

The maximum distance a searched polygon can be away from the start polygon before the pathfinding cancels the search for a path to the (possibly unreachable or very far away) target position polygon. In this case the pathfinding resets and builds a path from the start polygon to the polygon that was found closest to the target position so far. A value of `0` or below counts as unlimited. In case of unlimited the pathfinding will search all polygons connected with the start polygon until either the target position polygon is found or all available polygon search options are exhausted.


----





- |void| **set_path_search_max_polygons**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_path_search_max_polygons**\ (\ )

The maximum number of polygons that are searched before the pathfinding cancels the search for a path to the (possibly unreachable or very far away) target position polygon. In this case the pathfinding resets and builds a path from the start polygon to the polygon that was found closest to the target position so far. A value of `0` or below counts as unlimited. In case of unlimited the pathfinding will search all polygons connected with the start polygon until either the target position polygon is found or all available polygon search options are exhausted.


----





- |void| **set_pathfinding_algorithm**\ (\ value\: `PathfindingAlgorithm`\ )
- `PathfindingAlgorithm` **get_pathfinding_algorithm**\ (\ )

The pathfinding algorithm used in the path query.


----





- |void| **set_simplify_epsilon**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_simplify_epsilon**\ (\ )

The path simplification amount in worlds units.


----





- |void| **set_simplify_path**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_simplify_path**\ (\ )

If `true` a simplified version of the path will be returned with less critical path points removed. The simplification amount is controlled by `simplify_epsilon`. The simplification uses a variant of Ramer-Douglas-Peucker algorithm for curve point decimation.

Path simplification can be helpful to mitigate various path following issues that can arise with certain agent types and script behaviors. E.g. "steering" agents or avoidance in "open fields".


----





- |void| **set_start_position**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_start_position**\ (\ )

The pathfinding start position in global coordinates.


----





- |void| **set_target_position**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_target_position**\ (\ )

The pathfinding target position in global coordinates.

Related: [Navigation hub](../../Topic%20Hubs/Navigation.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [NavigationServer3D](class_navigationserver3d.md) · [Array](class_array.md) · [RID](class_rid.md) · [int](class_int.md) · [float](class_float.md) · [bool](class_bool.md) · [Vector3](class_vector3.md) · [NavigationRegion3D](class_navigationregion3d.md) · [Using NavigationPathQueryObjects](../tutorials/navigation/navigation_using_navigationpathqueryobjects.md)
