---
title: "Godot 4.7 - CSGCylinder3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_csgcylinder3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_csgcylinder3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_csgcylinder3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# CSGCylinder3D


**Inherits:** [CSGPrimitive3D](https://docs.godotengine.org/en/4.7/classes/class_csgprimitive3d.html) **<** [CSGShape3D](class_csgshape3d.md) **<** [GeometryInstance3D](class_geometryinstance3d.md) **<** [VisualInstance3D](class_visualinstance3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A CSG Cylinder shape.



## Description


This node allows you to create a cylinder (or cone) for use with the CSG system.

**Note:** CSG nodes are intended to be used for level prototyping. Creating CSG nodes has a significant CPU cost compared to creating a [MeshInstance3D](class_meshinstance3d.md) with a [PrimitiveMesh](class_primitivemesh.md). Moving a CSG node within another CSG node also has a significant CPU cost, so it should be avoided during gameplay.



## Tutorials


- [Prototyping levels with CSG](../tutorials/3d/csg_tools.md)



## Properties




```text
+---------------------------------+----------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`         | :ref:`cone<class_CSGCylinder3D_property_cone>`                 | ``false`` |
+---------------------------------+----------------------------------------------------------------+-----------+
| :ref:`float<class_float>`       | :ref:`height<class_CSGCylinder3D_property_height>`             | ``2.0``   |
+---------------------------------+----------------------------------------------------------------+-----------+
| :ref:`Material<class_Material>` | :ref:`material<class_CSGCylinder3D_property_material>`         |           |
+---------------------------------+----------------------------------------------------------------+-----------+
| :ref:`float<class_float>`       | :ref:`radius<class_CSGCylinder3D_property_radius>`             | ``0.5``   |
+---------------------------------+----------------------------------------------------------------+-----------+
| :ref:`int<class_int>`           | :ref:`sides<class_CSGCylinder3D_property_sides>`               | ``8``     |
+---------------------------------+----------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`         | :ref:`smooth_faces<class_CSGCylinder3D_property_smooth_faces>` | ``true``  |
+---------------------------------+----------------------------------------------------------------+-----------+
```



----



## Property Descriptions






- |void| **set_cone**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_cone**\ (\ )

If `true` a cone is created, the `radius` will only apply to one side.


----





- |void| **set_height**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_height**\ (\ )

The height of the cylinder.


----





- |void| **set_material**\ (\ value\: [Material](class_material.md)\ )
- [Material](class_material.md) **get_material**\ (\ )

The material used to render the cylinder.


----





- |void| **set_radius**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_radius**\ (\ )

The radius of the cylinder.


----





- |void| **set_sides**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_sides**\ (\ )

The number of sides of the cylinder, the higher this number the more detail there will be in the cylinder.


----





- |void| **set_smooth_faces**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_smooth_faces**\ (\ )

If `true` the normals of the cylinder are set to give a smooth effect making the cylinder seem rounded. If `false` the cylinder will have a flat shaded look.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [CSGShape3D](class_csgshape3d.md) · [GeometryInstance3D](class_geometryinstance3d.md) · [VisualInstance3D](class_visualinstance3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [MeshInstance3D](class_meshinstance3d.md) · [PrimitiveMesh](class_primitivemesh.md) · [bool](class_bool.md) · [float](class_float.md) · [Material](class_material.md) · [int](class_int.md) · [Prototyping levels with CSG](../tutorials/3d/csg_tools.md)
