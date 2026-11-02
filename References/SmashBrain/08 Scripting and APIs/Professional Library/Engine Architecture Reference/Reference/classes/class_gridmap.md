---
title: "Godot 4.7 - GridMap"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_gridmap.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_gridmap.rst) · [Unmodified local source](../../Source%20Files/classes/class_gridmap.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# GridMap


**Inherits:** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

Node for 3D tile-based maps.



## Description


GridMap lets you place meshes on a grid interactively. It works both from the editor and from scripts, which can help you create in-game level editors.

GridMaps use a [MeshLibrary](class_meshlibrary.md) which contains a list of tiles. Each tile is a mesh with materials plus optional collision and navigation shapes.

A GridMap contains a collection of cells. Each grid cell refers to a tile in the [MeshLibrary](class_meshlibrary.md). All cells in the map have the same dimensions.

Internally, a GridMap is split into a sparse collection of octants for efficient rendering and physics processing. Every octant has the same dimensions and can contain several cells.

**Note:** GridMap doesn't extend [VisualInstance3D](class_visualinstance3d.md) and therefore can't be hidden or cull masked based on [VisualInstance3D.layers](class_visualinstance3d.md). If you make a light not affect the first layer, the whole GridMap won't be lit by the light in question.



## Tutorials


- [Using gridmaps](../tutorials/3d/using_gridmaps.md)

- [3D Platformer Demo](https://godotengine.org/asset-library/asset/2748)

- [3D Kinematic Character Demo](https://godotengine.org/asset-library/asset/2739)



## Properties




```text
+--------------------------------------------------------------+------------------------------------------------------------------------------------+----------------------+
| :ref:`bool<class_bool>`                                      | :ref:`bake_navigation<class_GridMap_property_bake_navigation>`                     | ``false``            |
+--------------------------------------------------------------+------------------------------------------------------------------------------------+----------------------+
| :ref:`bool<class_bool>`                                      | :ref:`cell_center_x<class_GridMap_property_cell_center_x>`                         | ``true``             |
+--------------------------------------------------------------+------------------------------------------------------------------------------------+----------------------+
| :ref:`bool<class_bool>`                                      | :ref:`cell_center_y<class_GridMap_property_cell_center_y>`                         | ``true``             |
+--------------------------------------------------------------+------------------------------------------------------------------------------------+----------------------+
| :ref:`bool<class_bool>`                                      | :ref:`cell_center_z<class_GridMap_property_cell_center_z>`                         | ``true``             |
+--------------------------------------------------------------+------------------------------------------------------------------------------------+----------------------+
| :ref:`int<class_int>`                                        | :ref:`cell_octant_size<class_GridMap_property_cell_octant_size>`                   | ``8``                |
+--------------------------------------------------------------+------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                                    | :ref:`cell_scale<class_GridMap_property_cell_scale>`                               | ``1.0``              |
+--------------------------------------------------------------+------------------------------------------------------------------------------------+----------------------+
| :ref:`Vector3<class_Vector3>`                                | :ref:`cell_size<class_GridMap_property_cell_size>`                                 | ``Vector3(2, 2, 2)`` |
+--------------------------------------------------------------+------------------------------------------------------------------------------------+----------------------+
| :ref:`int<class_int>`                                        | :ref:`collision_layer<class_GridMap_property_collision_layer>`                     | ``1``                |
+--------------------------------------------------------------+------------------------------------------------------------------------------------+----------------------+
| :ref:`int<class_int>`                                        | :ref:`collision_mask<class_GridMap_property_collision_mask>`                       | ``1``                |
+--------------------------------------------------------------+------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                                    | :ref:`collision_priority<class_GridMap_property_collision_priority>`               | ``1.0``              |
+--------------------------------------------------------------+------------------------------------------------------------------------------------+----------------------+
| :ref:`DebugVisibilityMode<enum_GridMap_DebugVisibilityMode>` | :ref:`collision_visibility_mode<class_GridMap_property_collision_visibility_mode>` | ``0``                |
+--------------------------------------------------------------+------------------------------------------------------------------------------------+----------------------+
| :ref:`MeshLibrary<class_MeshLibrary>`                        | :ref:`mesh_library<class_GridMap_property_mesh_library>`                           |                      |
+--------------------------------------------------------------+------------------------------------------------------------------------------------+----------------------+
| :ref:`PhysicsMaterial<class_PhysicsMaterial>`                | :ref:`physics_material<class_GridMap_property_physics_material>`                   |                      |
+--------------------------------------------------------------+------------------------------------------------------------------------------------+----------------------+
```




## Methods




```text
+--------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`clear<class_GridMap_method_clear>`\ (\ )                                                                                                                                              |
+--------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`clear_baked_meshes<class_GridMap_method_clear_baked_meshes>`\ (\ )                                                                                                                    |
+--------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`RID<class_RID>`                                        | :ref:`get_bake_mesh_instance<class_GridMap_method_get_bake_mesh_instance>`\ (\ idx\: :ref:`int<class_int>`\ )                                                                               |
+--------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`                                    | :ref:`get_bake_meshes<class_GridMap_method_get_bake_meshes>`\ (\ )                                                                                                                          |
+--------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Basis<class_Basis>`                                    | :ref:`get_basis_with_orthogonal_index<class_GridMap_method_get_basis_with_orthogonal_index>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                   |
+--------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                        | :ref:`get_cell_item<class_GridMap_method_get_cell_item>`\ (\ position\: :ref:`Vector3i<class_Vector3i>`\ ) |const|                                                                          |
+--------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Basis<class_Basis>`                                    | :ref:`get_cell_item_basis<class_GridMap_method_get_cell_item_basis>`\ (\ position\: :ref:`Vector3i<class_Vector3i>`\ ) |const|                                                              |
+--------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                        | :ref:`get_cell_item_orientation<class_GridMap_method_get_cell_item_orientation>`\ (\ position\: :ref:`Vector3i<class_Vector3i>`\ ) |const|                                                  |
+--------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                      | :ref:`get_collision_layer_value<class_GridMap_method_get_collision_layer_value>`\ (\ layer_number\: :ref:`int<class_int>`\ ) |const|                                                        |
+--------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                      | :ref:`get_collision_mask_value<class_GridMap_method_get_collision_mask_value>`\ (\ layer_number\: :ref:`int<class_int>`\ ) |const|                                                          |
+--------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`                                    | :ref:`get_meshes<class_GridMap_method_get_meshes>`\ (\ ) |const|                                                                                                                            |
+--------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`RID<class_RID>`                                        | :ref:`get_navigation_map<class_GridMap_method_get_navigation_map>`\ (\ ) |const|                                                                                                            |
+--------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3i<class_Vector3i>`                              | :ref:`get_octant_coords_from_cell_coords<class_GridMap_method_get_octant_coords_from_cell_coords>`\ (\ cell_coords\: :ref:`Vector3i<class_Vector3i>`\ ) |const|                             |
+--------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Vector3i<class_Vector3i>`\] | :ref:`get_octants_in_bounds<class_GridMap_method_get_octants_in_bounds>`\ (\ bounds\: :ref:`AABB<class_AABB>`\ ) |const|                                                                    |
+--------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                        | :ref:`get_orthogonal_index_from_basis<class_GridMap_method_get_orthogonal_index_from_basis>`\ (\ basis\: :ref:`Basis<class_Basis>`\ ) |const|                                               |
+--------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Vector3i<class_Vector3i>`\] | :ref:`get_used_cells<class_GridMap_method_get_used_cells>`\ (\ ) |const|                                                                                                                    |
+--------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Vector3i<class_Vector3i>`\] | :ref:`get_used_cells_by_item<class_GridMap_method_get_used_cells_by_item>`\ (\ item\: :ref:`int<class_int>`\ ) |const|                                                                      |
+--------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Vector3i<class_Vector3i>`\] | :ref:`get_used_cells_in_octant<class_GridMap_method_get_used_cells_in_octant>`\ (\ octant_coords\: :ref:`Vector3i<class_Vector3i>`\ ) |const|                                               |
+--------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Vector3i<class_Vector3i>`\] | :ref:`get_used_cells_in_octant_by_item<class_GridMap_method_get_used_cells_in_octant_by_item>`\ (\ octant_coords\: :ref:`Vector3i<class_Vector3i>`, item\: :ref:`int<class_int>`\ ) |const| |
+--------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Vector3i<class_Vector3i>`\] | :ref:`get_used_octants<class_GridMap_method_get_used_octants>`\ (\ ) |const|                                                                                                                |
+--------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Vector3i<class_Vector3i>`\] | :ref:`get_used_octants_by_item<class_GridMap_method_get_used_octants_by_item>`\ (\ item\: :ref:`int<class_int>`\ ) |const|                                                                  |
+--------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Vector3i<class_Vector3i>`\] | :ref:`get_used_octants_in_bounds<class_GridMap_method_get_used_octants_in_bounds>`\ (\ bounds\: :ref:`AABB<class_AABB>`\ ) |const|                                                          |
+--------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3i<class_Vector3i>`                              | :ref:`local_to_map<class_GridMap_method_local_to_map>`\ (\ local_position\: :ref:`Vector3<class_Vector3>`\ ) |const|                                                                        |
+--------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`make_baked_meshes<class_GridMap_method_make_baked_meshes>`\ (\ gen_lightmap_uv\: :ref:`bool<class_bool>` = false, lightmap_uv_texel_size\: :ref:`float<class_float>` = 0.1\ )         |
+--------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                                | :ref:`map_to_local<class_GridMap_method_map_to_local>`\ (\ map_position\: :ref:`Vector3i<class_Vector3i>`\ ) |const|                                                                        |
+--------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`resource_changed<class_GridMap_method_resource_changed>`\ (\ resource\: :ref:`Resource<class_Resource>`\ )                                                                            |
+--------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`set_cell_item<class_GridMap_method_set_cell_item>`\ (\ position\: :ref:`Vector3i<class_Vector3i>`, item\: :ref:`int<class_int>`, orientation\: :ref:`int<class_int>` = 0\ )           |
+--------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`set_collision_layer_value<class_GridMap_method_set_collision_layer_value>`\ (\ layer_number\: :ref:`int<class_int>`, value\: :ref:`bool<class_bool>`\ )                               |
+--------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`set_collision_mask_value<class_GridMap_method_set_collision_mask_value>`\ (\ layer_number\: :ref:`int<class_int>`, value\: :ref:`bool<class_bool>`\ )                                 |
+--------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                       | :ref:`set_navigation_map<class_GridMap_method_set_navigation_map>`\ (\ navigation_map\: :ref:`RID<class_RID>`\ )                                                                            |
+--------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**cell_size_changed**\ (\ cell_size\: [Vector3](class_vector3.md)\ ) `🔗`

