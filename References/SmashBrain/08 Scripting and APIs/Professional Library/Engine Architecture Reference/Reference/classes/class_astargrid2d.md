---
title: "Godot 4.7 - AStarGrid2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "navigation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_astargrid2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_astargrid2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_astargrid2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AStarGrid2D


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

An implementation of A\* for finding the shortest path between two points on a partial 2D grid.



## Description


**AStarGrid2D** is a variant of [AStar2D](class_astar2d.md) that is specialized for partial 2D grids. It is simpler to use because it doesn't require you to manually create points and connect them together. This class also supports multiple types of heuristics, modes for diagonal movement, and a jumping mode to speed up calculations.

To use **AStarGrid2D**, you only need to set the `region` of the grid, optionally set the `cell_size`, and then call the `update()` method:




```gdscript
var astar_grid = AStarGrid2D.new()
astar_grid.region = Rect2i(0, 0, 32, 32)
astar_grid.cell_size = Vector2(16, 16)
astar_grid.update()
print(astar_grid.get_id_path(Vector2i(0, 0), Vector2i(3, 4))) # Prints [(0, 0), (1, 1), (2, 2), (3, 3), (3, 4)]
print(astar_grid.get_point_path(Vector2i(0, 0), Vector2i(3, 4))) # Prints [(0, 0), (16, 16), (32, 32), (48, 48), (48, 64)]
```


```csharp
AStarGrid2D astarGrid = new AStarGrid2D();
astarGrid.Region = new Rect2I(0, 0, 32, 32);
astarGrid.CellSize = new Vector2I(16, 16);
astarGrid.Update();
GD.Print(astarGrid.GetIdPath(Vector2I.Zero, new Vector2I(3, 4))); // Prints [(0, 0), (1, 1), (2, 2), (3, 3), (3, 4)]
GD.Print(astarGrid.GetPointPath(Vector2I.Zero, new Vector2I(3, 4))); // Prints [(0, 0), (16, 16), (32, 32), (48, 48), (48, 64)]
```

To remove a point from the pathfinding grid, it must be set as "solid" with `set_point_solid()`.



## Tutorials


