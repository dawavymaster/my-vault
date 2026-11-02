---
title: "Godot 4.7 - NavigationObstacle3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "navigation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_navigationobstacle3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_navigationobstacle3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_navigationobstacle3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# NavigationObstacle3D


**Experimental:** This class may be changed or removed in future versions.

**Inherits:** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

3D obstacle used to affect navigation mesh baking or constrain velocities of avoidance controlled agents.



## Description


An obstacle needs a navigation map and outline `vertices` defined to work correctly. The outlines can not cross or overlap and are restricted to a plane projection. This means the y-axis of the vertices is ignored, instead the obstacle's global y-axis position is used for placement. The projected shape is extruded by the obstacles height along the y-axis.

Obstacles can be included in the navigation mesh baking process when `affect_navigation_mesh` is enabled. They do not add walkable geometry, instead their role is to discard other source geometry inside the shape. This can be used to prevent navigation mesh from appearing in unwanted places, e.g. inside "solid" geometry or on top of it. If `carve_navigation_mesh` is enabled the baked shape will not be affected by offsets of the navigation mesh baking, e.g. the agent radius.

With `avoidance_enabled` the obstacle can constrain the avoidance velocities of avoidance using agents. If the obstacle's vertices are wound in clockwise order, avoidance agents will be pushed in by the obstacle, otherwise, avoidance agents will be pushed out. Obstacles using vertices and avoidance can warp to a new position but should not be moved every single frame as each change requires a rebuild of the avoidance map.



## Tutorials


- [Using NavigationObstacles](../tutorials/navigation/navigation_using_navigationobstacles.md)



## Properties




```text
+-----------------------------------------------------+-------------------------------------------------------------------------------------------+--------------------------+
| :ref:`bool<class_bool>`                             | :ref:`affect_navigation_mesh<class_NavigationObstacle3D_property_affect_navigation_mesh>` | ``false``                |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------+--------------------------+
| :ref:`bool<class_bool>`                             | :ref:`avoidance_enabled<class_NavigationObstacle3D_property_avoidance_enabled>`           | ``true``                 |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------+--------------------------+
| :ref:`int<class_int>`                               | :ref:`avoidance_layers<class_NavigationObstacle3D_property_avoidance_layers>`             | ``1``                    |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------+--------------------------+
| :ref:`bool<class_bool>`                             | :ref:`carve_navigation_mesh<class_NavigationObstacle3D_property_carve_navigation_mesh>`   | ``false``                |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------+--------------------------+
| :ref:`float<class_float>`                           | :ref:`height<class_NavigationObstacle3D_property_height>`                                 | ``1.0``                  |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------+--------------------------+
| :ref:`float<class_float>`                           | :ref:`radius<class_NavigationObstacle3D_property_radius>`                                 | ``0.0``                  |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------+--------------------------+
| :ref:`bool<class_bool>`                             | :ref:`use_3d_avoidance<class_NavigationObstacle3D_property_use_3d_avoidance>`             | ``false``                |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------+--------------------------+
| :ref:`Vector3<class_Vector3>`                       | :ref:`velocity<class_NavigationObstacle3D_property_velocity>`                             | ``Vector3(0, 0, 0)``     |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------+--------------------------+
| :ref:`PackedVector3Array<class_PackedVector3Array>` | :ref:`vertices<class_NavigationObstacle3D_property_vertices>`                             | ``PackedVector3Array()`` |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------+--------------------------+
```




## Methods