Emitted when `cell_size` changes.


----



**changed**\ (\ ) `🔗`

Emitted when the [MeshLibrary](class_meshlibrary.md) of this GridMap changes.


----



## Enumerations




enum **DebugVisibilityMode**: `🔗`




Hide the collisions debug shapes in the editor, and use the debug settings to determine their visibility in game (i.e. [SceneTree.debug_collisions_hint](class_scenetree.md) or [SceneTree.debug_navigation_hint](class_scenetree.md)).




Always show the collisions debug shapes.




Always hide the collisions debug shapes.


----



## Constants




**INVALID_CELL_ITEM** = `-1` `🔗`

Invalid cell item that can be used in `set_cell_item()` to clear cells (or represent an empty cell in `get_cell_item()`).


----



## Property Descriptions






- |void| **set_bake_navigation**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_baking_navigation**\ (\ )

If `true`, this GridMap creates a navigation region for each cell that uses a `mesh_library` item with a navigation mesh. The created navigation region will use the navigation layers bitmask assigned to the [MeshLibrary](class_meshlibrary.md)'s item.


----





- |void| **set_center_x**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_center_x**\ (\ )

If `true`, grid items are centered on the X axis.


----





- |void| **set_center_y**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_center_y**\ (\ )

If `true`, grid items are centered on the Y axis.


