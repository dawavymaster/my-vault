---
title: "Godot 4.7 - NavigationLink3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "navigation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_navigationlink3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_navigationlink3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_navigationlink3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# NavigationLink3D


**Experimental:** This class may be changed or removed in future versions.

**Inherits:** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A link between two positions on [NavigationRegion3D](class_navigationregion3d.md)\ s that agents can be routed through.



## Description


A link between two positions on [NavigationRegion3D](class_navigationregion3d.md)\ s that agents can be routed through. These positions can be on the same [NavigationRegion3D](class_navigationregion3d.md) or on two different ones. Links are useful to express navigation methods other than traveling along the surface of the navigation mesh, such as ziplines, teleporters, or gaps that can be jumped across.



## Tutorials


- [Using NavigationLinks](../tutorials/navigation/navigation_using_navigationlinks.md)



## Properties




```text
+-------------------------------+-----------------------------------------------------------------------------+----------------------+
| :ref:`bool<class_bool>`       | :ref:`bidirectional<class_NavigationLink3D_property_bidirectional>`         | ``true``             |
+-------------------------------+-----------------------------------------------------------------------------+----------------------+
| :ref:`bool<class_bool>`       | :ref:`enabled<class_NavigationLink3D_property_enabled>`                     | ``true``             |
+-------------------------------+-----------------------------------------------------------------------------+----------------------+
| :ref:`Vector3<class_Vector3>` | :ref:`end_position<class_NavigationLink3D_property_end_position>`           | ``Vector3(0, 0, 0)`` |
+-------------------------------+-----------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`     | :ref:`enter_cost<class_NavigationLink3D_property_enter_cost>`               | ``0.0``              |
+-------------------------------+-----------------------------------------------------------------------------+----------------------+
| :ref:`int<class_int>`         | :ref:`navigation_layers<class_NavigationLink3D_property_navigation_layers>` | ``1``                |
+-------------------------------+-----------------------------------------------------------------------------+----------------------+
| :ref:`Vector3<class_Vector3>` | :ref:`start_position<class_NavigationLink3D_property_start_position>`       | ``Vector3(0, 0, 0)`` |
+-------------------------------+-----------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`     | :ref:`travel_cost<class_NavigationLink3D_property_travel_cost>`             | ``1.0``              |
+-------------------------------+-----------------------------------------------------------------------------+----------------------+
```




## Methods




```text
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>` | :ref:`get_global_end_position<class_NavigationLink3D_method_get_global_end_position>`\ (\ ) |const|                                                                      |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>` | :ref:`get_global_start_position<class_NavigationLink3D_method_get_global_start_position>`\ (\ ) |const|                                                                  |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`       | :ref:`get_navigation_layer_value<class_NavigationLink3D_method_get_navigation_layer_value>`\ (\ layer_number\: :ref:`int<class_int>`\ ) |const|                          |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`RID<class_RID>`         | :ref:`get_navigation_map<class_NavigationLink3D_method_get_navigation_map>`\ (\ ) |const|                                                                                |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`RID<class_RID>`         | :ref:`get_rid<class_NavigationLink3D_method_get_rid>`\ (\ ) |const|                                                                                                      |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`set_global_end_position<class_NavigationLink3D_method_set_global_end_position>`\ (\ position\: :ref:`Vector3<class_Vector3>`\ )                                    |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`set_global_start_position<class_NavigationLink3D_method_set_global_start_position>`\ (\ position\: :ref:`Vector3<class_Vector3>`\ )                                |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`set_navigation_layer_value<class_NavigationLink3D_method_set_navigation_layer_value>`\ (\ layer_number\: :ref:`int<class_int>`, value\: :ref:`bool<class_bool>`\ ) |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`set_navigation_map<class_NavigationLink3D_method_set_navigation_map>`\ (\ navigation_map\: :ref:`RID<class_RID>`\ )                                                |
+-------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_bidirectional**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_bidirectional**\ (\ )

Whether this link can be traveled in both directions or only from `start_position` to `end_position`.


----





- |void| **set_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_enabled**\ (\ )

Whether this link is currently active. If `false`, [NavigationServer3D.map_get_path()](class_navigationserver3d.md) will ignore this link.


----





- |void| **set_end_position**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_end_position**\ (\ )

Ending position of the link.

This position will search out the nearest polygon in the navigation mesh to attach to.

The distance the link will search is controlled by [NavigationServer3D.map_set_link_connection_radius()](class_navigationserver3d.md).


----





- |void| **set_enter_cost**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_enter_cost**\ (\ )

When pathfinding enters this link from another regions navigation mesh the `enter_cost` value is added to the path distance for determining the shortest path.


----





- |void| **set_navigation_layers**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_navigation_layers**\ (\ )

A bitfield determining all navigation layers the link belongs to. These navigation layers will be checked when requesting a path with [NavigationServer3D.map_get_path()](class_navigationserver3d.md).


----





- |void| **set_start_position**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_start_position**\ (\ )

Starting position of the link.

This position will search out the nearest polygon in the navigation mesh to attach to.

The distance the link will search is controlled by [NavigationServer3D.map_set_link_connection_radius()](class_navigationserver3d.md).


----





- |void| **set_travel_cost**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_travel_cost**\ (\ )

When pathfinding moves along the link the traveled distance is multiplied with `travel_cost` for determining the shortest path.


----



## Method Descriptions





Returns the `end_position` that is relative to the link as a global position.


----




Returns the `start_position` that is relative to the link as a global position.


----




Returns whether or not the specified layer of the `navigation_layers` bitmask is enabled, given a `layer_number` between 1 and 32.


----




Returns the current navigation map [RID](class_rid.md) used by this link.


----




Returns the [RID](class_rid.md) of this link on the [NavigationServer3D](class_navigationserver3d.md).


----



|void| **set_global_end_position**\ (\ position\: [Vector3](class_vector3.md)\ ) `🔗`

Sets the `end_position` that is relative to the link from a global `position`.


----



|void| **set_global_start_position**\ (\ position\: [Vector3](class_vector3.md)\ ) `🔗`

Sets the `start_position` that is relative to the link from a global `position`.


----



|void| **set_navigation_layer_value**\ (\ layer_number\: [int](class_int.md), value\: [bool](class_bool.md)\ ) `🔗`

Based on `value`, enables or disables the specified layer in the `navigation_layers` bitmask, given a `layer_number` between 1 and 32.


----



|void| **set_navigation_map**\ (\ navigation_map\: [RID](class_rid.md)\ ) `🔗`

Sets the [RID](class_rid.md) of the navigation map this link should use. By default the link will automatically join the [World3D](https://docs.godotengine.org/en/4.7/classes/class_world3d.html) default navigation map so this function is only required to override the default map.

Related: [Navigation hub](../../Topic%20Hubs/Navigation.md) · [Library index](../../INDEX.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [NavigationRegion3D](class_navigationregion3d.md) · [bool](class_bool.md) · [Vector3](class_vector3.md) · [float](class_float.md) · [int](class_int.md) · [RID](class_rid.md) · [NavigationServer3D](class_navigationserver3d.md) · [Using NavigationLinks](../tutorials/navigation/navigation_using_navigationlinks.md)
