---
title: "Godot 4.7 - RibbonTrailMesh"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_ribbontrailmesh.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_ribbontrailmesh.rst) · [Unmodified local source](../../Source%20Files/classes/class_ribbontrailmesh.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# RibbonTrailMesh


**Inherits:** [PrimitiveMesh](class_primitivemesh.md) **<** [Mesh](class_mesh.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Represents a straight ribbon-shaped [PrimitiveMesh](class_primitivemesh.md) with variable width.



## Description


**RibbonTrailMesh** represents a straight ribbon-shaped mesh with variable width. The ribbon is composed of a number of flat or cross-shaped sections, each with the same `section_length` and number of `section_segments`. A `curve` is sampled along the total length of the ribbon, meaning that the curve determines the size of the ribbon along its length.

This primitive mesh is usually used for particle trails.



## Tutorials


- [3D Particle trails](../tutorials/3d/particles/trails.md)

- [Particle systems (3D)](https://docs.godotengine.org/en/4.7/tutorials/3d/particles/index.html)



## Properties




```text
+------------------------------------------+--------------------------------------------------------------------------+---------+
| :ref:`Curve<class_Curve>`                | :ref:`curve<class_RibbonTrailMesh_property_curve>`                       |         |
+------------------------------------------+--------------------------------------------------------------------------+---------+
| :ref:`float<class_float>`                | :ref:`section_length<class_RibbonTrailMesh_property_section_length>`     | ``0.2`` |
+------------------------------------------+--------------------------------------------------------------------------+---------+
| :ref:`int<class_int>`                    | :ref:`section_segments<class_RibbonTrailMesh_property_section_segments>` | ``3``   |
+------------------------------------------+--------------------------------------------------------------------------+---------+
| :ref:`int<class_int>`                    | :ref:`sections<class_RibbonTrailMesh_property_sections>`                 | ``5``   |
+------------------------------------------+--------------------------------------------------------------------------+---------+
| :ref:`Shape<enum_RibbonTrailMesh_Shape>` | :ref:`shape<class_RibbonTrailMesh_property_shape>`                       | ``1``   |
+------------------------------------------+--------------------------------------------------------------------------+---------+
| :ref:`float<class_float>`                | :ref:`size<class_RibbonTrailMesh_property_size>`                         | ``1.0`` |
+------------------------------------------+--------------------------------------------------------------------------+---------+
```



----



## Enumerations




enum **Shape**: `🔗`




Gives the mesh a single flat face.




Gives the mesh two perpendicular flat faces, making a cross shape.


----



## Property Descriptions






- |void| **set_curve**\ (\ value\: [Curve](class_curve.md)\ )
- [Curve](class_curve.md) **get_curve**\ (\ )

Determines the size of the ribbon along its length. The size of a particular section segment is obtained by multiplying the baseline `size` by the value of this curve at the given distance. For values smaller than `0`, the faces will be inverted. Should be a unit [Curve](class_curve.md).


----





- |void| **set_section_length**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_section_length**\ (\ )

The length of a section of the ribbon.


----





- |void| **set_section_segments**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_section_segments**\ (\ )

The number of segments in a section. The `curve` is sampled on each segment to determine its size. Higher values result in a more detailed ribbon at the cost of performance.


----





- |void| **set_sections**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_sections**\ (\ )

The total number of sections on the ribbon.


----





- |void| **set_shape**\ (\ value\: `Shape`\ )
- `Shape` **get_shape**\ (\ )

Determines the shape of the ribbon.


----





- |void| **set_size**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_size**\ (\ )

The baseline size of the ribbon. The size of a particular section segment is obtained by multiplying this size by the value of the `curve` at the given distance.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [PrimitiveMesh](class_primitivemesh.md) · [Mesh](class_mesh.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Curve](class_curve.md) · [float](class_float.md) · [int](class_int.md) · [3D Particle trails](../tutorials/3d/particles/trails.md)