----





- |void| **set_center_z**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_center_z**\ (\ )

If `true`, grid items are centered on the Z axis.


----





- |void| **set_octant_size**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_octant_size**\ (\ )

The size of each octant measured in number of cells. This applies to all three axis.


----





- |void| **set_cell_scale**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_cell_scale**\ (\ )

The scale of the cell items.

This does not affect the size of the grid cells themselves, only the items in them. This can be used to make cell items overlap their neighbors.


----





- |void| **set_cell_size**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_cell_size**\ (\ )

The dimensions of the grid's cells.

This does not affect the size of the meshes. See `cell_scale`.


----





- |void| **set_collision_layer**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_collision_layer**\ (\ )

The physics layers this GridMap is in.

GridMaps act as static bodies, meaning they aren't affected by gravity or other forces. They only affect other physics bodies that collide with them.


----





- |void| **set_collision_mask**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_collision_mask**\ (\ )

The physics layers this GridMap detects collisions in. See `Collision layers and masks <../tutorials/physics/physics_introduction.html#collision-layers-and-masks>`__ in the documentation for more information.


----





- |void| **set_collision_priority**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_collision_priority**\ (\ )

The priority used to solve colliding when occurring penetration. The higher the priority is, the lower the penetration into the object will be. This can for example be used to prevent the player from breaking through the boundaries of a level.


