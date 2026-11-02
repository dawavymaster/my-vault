---
title: "Godot 4.7 - HeightMapShape3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_heightmapshape3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_heightmapshape3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_heightmapshape3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# HeightMapShape3D


**Inherits:** [Shape3D](class_shape3d.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A 3D heightmap shape used for physics collision.



## Description


A 3D heightmap shape, intended for use in physics to provide a shape for a [CollisionShape3D](class_collisionshape3d.md). This type is most commonly used for terrain with vertices placed in a fixed-width grid.

The heightmap is represented as a 2D grid of height values, which represent the position of grid points on the Y axis. Grid points are spaced 1 unit apart on the X and Z axes, and the grid is centered on the origin of the [CollisionShape3D](class_collisionshape3d.md) node. Internally, each grid square is divided into two triangles.

Due to the nature of the heightmap, it cannot be used to model overhangs or caves, which would require multiple vertices at the same vertical location. Holes can be punched through the collision by assigning [@GDScript.NAN](class_@gdscript.md) to the height of the desired vertices (this is supported in both GodotPhysics3D and Jolt Physics). You could then insert meshes with their own separate collision to provide overhangs, caves, and so on.

**Performance:** **HeightMapShape3D** is faster to check collisions against than [ConcavePolygonShape3D](class_concavepolygonshape3d.md), but it is significantly slower than primitive shapes like [BoxShape3D](https://docs.godotengine.org/en/4.7/classes/class_boxshape3d.html).

A heightmap collision shape can also be built by using an [Image](class_image.md) reference:




```gdscript
var heightmap_texture = ResourceLoader.load("res://heightmap_image.exr")
var heightmap_image = heightmap_texture.get_image()
heightmap_image.convert(Image.FORMAT_RF)

var height_min = 0.0
var height_max = 10.0

update_map_data_from_image(heightmap_image, height_min, height_max)
```

**Note:** If you need to use a spacing different than 1 unit, you can adjust the [Node3D.scale](class_node3d.md) of the shape. However, keep in mind that GodotPhysics3D does not support non-uniform scaling: you'll need to scale the Y axis by the same amount as the X and Z axes, which means the values in `map_data` will need to be pre-scaled by the inverse of that scale. Also note that GodotPhysics3D does not support scaling at all for dynamic bodies (that is, non-frozen [RigidBody3D](class_rigidbody3d.md) nodes); to use a scaled **HeightMapShape3D** with those, you will need to use Jolt Physics.



## Properties




```text
+-----------------------------------------------------+-------------------------------------------------------------+------------------------------------+
| :ref:`PackedFloat32Array<class_PackedFloat32Array>` | :ref:`map_data<class_HeightMapShape3D_property_map_data>`   | ``PackedFloat32Array(0, 0, 0, 0)`` |
+-----------------------------------------------------+-------------------------------------------------------------+------------------------------------+
| :ref:`int<class_int>`                               | :ref:`map_depth<class_HeightMapShape3D_property_map_depth>` | ``2``                              |
+-----------------------------------------------------+-------------------------------------------------------------+------------------------------------+
| :ref:`int<class_int>`                               | :ref:`map_width<class_HeightMapShape3D_property_map_width>` | ``2``                              |
+-----------------------------------------------------+-------------------------------------------------------------+------------------------------------+
```




## Methods




```text
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`get_max_height<class_HeightMapShape3D_method_get_max_height>`\ (\ ) |const|                                                                                                                                    |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`get_min_height<class_HeightMapShape3D_method_get_min_height>`\ (\ ) |const|                                                                                                                                    |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`update_map_data_from_image<class_HeightMapShape3D_method_update_map_data_from_image>`\ (\ image\: :ref:`Image<class_Image>`, height_min\: :ref:`float<class_float>`, height_max\: :ref:`float<class_float>`\ ) |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_map_data**\ (\ value\: [PackedFloat32Array](class_packedfloat32array.md)\ )
- [PackedFloat32Array](class_packedfloat32array.md) **get_map_data**\ (\ )

Heightmap data. The array's size must be equal to `map_width` multiplied by `map_depth`.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedFloat32Array](class_packedfloat32array.md) for more details.


----





- |void| **set_map_depth**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_map_depth**\ (\ )

Number of vertices in the depth of the heightmap. Changing this will resize the `map_data`.


----





- |void| **set_map_width**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_map_width**\ (\ )

Number of vertices in the width of the heightmap. Changing this will resize the `map_data`.


----



## Method Descriptions





Returns the largest height value found in `map_data`. Recalculates only when `map_data` changes.


----




Returns the smallest height value found in `map_data`. Recalculates only when `map_data` changes.


----



|void| **update_map_data_from_image**\ (\ image\: [Image](class_image.md), height_min\: [float](class_float.md), height_max\: [float](class_float.md)\ ) `🔗`

Updates `map_data` with data read from an [Image](class_image.md) reference. Automatically resizes heightmap `map_width` and `map_depth` to fit the full image width and height.

The image needs to be in either [Image.FORMAT_RF](class_image.md) (32 bit), [Image.FORMAT_RH](class_image.md) (16 bit), or [Image.FORMAT_R8](class_image.md) (8 bit).

Each image pixel is read in as a float on the range from `0.0` (black pixel) to `1.0` (white pixel). This range value gets remapped to `height_min` and `height_max` to form the final height value.

**Note:** Using a heightmap with 16-bit or 32-bit data, stored in EXR or HDR format is recommended. Using 8-bit height data, or a format like PNG that Godot imports as 8-bit, will result in a terraced terrain.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [Shape3D](class_shape3d.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [CollisionShape3D](class_collisionshape3d.md) · [@GDScript](class_@gdscript.md) · [ConcavePolygonShape3D](class_concavepolygonshape3d.md) · [Image](class_image.md) · [Node3D](class_node3d.md) · [RigidBody3D](class_rigidbody3d.md) · [PackedFloat32Array](class_packedfloat32array.md) · [int](class_int.md) · [float](class_float.md)
