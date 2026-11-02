---
title: "Godot 4.7 - CSGPolygon3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_csgpolygon3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_csgpolygon3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_csgpolygon3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# CSGPolygon3D


**Inherits:** [CSGPrimitive3D](https://docs.godotengine.org/en/4.7/classes/class_csgprimitive3d.html) **<** [CSGShape3D](class_csgshape3d.md) **<** [GeometryInstance3D](class_geometryinstance3d.md) **<** [VisualInstance3D](class_visualinstance3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

Extrudes a 2D polygon shape to create a 3D mesh.



## Description


An array of 2D points is extruded to quickly and easily create a variety of 3D meshes. See also [CSGMesh3D](class_csgmesh3d.md) for using 3D meshes as CSG nodes.

**Note:** CSG nodes are intended to be used for level prototyping. Creating CSG nodes has a significant CPU cost compared to creating a [MeshInstance3D](class_meshinstance3d.md) with a [PrimitiveMesh](class_primitivemesh.md). Moving a CSG node within another CSG node also has a significant CPU cost, so it should be avoided during gameplay.



## Tutorials


- [Prototyping levels with CSG](../tutorials/3d/csg_tools.md)



## Properties




```text
+-------------------------------------------------------------+-----------------------------------------------------------------------------------+------------------------------------------------+
| :ref:`float<class_float>`                                   | :ref:`depth<class_CSGPolygon3D_property_depth>`                                   | ``1.0``                                        |
+-------------------------------------------------------------+-----------------------------------------------------------------------------------+------------------------------------------------+
| :ref:`Material<class_Material>`                             | :ref:`material<class_CSGPolygon3D_property_material>`                             |                                                |
+-------------------------------------------------------------+-----------------------------------------------------------------------------------+------------------------------------------------+
| :ref:`Mode<enum_CSGPolygon3D_Mode>`                         | :ref:`mode<class_CSGPolygon3D_property_mode>`                                     | ``0``                                          |
+-------------------------------------------------------------+-----------------------------------------------------------------------------------+------------------------------------------------+
| :ref:`bool<class_bool>`                                     | :ref:`path_continuous_u<class_CSGPolygon3D_property_path_continuous_u>`           |                                                |
+-------------------------------------------------------------+-----------------------------------------------------------------------------------+------------------------------------------------+
| :ref:`float<class_float>`                                   | :ref:`path_interval<class_CSGPolygon3D_property_path_interval>`                   |                                                |
+-------------------------------------------------------------+-----------------------------------------------------------------------------------+------------------------------------------------+
| :ref:`PathIntervalType<enum_CSGPolygon3D_PathIntervalType>` | :ref:`path_interval_type<class_CSGPolygon3D_property_path_interval_type>`         |                                                |
+-------------------------------------------------------------+-----------------------------------------------------------------------------------+------------------------------------------------+
| :ref:`bool<class_bool>`                                     | :ref:`path_joined<class_CSGPolygon3D_property_path_joined>`                       |                                                |
+-------------------------------------------------------------+-----------------------------------------------------------------------------------+------------------------------------------------+
| :ref:`bool<class_bool>`                                     | :ref:`path_local<class_CSGPolygon3D_property_path_local>`                         |                                                |
+-------------------------------------------------------------+-----------------------------------------------------------------------------------+------------------------------------------------+
| :ref:`NodePath<class_NodePath>`                             | :ref:`path_node<class_CSGPolygon3D_property_path_node>`                           |                                                |
+-------------------------------------------------------------+-----------------------------------------------------------------------------------+------------------------------------------------+
| :ref:`PathRotation<enum_CSGPolygon3D_PathRotation>`         | :ref:`path_rotation<class_CSGPolygon3D_property_path_rotation>`                   |                                                |
+-------------------------------------------------------------+-----------------------------------------------------------------------------------+------------------------------------------------+
| :ref:`bool<class_bool>`                                     | :ref:`path_rotation_accurate<class_CSGPolygon3D_property_path_rotation_accurate>` |                                                |
+-------------------------------------------------------------+-----------------------------------------------------------------------------------+------------------------------------------------+
| :ref:`float<class_float>`                                   | :ref:`path_simplify_angle<class_CSGPolygon3D_property_path_simplify_angle>`       |                                                |
+-------------------------------------------------------------+-----------------------------------------------------------------------------------+------------------------------------------------+
| :ref:`float<class_float>`                                   | :ref:`path_u_distance<class_CSGPolygon3D_property_path_u_distance>`               |                                                |
+-------------------------------------------------------------+-----------------------------------------------------------------------------------+------------------------------------------------+
| :ref:`PackedVector2Array<class_PackedVector2Array>`         | :ref:`polygon<class_CSGPolygon3D_property_polygon>`                               | ``PackedVector2Array(0, 0, 0, 1, 1, 1, 1, 0)`` |
+-------------------------------------------------------------+-----------------------------------------------------------------------------------+------------------------------------------------+
| :ref:`bool<class_bool>`                                     | :ref:`smooth_faces<class_CSGPolygon3D_property_smooth_faces>`                     | ``false``                                      |
+-------------------------------------------------------------+-----------------------------------------------------------------------------------+------------------------------------------------+
| :ref:`float<class_float>`                                   | :ref:`spin_degrees<class_CSGPolygon3D_property_spin_degrees>`                     |                                                |
+-------------------------------------------------------------+-----------------------------------------------------------------------------------+------------------------------------------------+
| :ref:`int<class_int>`                                       | :ref:`spin_sides<class_CSGPolygon3D_property_spin_sides>`                         |                                                |
+-------------------------------------------------------------+-----------------------------------------------------------------------------------+------------------------------------------------+
```



----



## Enumerations




enum **Mode**: `🔗`




The `polygon` shape is extruded along the negative Z axis.




The `polygon` shape is extruded by rotating it around the Y axis.




The `polygon` shape is extruded along the [Path3D](https://docs.godotengine.org/en/4.7/classes/class_path3d.html) specified in `path_node`.


----



enum **PathRotation**: `🔗`




The `polygon` shape is not rotated.

**Note:** Requires the path Z coordinates to continually decrease to ensure viable shapes.




The `polygon` shape is rotated along the path, but it is not rotated around the path axis.

**Note:** Requires the path Z coordinates to continually decrease to ensure viable shapes.




The `polygon` shape follows the path and its rotations around the path axis.


----



enum **PathIntervalType**: `🔗`




When `mode` is set to `MODE_PATH`, `path_interval` will determine the distance, in meters, each interval of the path will extrude.




When `mode` is set to `MODE_PATH`, `path_interval` will subdivide the polygons along the path.


----



## Property Descriptions






- |void| **set_depth**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_depth**\ (\ )

When `mode` is `MODE_DEPTH`, the depth of the extrusion.


----





- |void| **set_material**\ (\ value\: [Material](class_material.md)\ )
- [Material](class_material.md) **get_material**\ (\ )

Material to use for the resulting mesh. The UV maps the top half of the material to the extruded shape (U along the length of the extrusions and V around the outline of the `polygon`), the bottom-left quarter to the front end face, and the bottom-right quarter to the back end face.


----





- |void| **set_mode**\ (\ value\: `Mode`\ )
- `Mode` **get_mode**\ (\ )

The `mode` used to extrude the `polygon`.


----





- |void| **set_path_continuous_u**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_path_continuous_u**\ (\ )

When `mode` is `MODE_PATH`, by default, the top half of the `material` is stretched along the entire length of the extruded shape. If `false` the top half of the material is repeated every step of the extrusion.


----





- |void| **set_path_interval**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_path_interval**\ (\ )

When `mode` is `MODE_PATH`, the path interval or ratio of path points to extrusions.


----





- |void| **set_path_interval_type**\ (\ value\: `PathIntervalType`\ )
- `PathIntervalType` **get_path_interval_type**\ (\ )

When `mode` is `MODE_PATH`, this will determine if the interval should be by distance (`PATH_INTERVAL_DISTANCE`) or subdivision fractions (`PATH_INTERVAL_SUBDIVIDE`).


----





- |void| **set_path_joined**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_path_joined**\ (\ )

When `mode` is `MODE_PATH`, if `true` the ends of the path are joined, by adding an extrusion between the last and first points of the path.


----





- |void| **set_path_local**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_path_local**\ (\ )

When `mode` is `MODE_PATH`, if `true` the [Transform3D](class_transform3d.md) of the **CSGPolygon3D** is used as the starting point for the extrusions, not the [Transform3D](class_transform3d.md) of the `path_node`.


----





- |void| **set_path_node**\ (\ value\: [NodePath](class_nodepath.md)\ )
- [NodePath](class_nodepath.md) **get_path_node**\ (\ )

When `mode` is `MODE_PATH`, the location of the [Path3D](https://docs.godotengine.org/en/4.7/classes/class_path3d.html) object used to extrude the `polygon`.


----





- |void| **set_path_rotation**\ (\ value\: `PathRotation`\ )
- `PathRotation` **get_path_rotation**\ (\ )

When `mode` is `MODE_PATH`, the path rotation method used to rotate the `polygon` as it is extruded.


----





- |void| **set_path_rotation_accurate**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_path_rotation_accurate**\ (\ )

When `mode` is `MODE_PATH`, if `true` the polygon will be rotated according to the proper tangent of the path at the sampled points. If `false` an approximation is used, which decreases in accuracy as the number of subdivisions decreases.


----





- |void| **set_path_simplify_angle**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_path_simplify_angle**\ (\ )

When `mode` is `MODE_PATH`, extrusions that are less than this angle, will be merged together to reduce polygon count.


----





- |void| **set_path_u_distance**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_path_u_distance**\ (\ )

When `mode` is `MODE_PATH`, this is the distance along the path, in meters, the texture coordinates will tile. When set to 0, texture coordinates will match geometry exactly with no tiling.


----





- |void| **set_polygon**\ (\ value\: [PackedVector2Array](class_packedvector2array.md)\ )
- [PackedVector2Array](class_packedvector2array.md) **get_polygon**\ (\ )

The point array that defines the 2D polygon that is extruded. This can be a convex or concave polygon with 3 or more points. The polygon must *not* have any intersecting edges. Otherwise, triangulation will fail and no mesh will be generated.

**Note:** If only 1 or 2 points are defined in `polygon`, no mesh will be generated.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedVector2Array](class_packedvector2array.md) for more details.


----





- |void| **set_smooth_faces**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_smooth_faces**\ (\ )

If `true`, applies smooth shading to the extrusions.


----





- |void| **set_spin_degrees**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_spin_degrees**\ (\ )

When `mode` is `MODE_SPIN`, the total number of degrees the `polygon` is rotated when extruding.


----





- |void| **set_spin_sides**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_spin_sides**\ (\ )

When `mode` is `MODE_SPIN`, the number of extrusions made.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [CSGShape3D](class_csgshape3d.md) · [GeometryInstance3D](class_geometryinstance3d.md) · [VisualInstance3D](class_visualinstance3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [CSGMesh3D](class_csgmesh3d.md) · [MeshInstance3D](class_meshinstance3d.md) · [PrimitiveMesh](class_primitivemesh.md) · [float](class_float.md) · [Material](class_material.md) · [bool](class_bool.md) · [NodePath](class_nodepath.md) · [PackedVector2Array](class_packedvector2array.md) · [int](class_int.md) · [Transform3D](class_transform3d.md) · [Prototyping levels with CSG](../tutorials/3d/csg_tools.md)