----





- |void| **set_collision_visibility_mode**\ (\ value\: `DebugVisibilityMode`\ )
- `DebugVisibilityMode` **get_collision_visibility_mode**\ (\ )

Show or hide the **GridMap**'s collision shapes. If set to `DEBUG_VISIBILITY_MODE_DEFAULT`, this depends on the show collision debug settings.


----





- |void| **set_mesh_library**\ (\ value\: [MeshLibrary](class_meshlibrary.md)\ )
- [MeshLibrary](class_meshlibrary.md) **get_mesh_library**\ (\ )

The assigned [MeshLibrary](class_meshlibrary.md).


----





- |void| **set_physics_material**\ (\ value\: [PhysicsMaterial](class_physicsmaterial.md)\ )
- [PhysicsMaterial](class_physicsmaterial.md) **get_physics_material**\ (\ )

Overrides the default friction and bounce physics properties for the whole **GridMap**.


----



## Method Descriptions




|void| **clear**\ (\ ) `🔗`

Clear all cells.


----



|void| **clear_baked_meshes**\ (\ ) `🔗`

Clears all baked meshes. See `make_baked_meshes()`.


----




Returns [RID](class_rid.md) of a baked mesh with the given `idx`.


----




Returns an array of [ArrayMesh](class_arraymesh.md)\ es and [Transform3D](class_transform3d.md) references of all bake meshes that exist within the current GridMap. Even indices contain [ArrayMesh](class_arraymesh.md)\ es, while odd indices contain [Transform3D](class_transform3d.md)\ s that are always equal to [Transform3D.IDENTITY](class_transform3d.md).

This method relies on the output of `make_baked_meshes()`, which will be called with `gen_lightmap_uv` set to `true` and `lightmap_uv_texel_size` set to `0.1` if it hasn't been called yet.


----




Returns one of 24 possible rotations that lie along the vectors (x,y,z) with each component being either -1, 0, or 1. For further details, refer to the Godot source code.


----




The [MeshLibrary](class_meshlibrary.md) item index located at the given grid coordinates. If the cell is empty, `INVALID_CELL_ITEM` will be returned.


----




Returns the basis that gives the specified cell its orientation.


----




The orientation of the cell at the given grid coordinates. `-1` is returned if the cell is empty.


----




Returns whether or not the specified layer of the `collision_layer` is enabled, given a `layer_number` between 1 and 32.


----




Returns whether or not the specified layer of the `collision_mask` is enabled, given a `layer_number` between 1 and 32.


----




Returns an array of [Transform3D](class_transform3d.md) and [Mesh](class_mesh.md) references corresponding to the non-empty cells in the grid. The transforms are specified in local space. Even indices contain [Transform3D](class_transform3d.md)\ s, while odd indices contain [Mesh](class_mesh.md)\ es related to the [Transform3D](class_transform3d.md) in the index preceding it.


----




Returns the [RID](class_rid.md) of the navigation map this GridMap node uses for its cell baked navigation meshes.

This function returns always the map set on the GridMap node and not the map on the NavigationServer. If the map is changed directly with the NavigationServer API the GridMap node will not be aware of the map change.


----




Returns the [Vector3i](class_vector3i.md) octant coordinates of the octant that the cell at `cell_coords` belongs to.


----




Returns an array of [Vector3i](class_vector3i.md) octant coordinates that are inside the given `bounds`, including octants that have no cells in use.


----




This function considers a discretization of rotations into 24 points on unit sphere, lying along the vectors (x,y,z) with each component being either -1, 0, or 1, and returns the index (in the range from 0 to 23) of the point best representing the orientation of the object. For further details, refer to the Godot source code.


----




Returns an array of [Vector3](class_vector3.md) with the non-empty cell coordinates in the grid map.


