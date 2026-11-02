---
title: "Godot 4.7 - NavigationMeshSourceGeometryData2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "navigation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_navigationmeshsourcegeometrydata2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_navigationmeshsourcegeometrydata2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_navigationmeshsourcegeometrydata2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# NavigationMeshSourceGeometryData2D


**Experimental:** This class may be changed or removed in future versions.

**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Container for parsed source geometry data used in navigation mesh baking.



## Description


Container for parsed source geometry data used in navigation mesh baking.



## Methods




```text
+----------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                           | :ref:`add_obstruction_outline<class_NavigationMeshSourceGeometryData2D_method_add_obstruction_outline>`\ (\ shape_outline\: :ref:`PackedVector2Array<class_PackedVector2Array>`\ )                                             |
+----------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                           | :ref:`add_projected_obstruction<class_NavigationMeshSourceGeometryData2D_method_add_projected_obstruction>`\ (\ vertices\: :ref:`PackedVector2Array<class_PackedVector2Array>`, carve\: :ref:`bool<class_bool>`\ )             |
+----------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                           | :ref:`add_traversable_outline<class_NavigationMeshSourceGeometryData2D_method_add_traversable_outline>`\ (\ shape_outline\: :ref:`PackedVector2Array<class_PackedVector2Array>`\ )                                             |
+----------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                           | :ref:`append_obstruction_outlines<class_NavigationMeshSourceGeometryData2D_method_append_obstruction_outlines>`\ (\ obstruction_outlines\: :ref:`Array<class_Array>`\[:ref:`PackedVector2Array<class_PackedVector2Array>`\]\ ) |
+----------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                           | :ref:`append_traversable_outlines<class_NavigationMeshSourceGeometryData2D_method_append_traversable_outlines>`\ (\ traversable_outlines\: :ref:`Array<class_Array>`\[:ref:`PackedVector2Array<class_PackedVector2Array>`\]\ ) |
+----------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                           | :ref:`clear<class_NavigationMeshSourceGeometryData2D_method_clear>`\ (\ )                                                                                                                                                      |
+----------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                           | :ref:`clear_projected_obstructions<class_NavigationMeshSourceGeometryData2D_method_clear_projected_obstructions>`\ (\ )                                                                                                        |
+----------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Rect2<class_Rect2>`                                                        | :ref:`get_bounds<class_NavigationMeshSourceGeometryData2D_method_get_bounds>`\ (\ )                                                                                                                                            |
+----------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`PackedVector2Array<class_PackedVector2Array>`\] | :ref:`get_obstruction_outlines<class_NavigationMeshSourceGeometryData2D_method_get_obstruction_outlines>`\ (\ ) |const|                                                                                                        |
+----------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`                                                        | :ref:`get_projected_obstructions<class_NavigationMeshSourceGeometryData2D_method_get_projected_obstructions>`\ (\ ) |const|                                                                                                    |
+----------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`PackedVector2Array<class_PackedVector2Array>`\] | :ref:`get_traversable_outlines<class_NavigationMeshSourceGeometryData2D_method_get_traversable_outlines>`\ (\ ) |const|                                                                                                        |
+----------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                          | :ref:`has_data<class_NavigationMeshSourceGeometryData2D_method_has_data>`\ (\ )                                                                                                                                                |
+----------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                           | :ref:`merge<class_NavigationMeshSourceGeometryData2D_method_merge>`\ (\ other_geometry\: :ref:`NavigationMeshSourceGeometryData2D<class_NavigationMeshSourceGeometryData2D>`\ )                                                |
+----------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                           | :ref:`set_obstruction_outlines<class_NavigationMeshSourceGeometryData2D_method_set_obstruction_outlines>`\ (\ obstruction_outlines\: :ref:`Array<class_Array>`\[:ref:`PackedVector2Array<class_PackedVector2Array>`\]\ )       |
+----------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                           | :ref:`set_projected_obstructions<class_NavigationMeshSourceGeometryData2D_method_set_projected_obstructions>`\ (\ projected_obstructions\: :ref:`Array<class_Array>`\ )                                                        |
+----------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                           | :ref:`set_traversable_outlines<class_NavigationMeshSourceGeometryData2D_method_set_traversable_outlines>`\ (\ traversable_outlines\: :ref:`Array<class_Array>`\[:ref:`PackedVector2Array<class_PackedVector2Array>`\]\ )       |
+----------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions




|void| **add_obstruction_outline**\ (\ shape_outline\: [PackedVector2Array](class_packedvector2array.md)\ ) `🔗`

Adds the outline points of a shape as obstructed area.


----



|void| **add_projected_obstruction**\ (\ vertices\: [PackedVector2Array](class_packedvector2array.md), carve\: [bool](class_bool.md)\ ) `🔗`

Adds a projected obstruction shape to the source geometry. If `carve` is `true` the carved shape will not be affected by additional offsets (e.g. agent radius) of the navigation mesh baking process.


----



|void| **add_traversable_outline**\ (\ shape_outline\: [PackedVector2Array](class_packedvector2array.md)\ ) `🔗`

Adds the outline points of a shape as traversable area.


----



|void| **append_obstruction_outlines**\ (\ obstruction_outlines\: [Array](class_array.md)\[[PackedVector2Array](class_packedvector2array.md)\]\ ) `🔗`

Appends another array of `obstruction_outlines` at the end of the existing obstruction outlines array.


----



|void| **append_traversable_outlines**\ (\ traversable_outlines\: [Array](class_array.md)\[[PackedVector2Array](class_packedvector2array.md)\]\ ) `🔗`

Appends another array of `traversable_outlines` at the end of the existing traversable outlines array.


----



|void| **clear**\ (\ ) `🔗`

Clears the internal data.


----



|void| **clear_projected_obstructions**\ (\ ) `🔗`

Clears all projected obstructions.


----




Returns an axis-aligned bounding box that covers all the stored geometry data. The bounds are calculated when calling this function with the result cached until further geometry changes are made.


----




Returns all the obstructed area outlines arrays.


----




Returns the projected obstructions as an [Array](class_array.md) of dictionaries. Each [Dictionary](class_dictionary.md) contains the following entries:

- `vertices` - A [PackedFloat32Array](class_packedfloat32array.md) that defines the outline points of the projected shape.

- `carve` - A [bool](class_bool.md) that defines how the projected shape affects the navigation mesh baking. If `true` the projected shape will not be affected by addition offsets, e.g. agent radius.


----




Returns all the traversable area outlines arrays.


----




Returns `true` when parsed source geometry data exists.


----



|void| **merge**\ (\ other_geometry\: `NavigationMeshSourceGeometryData2D`\ ) `🔗`

Adds the geometry data of another **NavigationMeshSourceGeometryData2D** to the navigation mesh baking data.


----



|void| **set_obstruction_outlines**\ (\ obstruction_outlines\: [Array](class_array.md)\[[PackedVector2Array](class_packedvector2array.md)\]\ ) `🔗`

Sets all the obstructed area outlines arrays.


----



|void| **set_projected_obstructions**\ (\ projected_obstructions\: [Array](class_array.md)\ ) `🔗`

Sets the projected obstructions with an Array of Dictionaries with the following key value pairs:




```gdscript
"vertices" : PackedFloat32Array
"carve" : bool
```


----



|void| **set_traversable_outlines**\ (\ traversable_outlines\: [Array](class_array.md)\[[PackedVector2Array](class_packedvector2array.md)\]\ ) `🔗`

Sets all the traversable area outlines arrays.

Related: [Navigation hub](../../Topic%20Hubs/Navigation.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [PackedVector2Array](class_packedvector2array.md) · [bool](class_bool.md) · [Array](class_array.md) · [Rect2](class_rect2.md) · [Dictionary](class_dictionary.md) · [PackedFloat32Array](class_packedfloat32array.md)