- [Grid-based Navigation with AStarGrid2D Demo](https://godotengine.org/asset-library/asset/2723)



## Properties




```text
+----------------------------------------------------+------------------------------------------------------------------------------------------+------------------------+
| :ref:`CellShape<enum_AStarGrid2D_CellShape>`       | :ref:`cell_shape<class_AStarGrid2D_property_cell_shape>`                                 | ``0``                  |
+----------------------------------------------------+------------------------------------------------------------------------------------------+------------------------+
| :ref:`Vector2<class_Vector2>`                      | :ref:`cell_size<class_AStarGrid2D_property_cell_size>`                                   | ``Vector2(1, 1)``      |
+----------------------------------------------------+------------------------------------------------------------------------------------------+------------------------+
| :ref:`Heuristic<enum_AStarGrid2D_Heuristic>`       | :ref:`default_compute_heuristic<class_AStarGrid2D_property_default_compute_heuristic>`   | ``0``                  |
+----------------------------------------------------+------------------------------------------------------------------------------------------+------------------------+
| :ref:`Heuristic<enum_AStarGrid2D_Heuristic>`       | :ref:`default_estimate_heuristic<class_AStarGrid2D_property_default_estimate_heuristic>` | ``0``                  |
+----------------------------------------------------+------------------------------------------------------------------------------------------+------------------------+
| :ref:`DiagonalMode<enum_AStarGrid2D_DiagonalMode>` | :ref:`diagonal_mode<class_AStarGrid2D_property_diagonal_mode>`                           | ``0``                  |
+----------------------------------------------------+------------------------------------------------------------------------------------------+------------------------+
| :ref:`bool<class_bool>`                            | :ref:`jumping_enabled<class_AStarGrid2D_property_jumping_enabled>`                       | ``false``              |
+----------------------------------------------------+------------------------------------------------------------------------------------------+------------------------+
| :ref:`Vector2<class_Vector2>`                      | :ref:`offset<class_AStarGrid2D_property_offset>`                                         | ``Vector2(0, 0)``      |
+----------------------------------------------------+------------------------------------------------------------------------------------------+------------------------+
| :ref:`Rect2i<class_Rect2i>`                        | :ref:`region<class_AStarGrid2D_property_region>`                                         | ``Rect2i(0, 0, 0, 0)`` |
+----------------------------------------------------+------------------------------------------------------------------------------------------+------------------------+
| :ref:`Vector2i<class_Vector2i>`                    | :ref:`size<class_AStarGrid2D_property_size>`                                             | ``Vector2i(0, 0)``     |
+----------------------------------------------------+------------------------------------------------------------------------------------------+------------------------+
```




## Methods




```text
+------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                        | :ref:`_compute_cost<class_AStarGrid2D_private_method__compute_cost>`\ (\ from_id\: :ref:`Vector2i<class_Vector2i>`, to_id\: :ref:`Vector2i<class_Vector2i>`\ ) |virtual| |const|                               |
+------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                        | :ref:`_estimate_cost<class_AStarGrid2D_private_method__estimate_cost>`\ (\ from_id\: :ref:`Vector2i<class_Vector2i>`, end_id\: :ref:`Vector2i<class_Vector2i>`\ ) |virtual| |const|                            |
+------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`clear<class_AStarGrid2D_method_clear>`\ (\ )                                                                                                                                                             |
+------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`fill_solid_region<class_AStarGrid2D_method_fill_solid_region>`\ (\ region\: :ref:`Rect2i<class_Rect2i>`, solid\: :ref:`bool<class_bool>` = true\ )                                                       |
+------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`fill_weight_scale_region<class_AStarGrid2D_method_fill_weight_scale_region>`\ (\ region\: :ref:`Rect2i<class_Rect2i>`, weight_scale\: :ref:`float<class_float>`\ )                                       |
+------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Vector2i<class_Vector2i>`\]     | :ref:`get_id_path<class_AStarGrid2D_method_get_id_path>`\ (\ from_id\: :ref:`Vector2i<class_Vector2i>`, to_id\: :ref:`Vector2i<class_Vector2i>`, allow_partial_path\: :ref:`bool<class_bool>` = false\ )       |
+------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Dictionary<class_Dictionary>`\] | :ref:`get_point_data_in_region<class_AStarGrid2D_method_get_point_data_in_region>`\ (\ region\: :ref:`Rect2i<class_Rect2i>`\ ) |const|                                                                         |
+------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedVector2Array<class_PackedVector2Array>`              | :ref:`get_point_path<class_AStarGrid2D_method_get_point_path>`\ (\ from_id\: :ref:`Vector2i<class_Vector2i>`, to_id\: :ref:`Vector2i<class_Vector2i>`, allow_partial_path\: :ref:`bool<class_bool>` = false\ ) |
+------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`                                    | :ref:`get_point_position<class_AStarGrid2D_method_get_point_position>`\ (\ id\: :ref:`Vector2i<class_Vector2i>`\ ) |const|                                                                                     |
+------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                        | :ref:`get_point_weight_scale<class_AStarGrid2D_method_get_point_weight_scale>`\ (\ id\: :ref:`Vector2i<class_Vector2i>`\ ) |const|                                                                             |
+------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`is_dirty<class_AStarGrid2D_method_is_dirty>`\ (\ ) |const|                                                                                                                                               |
+------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`is_in_bounds<class_AStarGrid2D_method_is_in_bounds>`\ (\ x\: :ref:`int<class_int>`, y\: :ref:`int<class_int>`\ ) |const|                                                                                 |
+------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`is_in_boundsv<class_AStarGrid2D_method_is_in_boundsv>`\ (\ id\: :ref:`Vector2i<class_Vector2i>`\ ) |const|                                                                                               |
+------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`is_point_solid<class_AStarGrid2D_method_is_point_solid>`\ (\ id\: :ref:`Vector2i<class_Vector2i>`\ ) |const|                                                                                             |
+------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`set_point_solid<class_AStarGrid2D_method_set_point_solid>`\ (\ id\: :ref:`Vector2i<class_Vector2i>`, solid\: :ref:`bool<class_bool>` = true\ )                                                           |
+------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`set_point_weight_scale<class_AStarGrid2D_method_set_point_weight_scale>`\ (\ id\: :ref:`Vector2i<class_Vector2i>`, weight_scale\: :ref:`float<class_float>`\ )                                           |
+------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`update<class_AStarGrid2D_method_update>`\ (\ )                                                                                                                                                           |
+------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **Heuristic**: `🔗`




The [Euclidean heuristic](https://en.wikipedia.org/wiki/Euclidean_distance) to be used for the pathfinding using the following formula:


```text
dx = abs(to_id.x - from_id.x)
dy = abs(to_id.y - from_id.y)
result = sqrt(dx * dx + dy * dy)
```

**Note:** This is also the internal heuristic used in [AStar3D](class_astar3d.md) and [AStar2D](class_astar2d.md) by default (with the inclusion of possible z-axis coordinate).




The [Manhattan heuristic](https://en.wikipedia.org/wiki/Taxicab_geometry) to be used for the pathfinding using the following formula:


```text
dx = abs(to_id.x - from_id.x)
dy = abs(to_id.y - from_id.y)
result = dx + dy
```

**Note:** This heuristic is intended to be used with 4-side orthogonal movements, provided by setting the `diagonal_mode` to `DIAGONAL_MODE_NEVER`.




The Octile heuristic to be used for the pathfinding using the following formula:


```text
dx = abs(to_id.x - from_id.x)
dy = abs(to_id.y - from_id.y)
f = sqrt(2) - 1
result = (dx < dy) ? f * dx + dy : f * dy + dx;
```




The [Chebyshev heuristic](https://en.wikipedia.org/wiki/Chebyshev_distance) to be used for the pathfinding using the following formula:


```text
dx = abs(to_id.x - from_id.x)
dy = abs(to_id.y - from_id.y)
result = max(dx, dy)
```




Represents the size of the `Heuristic` enum.


----



enum **DiagonalMode**: `🔗`




The pathfinding algorithm will ignore solid neighbors around the target cell and allow passing using diagonals.




The pathfinding algorithm will ignore all diagonals and the way will be always orthogonal.




The pathfinding algorithm will avoid using diagonals if at least two obstacles have been placed around the neighboring cells of the specific path segment.




The pathfinding algorithm will avoid using diagonals if any obstacle has been placed around the neighboring cells of the specific path segment.




Represents the size of the `DiagonalMode` enum.


----



enum **CellShape**: `🔗`




Rectangular cell shape.




Diamond cell shape (for isometric look). Cell coordinates layout where the horizontal axis goes up-right, and the vertical one goes down-right.




Diamond cell shape (for isometric look). Cell coordinates layout where the horizontal axis goes down-right, and the vertical one goes down-left.




Represents the size of the `CellShape` enum.


----



## Property Descriptions






- |void| **set_cell_shape**\ (\ value\: `CellShape`\ )
- `CellShape` **get_cell_shape**\ (\ )

The cell shape. Affects how the positions are placed in the grid. If changed, `update()` needs to be called before finding the next path.


----





- |void| **set_cell_size**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_cell_size**\ (\ )

The size of the point cell which will be applied to calculate the resulting point position returned by `get_point_path()`. If changed, `update()` needs to be called before finding the next path.


----





- |void| **set_default_compute_heuristic**\ (\ value\: `Heuristic`\ )
- `Heuristic` **get_default_compute_heuristic**\ (\ )

The default `Heuristic` which will be used to calculate the cost between two points if `_compute_cost()` was not overridden.


----





- |void| **set_default_estimate_heuristic**\ (\ value\: `Heuristic`\ )
- `Heuristic` **get_default_estimate_heuristic**\ (\ )

The default `Heuristic` which will be used to calculate the cost between the point and the end point if `_estimate_cost()` was not overridden.


----





- |void| **set_diagonal_mode**\ (\ value\: `DiagonalMode`\ )
- `DiagonalMode` **get_diagonal_mode**\ (\ )

A specific `DiagonalMode` mode which will force the path to avoid or accept the specified diagonals.


----





- |void| **set_jumping_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_jumping_enabled**\ (\ )

Enables or disables jumping to skip up the intermediate points and speeds up the searching algorithm.

**Note:** Currently, toggling it on disables the consideration of weight scaling in pathfinding.


----





- |void| **set_offset**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_offset**\ (\ )

The offset of the grid which will be applied to calculate the resulting point position returned by `get_point_path()`. If changed, `update()` needs to be called before finding the next path.


----





- |void| **set_region**\ (\ value\: [Rect2i](class_rect2i.md)\ )
- [Rect2i](class_rect2i.md) **get_region**\ (\ )

The region of grid cells available for pathfinding. If changed, `update()` needs to be called before finding the next path.


----





- |void| **set_size**\ (\ value\: [Vector2i](class_vector2i.md)\ )
- [Vector2i](class_vector2i.md) **get_size**\ (\ )

**Deprecated:** Use `region` instead.

The size of the grid (number of cells of size `cell_size` on each axis). If changed, `update()` needs to be called before finding the next path.


----



## Method Descriptions





Called when computing the cost between two connected points.

Note that this function is hidden in the default **AStarGrid2D** class.


----




Called when estimating the cost between a point and the path's ending point.

Note that this function is hidden in the default **AStarGrid2D** class.


----



|void| **clear**\ (\ ) `🔗`

Clears the grid and sets the `region` to `Rect2i(0, 0, 0, 0)`.


----



|void| **fill_solid_region**\ (\ region\: [Rect2i](class_rect2i.md), solid\: [bool](class_bool.md) = true\ ) `🔗`

Fills the given `region` on the grid with the specified value for the solid flag.

**Note:** Calling `update()` is not needed after the call of this function.


----



|void| **fill_weight_scale_region**\ (\ region\: [Rect2i](class_rect2i.md), weight_scale\: [float](class_float.md)\ ) `🔗`

Fills the given `region` on the grid with the specified value for the weight scale.

**Note:** Calling `update()` is not needed after the call of this function.


----




Returns an array with the IDs of the points that form the path found by AStar2D between the given points. The array is ordered from the starting point to the ending point of the path.

If `from_id` point is disabled, returns an empty array (even if `from_id == to_id`).

If `from_id` point is not disabled, there is no valid path to the target, and `allow_partial_path` is `true`, returns a path to the point closest to the target that can be reached.

**Note:** When `allow_partial_path` is `true` and `to_id` is solid the search may take an unusually long time to finish.


----




Returns an array of dictionaries with point data (`id`: [Vector2i](class_vector2i.md), `position`: [Vector2](class_vector2.md), `solid`: [bool](class_bool.md), `weight_scale`: [float](class_float.md)) within a `region`.


----




Returns an array with the points that are in the path found by **AStarGrid2D** between the given points. The array is ordered from the starting point to the ending point of the path.

If `from_id` point is disabled, returns an empty array (even if `from_id == to_id`).

If `from_id` point is not disabled, there is no valid path to the target, and `allow_partial_path` is `true`, returns a path to the point closest to the target that can be reached.

**Note:** This method is not thread-safe; it can only be used from a single [Thread](class_thread.md) at a given time. Consider using [Mutex](class_mutex.md) to ensure exclusive access to one thread to avoid race conditions.

Additionally, when `allow_partial_path` is `true` and `to_id` is solid the search may take an unusually long time to finish.


----




Returns the position of the point associated with the given `id`.


----




Returns the weight scale of the point associated with the given `id`.


----




Indicates that the grid parameters were changed and `update()` needs to be called.


----




Returns `true` if the `x` and `y` is a valid grid coordinate (id), i.e. if it is inside `region`. Equivalent to `region.has_point(Vector2i(x, y))`.


----




Returns `true` if the `id` vector is a valid grid coordinate, i.e. if it is inside `region`. Equivalent to `region.has_point(id)`.


----




Returns `true` if a point is disabled for pathfinding. By default, all points are enabled.


----



|void| **set_point_solid**\ (\ id\: [Vector2i](class_vector2i.md), solid\: [bool](class_bool.md) = true\ ) `🔗`

Disables or enables the specified point for pathfinding. Useful for making an obstacle. By default, all points are enabled.

**Note:** Calling `update()` is not needed after the call of this function.


----



|void| **set_point_weight_scale**\ (\ id\: [Vector2i](class_vector2i.md), weight_scale\: [float](class_float.md)\ ) `🔗`

Sets the `weight_scale` for the point with the given `id`. The `weight_scale` is multiplied by the result of `_compute_cost()` when determining the overall cost of traveling across a segment from a neighboring point to this point.

**Note:** Calling `update()` is not needed after the call of this function.


----



|void| **update**\ (\ ) `🔗`

Updates the internal state of the grid according to the parameters to prepare it to search the path. Needs to be called if parameters like `region`, `cell_size` or `offset` are changed. `is_dirty()` will return `true` if this is the case and this needs to be called.

**Note:** All point data (solidity and weight scale) will be cleared.

Related: [Navigation hub](../../Topic%20Hubs/Navigation.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [AStar2D](class_astar2d.md) · [Vector2](class_vector2.md) · [bool](class_bool.md) · [Rect2i](class_rect2i.md) · [Vector2i](class_vector2i.md) · [float](class_float.md) · [Array](class_array.md) · [Dictionary](class_dictionary.md) · [PackedVector2Array](class_packedvector2array.md) · [int](class_int.md) · [AStar3D](class_astar3d.md) · [Thread](class_thread.md) · [Mutex](class_mutex.md)