----




Returns an array of all cells with the given item index specified in `item`.


----




Returns an array of [Vector3i](class_vector3i.md)\ s with the cell coordinates of non-empty cells inside the octant at `octant_coords`.


----




Returns an array of [Vector3i](class_vector3i.md)\ s with the cell coordinates of cells inside the octant at `octant_coords` that use the specified cell `item`.


----




Returns an array of [Vector3i](class_vector3i.md)\ s with the octant coordinates of the non-empty octants in the grid map.


----




Returns an array of [Vector3i](class_vector3i.md)\ s with the octant coordinates of the octants that use the specified `item` in the grid map.


----




Returns an array of [Vector3i](class_vector3i.md)\ s with the octant coordinates of non-empty octants that are inside the local `bounds`.


----




Returns the map coordinates of the cell containing the given `local_position`. If `local_position` is in global coordinates, consider using [Node3D.to_local()](class_node3d.md) before passing it to this method. See also `map_to_local()`.


----



|void| **make_baked_meshes**\ (\ gen_lightmap_uv\: [bool](class_bool.md) = false, lightmap_uv_texel_size\: [float](class_float.md) = 0.1\ ) `🔗`

Generates a baked mesh that represents all meshes in the assigned [MeshLibrary](class_meshlibrary.md) for use with [LightmapGI](class_lightmapgi.md). If `gen_lightmap_uv` is `true`, UV2 data will be generated for each mesh currently used in the **GridMap**. Otherwise, only meshes that already have UV2 data present will be able to use baked lightmaps. When generating UV2, `lightmap_uv_texel_size` controls the texel density for lightmaps, with lower values resulting in more detailed lightmaps. `lightmap_uv_texel_size` is ignored if `gen_lightmap_uv` is `false`. See also `get_bake_meshes()`, which relies on the output of this method.

**Note:** Calling this method will not actually bake lightmaps, as lightmap baking is performed using the [LightmapGI](class_lightmapgi.md) node.


----




Returns the position of a grid cell in the GridMap's local coordinate space. To convert the returned value into global coordinates, use [Node3D.to_global()](class_node3d.md). See also `local_to_map()`.


----



|void| **resource_changed**\ (\ resource\: [Resource](class_resource.md)\ ) `🔗`

**Deprecated:** Use [Resource.changed](class_resource.md) instead.

This method does nothing.


----



|void| **set_cell_item**\ (\ position\: [Vector3i](class_vector3i.md), item\: [int](class_int.md), orientation\: [int](class_int.md) = 0\ ) `🔗`

Sets the mesh index for the cell referenced by its grid coordinates.

A negative item index such as `INVALID_CELL_ITEM` will clear the cell.

Optionally, the item's orientation can be passed. For valid orientation values, see `get_orthogonal_index_from_basis()`.


----



|void| **set_collision_layer_value**\ (\ layer_number\: [int](class_int.md), value\: [bool](class_bool.md)\ ) `🔗`

Based on `value`, enables or disables the specified layer in the `collision_layer`, given a `layer_number` between 1 and 32.


----



|void| **set_collision_mask_value**\ (\ layer_number\: [int](class_int.md), value\: [bool](class_bool.md)\ ) `🔗`

Based on `value`, enables or disables the specified layer in the `collision_mask`, given a `layer_number` between 1 and 32.


----



|void| **set_navigation_map**\ (\ navigation_map\: [RID](class_rid.md)\ ) `🔗`

Sets the [RID](class_rid.md) of the navigation map this GridMap node should use for its cell baked navigation meshes.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [MeshLibrary](class_meshlibrary.md) · [VisualInstance3D](class_visualinstance3d.md) · [bool](class_bool.md) · [int](class_int.md) · [float](class_float.md) · [Vector3](class_vector3.md) · [PhysicsMaterial](class_physicsmaterial.md) · [RID](class_rid.md) · [Array](class_array.md) · [Basis](class_basis.md) · [Vector3i](class_vector3i.md) · [AABB](class_aabb.md) · [Resource](class_resource.md) · [SceneTree](class_scenetree.md) · [ArrayMesh](class_arraymesh.md) · [Transform3D](class_transform3d.md) · [Mesh](class_mesh.md) · [LightmapGI](class_lightmapgi.md) · [Using GridMaps](../tutorials/3d/using_gridmaps.md)
