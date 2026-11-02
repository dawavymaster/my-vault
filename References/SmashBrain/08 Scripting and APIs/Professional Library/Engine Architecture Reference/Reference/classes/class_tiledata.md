---
title: "Godot 4.7 - TileData"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_tiledata.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_tiledata.rst) · [Unmodified local source](../../Source%20Files/classes/class_tiledata.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# TileData


**Inherits:** [Object](class_object.md)

Settings for a single tile in a [TileSet](class_tileset.md).



## Description


**TileData** object represents a single tile in a [TileSet](class_tileset.md). It is usually edited using the tileset editor, but it can be modified at runtime using [TileMapLayer._tile_data_runtime_update()](class_tilemaplayer.md).



## Properties




```text
+---------------------------------+---------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`         | :ref:`flip_h<class_TileData_property_flip_h>`                 | ``false``             |
+---------------------------------+---------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`         | :ref:`flip_v<class_TileData_property_flip_v>`                 | ``false``             |
+---------------------------------+---------------------------------------------------------------+-----------------------+
| :ref:`Material<class_Material>` | :ref:`material<class_TileData_property_material>`             |                       |
+---------------------------------+---------------------------------------------------------------+-----------------------+
| :ref:`Color<class_Color>`       | :ref:`modulate<class_TileData_property_modulate>`             | ``Color(1, 1, 1, 1)`` |
+---------------------------------+---------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`       | :ref:`probability<class_TileData_property_probability>`       | ``1.0``               |
+---------------------------------+---------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`           | :ref:`terrain<class_TileData_property_terrain>`               | ``-1``                |
+---------------------------------+---------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`           | :ref:`terrain_set<class_TileData_property_terrain_set>`       | ``-1``                |
+---------------------------------+---------------------------------------------------------------+-----------------------+
| :ref:`Vector2i<class_Vector2i>` | :ref:`texture_origin<class_TileData_property_texture_origin>` | ``Vector2i(0, 0)``    |
+---------------------------------+---------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`         | :ref:`transpose<class_TileData_property_transpose>`           | ``false``             |
+---------------------------------+---------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`           | :ref:`y_sort_origin<class_TileData_property_y_sort_origin>`   | ``0``                 |
+---------------------------------+---------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`           | :ref:`z_index<class_TileData_property_z_index>`               | ``0``                 |
+---------------------------------+---------------------------------------------------------------+-----------------------+
```




## Methods




```text
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`add_collision_polygon<class_TileData_method_add_collision_polygon>`\ (\ layer_id\: :ref:`int<class_int>`\ )                                                                                                                                                                               |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`add_occluder_polygon<class_TileData_method_add_occluder_polygon>`\ (\ layer_id\: :ref:`int<class_int>`\ )                                                                                                                                                                                 |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                           | :ref:`get_collision_polygon_one_way_margin<class_TileData_method_get_collision_polygon_one_way_margin>`\ (\ layer_id\: :ref:`int<class_int>`, polygon_index\: :ref:`int<class_int>`\ ) |const|                                                                                                  |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedVector2Array<class_PackedVector2Array>` | :ref:`get_collision_polygon_points<class_TileData_method_get_collision_polygon_points>`\ (\ layer_id\: :ref:`int<class_int>`, polygon_index\: :ref:`int<class_int>`\ ) |const|                                                                                                                  |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                               | :ref:`get_collision_polygons_count<class_TileData_method_get_collision_polygons_count>`\ (\ layer_id\: :ref:`int<class_int>`\ ) |const|                                                                                                                                                         |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                           | :ref:`get_constant_angular_velocity<class_TileData_method_get_constant_angular_velocity>`\ (\ layer_id\: :ref:`int<class_int>`\ ) |const|                                                                                                                                                       |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`                       | :ref:`get_constant_linear_velocity<class_TileData_method_get_constant_linear_velocity>`\ (\ layer_id\: :ref:`int<class_int>`\ ) |const|                                                                                                                                                         |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>`                       | :ref:`get_custom_data<class_TileData_method_get_custom_data>`\ (\ layer_name\: :ref:`String<class_String>`\ ) |const|                                                                                                                                                                           |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>`                       | :ref:`get_custom_data_by_layer_id<class_TileData_method_get_custom_data_by_layer_id>`\ (\ layer_id\: :ref:`int<class_int>`\ ) |const|                                                                                                                                                           |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`NavigationPolygon<class_NavigationPolygon>`   | :ref:`get_navigation_polygon<class_TileData_method_get_navigation_polygon>`\ (\ layer_id\: :ref:`int<class_int>`, flip_h\: :ref:`bool<class_bool>` = false, flip_v\: :ref:`bool<class_bool>` = false, transpose\: :ref:`bool<class_bool>` = false\ ) |const|                                    |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`OccluderPolygon2D<class_OccluderPolygon2D>`   | :ref:`get_occluder<class_TileData_method_get_occluder>`\ (\ layer_id\: :ref:`int<class_int>`, flip_h\: :ref:`bool<class_bool>` = false, flip_v\: :ref:`bool<class_bool>` = false, transpose\: :ref:`bool<class_bool>` = false\ ) |const|                                                        |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`OccluderPolygon2D<class_OccluderPolygon2D>`   | :ref:`get_occluder_polygon<class_TileData_method_get_occluder_polygon>`\ (\ layer_id\: :ref:`int<class_int>`, polygon_index\: :ref:`int<class_int>`, flip_h\: :ref:`bool<class_bool>` = false, flip_v\: :ref:`bool<class_bool>` = false, transpose\: :ref:`bool<class_bool>` = false\ ) |const| |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                               | :ref:`get_occluder_polygons_count<class_TileData_method_get_occluder_polygons_count>`\ (\ layer_id\: :ref:`int<class_int>`\ ) |const|                                                                                                                                                           |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                               | :ref:`get_terrain_peering_bit<class_TileData_method_get_terrain_peering_bit>`\ (\ peering_bit\: :ref:`CellNeighbor<enum_TileSet_CellNeighbor>`\ ) |const|                                                                                                                                       |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                             | :ref:`has_custom_data<class_TileData_method_has_custom_data>`\ (\ layer_name\: :ref:`String<class_String>`\ ) |const|                                                                                                                                                                           |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                             | :ref:`is_collision_polygon_one_way<class_TileData_method_is_collision_polygon_one_way>`\ (\ layer_id\: :ref:`int<class_int>`, polygon_index\: :ref:`int<class_int>`\ ) |const|                                                                                                                  |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                             | :ref:`is_valid_terrain_peering_bit<class_TileData_method_is_valid_terrain_peering_bit>`\ (\ peering_bit\: :ref:`CellNeighbor<enum_TileSet_CellNeighbor>`\ ) |const|                                                                                                                             |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`remove_collision_polygon<class_TileData_method_remove_collision_polygon>`\ (\ layer_id\: :ref:`int<class_int>`, polygon_index\: :ref:`int<class_int>`\ )                                                                                                                                  |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`remove_occluder_polygon<class_TileData_method_remove_occluder_polygon>`\ (\ layer_id\: :ref:`int<class_int>`, polygon_index\: :ref:`int<class_int>`\ )                                                                                                                                    |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`set_collision_polygon_one_way<class_TileData_method_set_collision_polygon_one_way>`\ (\ layer_id\: :ref:`int<class_int>`, polygon_index\: :ref:`int<class_int>`, one_way\: :ref:`bool<class_bool>`\ )                                                                                     |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`set_collision_polygon_one_way_margin<class_TileData_method_set_collision_polygon_one_way_margin>`\ (\ layer_id\: :ref:`int<class_int>`, polygon_index\: :ref:`int<class_int>`, one_way_margin\: :ref:`float<class_float>`\ )                                                              |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`set_collision_polygon_points<class_TileData_method_set_collision_polygon_points>`\ (\ layer_id\: :ref:`int<class_int>`, polygon_index\: :ref:`int<class_int>`, polygon\: :ref:`PackedVector2Array<class_PackedVector2Array>`\ )                                                           |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`set_collision_polygons_count<class_TileData_method_set_collision_polygons_count>`\ (\ layer_id\: :ref:`int<class_int>`, polygons_count\: :ref:`int<class_int>`\ )                                                                                                                         |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`set_constant_angular_velocity<class_TileData_method_set_constant_angular_velocity>`\ (\ layer_id\: :ref:`int<class_int>`, velocity\: :ref:`float<class_float>`\ )                                                                                                                         |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`set_constant_linear_velocity<class_TileData_method_set_constant_linear_velocity>`\ (\ layer_id\: :ref:`int<class_int>`, velocity\: :ref:`Vector2<class_Vector2>`\ )                                                                                                                       |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`set_custom_data<class_TileData_method_set_custom_data>`\ (\ layer_name\: :ref:`String<class_String>`, value\: :ref:`Variant<class_Variant>`\ )                                                                                                                                            |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`set_custom_data_by_layer_id<class_TileData_method_set_custom_data_by_layer_id>`\ (\ layer_id\: :ref:`int<class_int>`, value\: :ref:`Variant<class_Variant>`\ )                                                                                                                            |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`set_navigation_polygon<class_TileData_method_set_navigation_polygon>`\ (\ layer_id\: :ref:`int<class_int>`, navigation_polygon\: :ref:`NavigationPolygon<class_NavigationPolygon>`\ )                                                                                                     |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`set_occluder<class_TileData_method_set_occluder>`\ (\ layer_id\: :ref:`int<class_int>`, occluder_polygon\: :ref:`OccluderPolygon2D<class_OccluderPolygon2D>`\ )                                                                                                                           |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`set_occluder_polygon<class_TileData_method_set_occluder_polygon>`\ (\ layer_id\: :ref:`int<class_int>`, polygon_index\: :ref:`int<class_int>`, polygon\: :ref:`OccluderPolygon2D<class_OccluderPolygon2D>`\ )                                                                             |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`set_occluder_polygons_count<class_TileData_method_set_occluder_polygons_count>`\ (\ layer_id\: :ref:`int<class_int>`, polygons_count\: :ref:`int<class_int>`\ )                                                                                                                           |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                              | :ref:`set_terrain_peering_bit<class_TileData_method_set_terrain_peering_bit>`\ (\ peering_bit\: :ref:`CellNeighbor<enum_TileSet_CellNeighbor>`, terrain\: :ref:`int<class_int>`\ )                                                                                                              |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**changed**\ (\ ) `🔗`

Emitted when any of the properties are changed.


----



## Property Descriptions






- |void| **set_flip_h**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_flip_h**\ (\ )

If `true`, the tile will have its texture flipped horizontally.


----





- |void| **set_flip_v**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_flip_v**\ (\ )

If `true`, the tile will have its texture flipped vertically.


----





- |void| **set_material**\ (\ value\: [Material](class_material.md)\ )
- [Material](class_material.md) **get_material**\ (\ )

The [Material](class_material.md) to use for this **TileData**. This can be a [CanvasItemMaterial](class_canvasitemmaterial.md) to use the default shader, or a [ShaderMaterial](class_shadermaterial.md) to use a custom shader.


----





- |void| **set_modulate**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_modulate**\ (\ )

Color modulation of the tile.


----





- |void| **set_probability**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_probability**\ (\ )

Relative probability of this tile being selected when drawing a pattern of random tiles.


----





- |void| **set_terrain**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_terrain**\ (\ )

ID of the terrain from the terrain set that the tile uses.


----





- |void| **set_terrain_set**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_terrain_set**\ (\ )

ID of the terrain set that the tile uses.


----





- |void| **set_texture_origin**\ (\ value\: [Vector2i](class_vector2i.md)\ )
- [Vector2i](class_vector2i.md) **get_texture_origin**\ (\ )

Offsets the position of where the tile is drawn.


----





- |void| **set_transpose**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_transpose**\ (\ )

If `true`, the tile will display transposed, i.e. with horizontal and vertical texture UVs swapped.


----





- |void| **set_y_sort_origin**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_y_sort_origin**\ (\ )

Vertical point of the tile used for determining y-sorted order.


----





- |void| **set_z_index**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_z_index**\ (\ )

Ordering index of this tile, relative to [TileMapLayer](class_tilemaplayer.md).


----



## Method Descriptions




|void| **add_collision_polygon**\ (\ layer_id\: [int](class_int.md)\ ) `🔗`

Adds a collision polygon to the tile on the given TileSet physics layer.


----



|void| **add_occluder_polygon**\ (\ layer_id\: [int](class_int.md)\ ) `🔗`

Adds an occlusion polygon to the tile on the TileSet occlusion layer with index `layer_id`.


----




Returns the one-way margin (for one-way platforms) of the polygon at index `polygon_index` for TileSet physics layer with index `layer_id`.


----




Returns the points of the polygon at index `polygon_index` for TileSet physics layer with index `layer_id`.


----




Returns how many polygons the tile has for TileSet physics layer with index `layer_id`.


----




Returns the constant angular velocity applied to objects colliding with this tile.


----




Returns the constant linear velocity applied to objects colliding with this tile.


----




Returns the custom data value for custom data layer named `layer_name`. To check if a custom data layer exists, use `has_custom_data()`.


----




Returns the custom data value for custom data layer with index `layer_id`.


----




Returns the navigation polygon of the tile for the TileSet navigation layer with index `layer_id`.

\ `flip_h`, `flip_v`, and `transpose` allow transforming the returned polygon.


----




**Deprecated:** Use `get_occluder_polygon()` instead.

Returns the occluder polygon of the tile for the TileSet occlusion layer with index `layer_id`.

\ `flip_h`, `flip_v`, and `transpose` allow transforming the returned polygon.


----




Returns the occluder polygon at index `polygon_index` from the TileSet occlusion layer with index `layer_id`.

The `flip_h`, `flip_v`, and `transpose` parameters can be `true` to transform the returned polygon.


----




Returns the number of occluder polygons of the tile in the TileSet occlusion layer with index `layer_id`.


----




Returns the tile's terrain bit for the given `peering_bit` direction. To check that a direction is valid, use `is_valid_terrain_peering_bit()`.


----




Returns whether there exists a custom data layer named `layer_name`.


----




Returns whether one-way collisions are enabled for the polygon at index `polygon_index` for TileSet physics layer with index `layer_id`.


----




Returns whether the given `peering_bit` direction is valid for this tile.


----



|void| **remove_collision_polygon**\ (\ layer_id\: [int](class_int.md), polygon_index\: [int](class_int.md)\ ) `🔗`

Removes the polygon at index `polygon_index` for TileSet physics layer with index `layer_id`.


----



|void| **remove_occluder_polygon**\ (\ layer_id\: [int](class_int.md), polygon_index\: [int](class_int.md)\ ) `🔗`

Removes the polygon at index `polygon_index` for TileSet occlusion layer with index `layer_id`.


----



|void| **set_collision_polygon_one_way**\ (\ layer_id\: [int](class_int.md), polygon_index\: [int](class_int.md), one_way\: [bool](class_bool.md)\ ) `🔗`

Enables/disables one-way collisions on the polygon at index `polygon_index` for TileSet physics layer with index `layer_id`.


----



|void| **set_collision_polygon_one_way_margin**\ (\ layer_id\: [int](class_int.md), polygon_index\: [int](class_int.md), one_way_margin\: [float](class_float.md)\ ) `🔗`

Sets the one-way margin (for one-way platforms) of the polygon at index `polygon_index` for TileSet physics layer with index `layer_id`.


----



|void| **set_collision_polygon_points**\ (\ layer_id\: [int](class_int.md), polygon_index\: [int](class_int.md), polygon\: [PackedVector2Array](class_packedvector2array.md)\ ) `🔗`

Sets the points of the polygon at index `polygon_index` for TileSet physics layer with index `layer_id`.


----



|void| **set_collision_polygons_count**\ (\ layer_id\: [int](class_int.md), polygons_count\: [int](class_int.md)\ ) `🔗`

Sets the polygons count for TileSet physics layer with index `layer_id`.


----



|void| **set_constant_angular_velocity**\ (\ layer_id\: [int](class_int.md), velocity\: [float](class_float.md)\ ) `🔗`

Sets the constant angular velocity. This does not rotate the tile. This angular velocity is applied to objects colliding with this tile.


----



|void| **set_constant_linear_velocity**\ (\ layer_id\: [int](class_int.md), velocity\: [Vector2](class_vector2.md)\ ) `🔗`

Sets the constant linear velocity. This does not move the tile. This linear velocity is applied to objects colliding with this tile. This is useful to create conveyor belts.


----



|void| **set_custom_data**\ (\ layer_name\: [String](class_string.md), value\: [Variant](class_variant.md)\ ) `🔗`

Sets the tile's custom data value for the TileSet custom data layer with name `layer_name`.


----



|void| **set_custom_data_by_layer_id**\ (\ layer_id\: [int](class_int.md), value\: [Variant](class_variant.md)\ ) `🔗`

Sets the tile's custom data value for the TileSet custom data layer with index `layer_id`.


----



|void| **set_navigation_polygon**\ (\ layer_id\: [int](class_int.md), navigation_polygon\: [NavigationPolygon](class_navigationpolygon.md)\ ) `🔗`

Sets the navigation polygon for the TileSet navigation layer with index `layer_id`.


----



|void| **set_occluder**\ (\ layer_id\: [int](class_int.md), occluder_polygon\: [OccluderPolygon2D](https://docs.godotengine.org/en/4.7/classes/class_occluderpolygon2d.html)\ ) `🔗`

**Deprecated:** Use `set_occluder_polygon()` instead.

Sets the occluder for the TileSet occlusion layer with index `layer_id`.


----



|void| **set_occluder_polygon**\ (\ layer_id\: [int](class_int.md), polygon_index\: [int](class_int.md), polygon\: [OccluderPolygon2D](https://docs.godotengine.org/en/4.7/classes/class_occluderpolygon2d.html)\ ) `🔗`

Sets the occluder for polygon with index `polygon_index` in the TileSet occlusion layer with index `layer_id`.


----



|void| **set_occluder_polygons_count**\ (\ layer_id\: [int](class_int.md), polygons_count\: [int](class_int.md)\ ) `🔗`

Sets the occluder polygon count in the TileSet occlusion layer with index `layer_id`.


----



|void| **set_terrain_peering_bit**\ (\ peering_bit\: [CellNeighbor](class_tileset.md), terrain\: [int](class_int.md)\ ) `🔗`

Sets the tile's terrain bit for the given `peering_bit` direction. To check that a direction is valid, use `is_valid_terrain_peering_bit()`.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Object](class_object.md) · [TileSet](class_tileset.md) · [TileMapLayer](class_tilemaplayer.md) · [bool](class_bool.md) · [Material](class_material.md) · [Color](class_color.md) · [float](class_float.md) · [int](class_int.md) · [Vector2i](class_vector2i.md) · [PackedVector2Array](class_packedvector2array.md) · [Vector2](class_vector2.md) · [Variant](class_variant.md) · [String](class_string.md) · [NavigationPolygon](class_navigationpolygon.md) · [CanvasItemMaterial](class_canvasitemmaterial.md) · [ShaderMaterial](class_shadermaterial.md)
