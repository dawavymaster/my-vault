---
title: "Godot 4.7 - CSGMesh3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_csgmesh3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_csgmesh3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_csgmesh3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# CSGMesh3D


**Inherits:** [CSGPrimitive3D](https://docs.godotengine.org/en/4.7/classes/class_csgprimitive3d.html) **<** [CSGShape3D](class_csgshape3d.md) **<** [GeometryInstance3D](class_geometryinstance3d.md) **<** [VisualInstance3D](class_visualinstance3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A CSG Mesh shape that uses a mesh resource.



## Description


This CSG node allows you to use any mesh resource as a CSG shape, provided it is *manifold*. A manifold shape is closed, does not self-intersect, does not contain internal faces and has no edges that connect to more than two faces. See also [CSGPolygon3D](class_csgpolygon3d.md) for drawing 2D extruded polygons to be used as CSG nodes.

**Note:** CSG nodes are intended to be used for level prototyping. Creating CSG nodes has a significant CPU cost compared to creating a [MeshInstance3D](class_meshinstance3d.md) with a [PrimitiveMesh](class_primitivemesh.md). Moving a CSG node within another CSG node also has a significant CPU cost, so it should be avoided during gameplay.



## Tutorials


- [Prototyping levels with CSG](../tutorials/3d/csg_tools.md)



## Properties




```text
+---------------------------------+----------------------------------------------------+
| :ref:`Material<class_Material>` | :ref:`material<class_CSGMesh3D_property_material>` |
+---------------------------------+----------------------------------------------------+
| :ref:`Mesh<class_Mesh>`         | :ref:`mesh<class_CSGMesh3D_property_mesh>`         |
+---------------------------------+----------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_material**\ (\ value\: [Material](class_material.md)\ )
- [Material](class_material.md) **get_material**\ (\ )

The [Material](class_material.md) used in drawing the CSG shape.


----





- |void| **set_mesh**\ (\ value\: [Mesh](class_mesh.md)\ )
- [Mesh](class_mesh.md) **get_mesh**\ (\ )

The [Mesh](class_mesh.md) resource to use as a CSG shape.

**Note:** Some [Mesh](class_mesh.md) types such as [PlaneMesh](class_planemesh.md), [PointMesh](https://docs.godotengine.org/en/4.7/classes/class_pointmesh.html), [QuadMesh](https://docs.godotengine.org/en/4.7/classes/class_quadmesh.html), and [RibbonTrailMesh](class_ribbontrailmesh.md) are excluded from the type hint for this property, as these primitives are non-*manifold* and thus not compatible with the CSG algorithm.

**Note:** When using an [ArrayMesh](class_arraymesh.md), all vertex attributes except [Mesh.ARRAY_VERTEX](class_mesh.md), [Mesh.ARRAY_NORMAL](class_mesh.md) and [Mesh.ARRAY_TEX_UV](class_mesh.md) are left unused. Only [Mesh.ARRAY_VERTEX](class_mesh.md) and [Mesh.ARRAY_TEX_UV](class_mesh.md) will be passed to the GPU.

\ [Mesh.ARRAY_NORMAL](class_mesh.md) is only used to determine which faces require the use of flat shading. By default, CSGMesh will ignore the mesh's vertex normals, recalculate them for each vertex and use a smooth shader. If a flat shader is required for a face, ensure that all vertex normals of the face are approximately equal.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [CSGShape3D](class_csgshape3d.md) · [GeometryInstance3D](class_geometryinstance3d.md) · [VisualInstance3D](class_visualinstance3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [CSGPolygon3D](class_csgpolygon3d.md) · [MeshInstance3D](class_meshinstance3d.md) · [PrimitiveMesh](class_primitivemesh.md) · [Material](class_material.md) · [Mesh](class_mesh.md) · [PlaneMesh](class_planemesh.md) · [RibbonTrailMesh](class_ribbontrailmesh.md) · [ArrayMesh](class_arraymesh.md) · [Prototyping levels with CSG](../tutorials/3d/csg_tools.md)
