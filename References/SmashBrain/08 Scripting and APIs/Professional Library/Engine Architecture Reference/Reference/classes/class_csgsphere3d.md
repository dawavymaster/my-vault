---
title: "Godot 4.7 - CSGSphere3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_csgsphere3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_csgsphere3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_csgsphere3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# CSGSphere3D


**Inherits:** [CSGPrimitive3D](https://docs.godotengine.org/en/4.7/classes/class_csgprimitive3d.html) **<** [CSGShape3D](class_csgshape3d.md) **<** [GeometryInstance3D](class_geometryinstance3d.md) **<** [VisualInstance3D](class_visualinstance3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A CSG Sphere shape.



## Description


This node allows you to create a sphere for use with the CSG system.

**Note:** CSG nodes are intended to be used for level prototyping. Creating CSG nodes has a significant CPU cost compared to creating a [MeshInstance3D](class_meshinstance3d.md) with a [PrimitiveMesh](class_primitivemesh.md). Moving a CSG node within another CSG node also has a significant CPU cost, so it should be avoided during gameplay.



## Tutorials


- [Prototyping levels with CSG](../tutorials/3d/csg_tools.md)



## Properties




```text
+---------------------------------+--------------------------------------------------------------------+----------+
| :ref:`Material<class_Material>` | :ref:`material<class_CSGSphere3D_property_material>`               |          |
+---------------------------------+--------------------------------------------------------------------+----------+
| :ref:`int<class_int>`           | :ref:`radial_segments<class_CSGSphere3D_property_radial_segments>` | ``12``   |
+---------------------------------+--------------------------------------------------------------------+----------+
| :ref:`float<class_float>`       | :ref:`radius<class_CSGSphere3D_property_radius>`                   | ``0.5``  |
+---------------------------------+--------------------------------------------------------------------+----------+
| :ref:`int<class_int>`           | :ref:`rings<class_CSGSphere3D_property_rings>`                     | ``6``    |
+---------------------------------+--------------------------------------------------------------------+----------+
| :ref:`bool<class_bool>`         | :ref:`smooth_faces<class_CSGSphere3D_property_smooth_faces>`       | ``true`` |
+---------------------------------+--------------------------------------------------------------------+----------+
```



----



## Property Descriptions






- |void| **set_material**\ (\ value\: [Material](class_material.md)\ )
- [Material](class_material.md) **get_material**\ (\ )

The material used to render the sphere.


----





- |void| **set_radial_segments**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_radial_segments**\ (\ )

Number of vertical slices for the sphere.


----





- |void| **set_radius**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_radius**\ (\ )

Radius of the sphere.


----





- |void| **set_rings**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_rings**\ (\ )

Number of horizontal slices for the sphere.


----





- |void| **set_smooth_faces**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_smooth_faces**\ (\ )

If `true` the normals of the sphere are set to give a smooth effect making the sphere seem rounded. If `false` the sphere will have a flat shaded look.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [CSGShape3D](class_csgshape3d.md) · [GeometryInstance3D](class_geometryinstance3d.md) · [VisualInstance3D](class_visualinstance3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [MeshInstance3D](class_meshinstance3d.md) · [PrimitiveMesh](class_primitivemesh.md) · [Material](class_material.md) · [int](class_int.md) · [float](class_float.md) · [bool](class_bool.md) · [Prototyping levels with CSG](../tutorials/3d/csg_tools.md)
