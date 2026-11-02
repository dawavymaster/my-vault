---
title: "Godot 4.7 - NavigationRegion2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "navigation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_navigationregion2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_navigationregion2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_navigationregion2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# NavigationRegion2D


**Experimental:** This class may be changed or removed in future versions.

**Inherits:** [Node2D](class_node2d.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A traversable 2D region that [NavigationAgent2D](class_navigationagent2d.md)\ s can use for pathfinding.



## Description


A traversable 2D region based on a [NavigationPolygon](class_navigationpolygon.md) that [NavigationAgent2D](class_navigationagent2d.md)\ s can use for pathfinding.

Two regions can be connected to each other if they share a similar edge. You can set the minimum distance between two vertices required to connect two edges by using [NavigationServer2D.map_set_edge_connection_margin()](class_navigationserver2d.md).

**Note:** Overlapping two regions' navigation polygons is not enough for connecting two regions. They must share a similar edge.

The pathfinding cost of entering a region from another region can be controlled with the `enter_cost` value.

**Note:** This value is not added to the path cost when the start position is already inside this region.

The pathfinding cost of traveling distances inside this region can be controlled with the `travel_cost` multiplier.

**Note:** This node caches changes to its properties, so if you make changes to the underlying region [RID](class_rid.md) in [NavigationServer2D](class_navigationserver2d.md), they will not be reflected in this node's properties.



## Tutorials


- [Using NavigationRegions](../tutorials/navigation/navigation_using_navigationregions.md)



## Properties




```text
+---------------------------------------------------+-------------------------------------------------------------------------------------+----------+
| :ref:`bool<class_bool>`                           | :ref:`enabled<class_NavigationRegion2D_property_enabled>`                           | ``true`` |
+---------------------------------------------------+-------------------------------------------------------------------------------------+----------+
| :ref:`float<class_float>`                         | :ref:`enter_cost<class_NavigationRegion2D_property_enter_cost>`                     | ``0.0``  |
+---------------------------------------------------+-------------------------------------------------------------------------------------+----------+
| :ref:`int<class_int>`                             | :ref:`navigation_layers<class_NavigationRegion2D_property_navigation_layers>`       | ``1``    |
+---------------------------------------------------+-------------------------------------------------------------------------------------+----------+
| :ref:`NavigationPolygon<class_NavigationPolygon>` | :ref:`navigation_polygon<class_NavigationRegion2D_property_navigation_polygon>`     |          |
+---------------------------------------------------+-------------------------------------------------------------------------------------+----------+
| :ref:`float<class_float>`                         | :ref:`travel_cost<class_NavigationRegion2D_property_travel_cost>`                   | ``1.0``  |
+---------------------------------------------------+-------------------------------------------------------------------------------------+----------+
| :ref:`bool<class_bool>`                           | :ref:`use_edge_connections<class_NavigationRegion2D_property_use_edge_connections>` | ``true`` |
+---------------------------------------------------+-------------------------------------------------------------------------------------+----------+
```




## Methods




```text
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`bake_navigation_polygon<class_NavigationRegion2D_method_bake_navigation_polygon>`\ (\ on_thread\: :ref:`bool<class_bool>` = true\ )                                  |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Rect2<class_Rect2>` | :ref:`get_bounds<class_NavigationRegion2D_method_get_bounds>`\ (\ ) |const|                                                                                                |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`   | :ref:`get_navigation_layer_value<class_NavigationRegion2D_method_get_navigation_layer_value>`\ (\ layer_number\: :ref:`int<class_int>`\ ) |const|                          |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`RID<class_RID>`     | :ref:`get_navigation_map<class_NavigationRegion2D_method_get_navigation_map>`\ (\ ) |const|                                                                                |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`RID<class_RID>`     | :ref:`get_region_rid<class_NavigationRegion2D_method_get_region_rid>`\ (\ ) |const|                                                                                        |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`RID<class_RID>`     | :ref:`get_rid<class_NavigationRegion2D_method_get_rid>`\ (\ ) |const|                                                                                                      |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`   | :ref:`is_baking<class_NavigationRegion2D_method_is_baking>`\ (\ ) |const|                                                                                                  |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_navigation_layer_value<class_NavigationRegion2D_method_set_navigation_layer_value>`\ (\ layer_number\: :ref:`int<class_int>`, value\: :ref:`bool<class_bool>`\ ) |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_navigation_map<class_NavigationRegion2D_method_set_navigation_map>`\ (\ navigation_map\: :ref:`RID<class_RID>`\ )                                                |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**bake_finished**\ (\ ) `🔗`

Emitted when a navigation polygon bake operation is completed.


----



**navigation_polygon_changed**\ (\ ) `🔗`

Emitted when the used navigation polygon is replaced or changes to the internals of the current navigation polygon are committed.


----



## Property Descriptions






- |void| **set_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_enabled**\ (\ )

Determines if the **NavigationRegion2D** is enabled or disabled.


----





- |void| **set_enter_cost**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_enter_cost**\ (\ )

When pathfinding enters this region's navigation mesh from another regions navigation mesh the `enter_cost` value is added to the path distance for determining the shortest path.


----





- |void| **set_navigation_layers**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_navigation_layers**\ (\ )

A bitfield determining all navigation layers the region belongs to. These navigation layers can be checked upon when requesting a path with [NavigationServer2D.map_get_path()](class_navigationserver2d.md).


----





- |void| **set_navigation_polygon**\ (\ value\: [NavigationPolygon](class_navigationpolygon.md)\ )
- [NavigationPolygon](class_navigationpolygon.md) **get_navigation_polygon**\ (\ )

The [NavigationPolygon](class_navigationpolygon.md) resource to use.


----





- |void| **set_travel_cost**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_travel_cost**\ (\ )

When pathfinding moves inside this region's navigation mesh the traveled distances are multiplied with `travel_cost` for determining the shortest path.


----





- |void| **set_use_edge_connections**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_use_edge_connections**\ (\ )

If enabled the navigation region will use edge connections to connect with other navigation regions within proximity of the navigation map edge connection margin.


----



## Method Descriptions




|void| **bake_navigation_polygon**\ (\ on_thread\: [bool](class_bool.md) = true\ ) `🔗`

Bakes the [NavigationPolygon](class_navigationpolygon.md). If `on_thread` is set to `true` (default), the baking is done on a separate thread.


----




Returns the axis-aligned rectangle for the region's transformed navigation mesh.


----




Returns whether or not the specified layer of the `navigation_layers` bitmask is enabled, given a `layer_number` between 1 and 32.


----




Returns the current navigation map [RID](class_rid.md) used by this region.


----




**Deprecated:** Use `get_rid()` instead.

Returns the [RID](class_rid.md) of this region on the [NavigationServer2D](class_navigationserver2d.md).


----




Returns the [RID](class_rid.md) of this region on the [NavigationServer2D](class_navigationserver2d.md). Combined with [NavigationServer2D.map_get_closest_point_owner()](class_navigationserver2d.md) can be used to identify the **NavigationRegion2D** closest to a point on the merged navigation map.


----




Returns `true` when the [NavigationPolygon](class_navigationpolygon.md) is being baked on a background thread.


----



|void| **set_navigation_layer_value**\ (\ layer_number\: [int](class_int.md), value\: [bool](class_bool.md)\ ) `🔗`

Based on `value`, enables or disables the specified layer in the `navigation_layers` bitmask, given a `layer_number` between 1 and 32.


----



|void| **set_navigation_map**\ (\ navigation_map\: [RID](class_rid.md)\ ) `🔗`

Sets the [RID](class_rid.md) of the navigation map this region should use. By default the region will automatically join the [World2D](https://docs.godotengine.org/en/4.7/classes/class_world2d.html) default navigation map so this function is only required to override the default map.

Related: [Navigation hub](../../Topic%20Hubs/Navigation.md) · [Library index](../../INDEX.md) · [Node2D](class_node2d.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [NavigationAgent2D](class_navigationagent2d.md) · [NavigationPolygon](class_navigationpolygon.md) · [NavigationServer2D](class_navigationserver2d.md) · [RID](class_rid.md) · [bool](class_bool.md) · [float](class_float.md) · [int](class_int.md) · [Rect2](class_rect2.md) · [Using NavigationRegions](../tutorials/navigation/navigation_using_navigationregions.md)