```text
+-------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`get_avoidance_layer_value<class_NavigationObstacle3D_method_get_avoidance_layer_value>`\ (\ layer_number\: :ref:`int<class_int>`\ ) |const|                          |
+-------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`RID<class_RID>`   | :ref:`get_navigation_map<class_NavigationObstacle3D_method_get_navigation_map>`\ (\ ) |const|                                                                              |
+-------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`RID<class_RID>`   | :ref:`get_rid<class_NavigationObstacle3D_method_get_rid>`\ (\ ) |const|                                                                                                    |
+-------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`set_avoidance_layer_value<class_NavigationObstacle3D_method_set_avoidance_layer_value>`\ (\ layer_number\: :ref:`int<class_int>`, value\: :ref:`bool<class_bool>`\ ) |
+-------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`set_navigation_map<class_NavigationObstacle3D_method_set_navigation_map>`\ (\ navigation_map\: :ref:`RID<class_RID>`\ )                                              |
+-------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_affect_navigation_mesh**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_affect_navigation_mesh**\ (\ )

If enabled and parsed in a navigation mesh baking process the obstacle will discard source geometry inside its `vertices` and `height` defined shape.


----





- |void| **set_avoidance_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_avoidance_enabled**\ (\ )

If `true` the obstacle affects avoidance using agents.


----





- |void| **set_avoidance_layers**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_avoidance_layers**\ (\ )

A bitfield determining the avoidance layers for this obstacle. Agents with a matching bit on the their avoidance mask will avoid this obstacle.


----





- |void| **set_carve_navigation_mesh**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_carve_navigation_mesh**\ (\ )

If enabled the obstacle vertices will carve into the baked navigation mesh with the shape unaffected by additional offsets (e.g. agent radius).

It will still be affected by further postprocessing of the baking process, like edge and polygon simplification.

Requires `affect_navigation_mesh` to be enabled.


----





- |void| **set_height**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_height**\ (\ )

Sets the obstacle height used in 2D avoidance. 2D avoidance using agent's ignore obstacles that are below or above them.


----





- |void| **set_radius**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_radius**\ (\ )

Sets the avoidance radius for the obstacle.


----





- |void| **set_use_3d_avoidance**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_use_3d_avoidance**\ (\ )

If `true` the obstacle affects 3D avoidance using agent's with obstacle `radius`.

If `false` the obstacle affects 2D avoidance using agent's with both obstacle `vertices` as well as obstacle `radius`.


----





- |void| **set_velocity**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_velocity**\ (\ )

Sets the wanted velocity for the obstacle so other agent's can better predict the obstacle if it is moved with a velocity regularly (every frame) instead of warped to a new position. Does only affect avoidance for the obstacles `radius`. Does nothing for the obstacles static vertices.


----





- |void| **set_vertices**\ (\ value\: [PackedVector3Array](class_packedvector3array.md)\ )
- [PackedVector3Array](class_packedvector3array.md) **get_vertices**\ (\ )

The outline vertices of the obstacle. If the vertices are winded in clockwise order agents will be pushed in by the obstacle, else they will be pushed out. Outlines can not be crossed or overlap. Should the vertices using obstacle be warped to a new position agent's can not predict this movement and may get trapped inside the obstacle.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedVector3Array](class_packedvector3array.md) for more details.


----



## Method Descriptions





Returns whether or not the specified layer of the `avoidance_layers` bitmask is enabled, given a `layer_number` between 1 and 32.


----




Returns the [RID](class_rid.md) of the navigation map for this NavigationObstacle node. This function returns always the map set on the NavigationObstacle node and not the map of the abstract obstacle on the NavigationServer. If the obstacle map is changed directly with the NavigationServer API the NavigationObstacle node will not be aware of the map change. Use `set_navigation_map()` to change the navigation map for the NavigationObstacle and also update the obstacle on the NavigationServer.


----




Returns the [RID](class_rid.md) of this obstacle on the [NavigationServer3D](class_navigationserver3d.md).


----



|void| **set_avoidance_layer_value**\ (\ layer_number\: [int](class_int.md), value\: [bool](class_bool.md)\ ) `🔗`

Based on `value`, enables or disables the specified layer in the `avoidance_layers` bitmask, given a `layer_number` between 1 and 32.


----



|void| **set_navigation_map**\ (\ navigation_map\: [RID](class_rid.md)\ ) `🔗`

Sets the [RID](class_rid.md) of the navigation map this NavigationObstacle node should use and also updates the `obstacle` on the NavigationServer.

Related: [Navigation hub](../../Topic%20Hubs/Navigation.md) · [Library index](../../INDEX.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [bool](class_bool.md) · [int](class_int.md) · [float](class_float.md) · [Vector3](class_vector3.md) · [PackedVector3Array](class_packedvector3array.md) · [RID](class_rid.md) · [NavigationServer3D](class_navigationserver3d.md) · [Using NavigationObstacles](../tutorials/navigation/navigation_using_navigationobstacles.md)
