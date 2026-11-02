---
title: "Godot 4.7 - CSGTorus3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_csgtorus3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_csgtorus3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_csgtorus3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# CSGTorus3D


**Inherits:** [CSGPrimitive3D](https://docs.godotengine.org/en/4.7/classes/class_csgprimitive3d.html) **<** [CSGShape3D](class_csgshape3d.md) **<** [GeometryInstance3D](class_geometryinstance3d.md) **<** [VisualInstance3D](class_visualinstance3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A CSG Torus shape.



## Description


This node allows you to create a torus for use with the CSG system.

**Note:** CSG nodes are intended to be used for level prototyping. Creating CSG nodes has a significant CPU cost compared to creating a [MeshInstance3D](class_meshinstance3d.md) with a [PrimitiveMesh](class_primitivemesh.md). Moving a CSG node within another CSG node also has a significant CPU cost, so it should be avoided during gameplay.



## Tutorials


- [Prototyping levels with CSG](../tutorials/3d/csg_tools.md)



## Properties




```text
+---------------------------------+-------------------------------------------------------------+----------+
| :ref:`float<class_float>`       | :ref:`inner_radius<class_CSGTorus3D_property_inner_radius>` | ``0.5``  |
+---------------------------------+-------------------------------------------------------------+----------+
| :ref:`Material<class_Material>` | :ref:`material<class_CSGTorus3D_property_material>`         |          |
+---------------------------------+-------------------------------------------------------------+----------+
| :ref:`float<class_float>`       | :ref:`outer_radius<class_CSGTorus3D_property_outer_radius>` | ``1.0``  |
+---------------------------------+-------------------------------------------------------------+----------+
| :ref:`int<class_int>`           | :ref:`ring_sides<class_CSGTorus3D_property_ring_sides>`     | ``6``    |
+---------------------------------+-------------------------------------------------------------+----------+
| :ref:`int<class_int>`           | :ref:`sides<class_CSGTorus3D_property_sides>`               | ``8``    |
+---------------------------------+-------------------------------------------------------------+----------+
| :ref:`bool<class_bool>`         | :ref:`smooth_faces<class_CSGTorus3D_property_smooth_faces>` | ``true`` |
+---------------------------------+-------------------------------------------------------------+----------+
```



----



## Property Descriptions






- |void| **set_inner_radius**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_inner_radius**\ (\ )

The inner radius of the torus.


----





- |void| **set_material**\ (\ value\: [Material](class_material.md)\ )
- [Material](class_material.md) **get_material**\ (\ )

The material used to render the torus.


----





- |void| **set_outer_radius**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_outer_radius**\ (\ )

The outer radius of the torus.


----





- |void| **set_ring_sides**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_ring_sides**\ (\ )

The number of edges each ring of the torus is constructed of.


----





- |void| **set_sides**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_sides**\ (\ )

The number of slices the torus is constructed of.


----





- |void| **set_smooth_faces**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_smooth_faces**\ (\ )

If `true` the normals of the torus are set to give a smooth effect making the torus seem rounded. If `false` the torus will have a flat shaded look.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [CSGShape3D](class_csgshape3d.md) · [GeometryInstance3D](class_geometryinstance3d.md) · [VisualInstance3D](class_visualinstance3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [MeshInstance3D](class_meshinstance3d.md) · [PrimitiveMesh](class_primitivemesh.md) · [float](class_float.md) · [Material](class_material.md) · [int](class_int.md) · [bool](class_bool.md) · [Prototyping levels with CSG](../tutorials/3d/csg_tools.md)
