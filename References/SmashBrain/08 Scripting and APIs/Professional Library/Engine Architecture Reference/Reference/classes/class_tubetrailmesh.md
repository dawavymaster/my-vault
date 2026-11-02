---
title: "Godot 4.7 - TubeTrailMesh"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_tubetrailmesh.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_tubetrailmesh.rst) · [Unmodified local source](../../Source%20Files/classes/class_tubetrailmesh.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# TubeTrailMesh


**Inherits:** [PrimitiveMesh](class_primitivemesh.md) **<** [Mesh](class_mesh.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Represents a straight tube-shaped [PrimitiveMesh](class_primitivemesh.md) with variable width.



## Description


**TubeTrailMesh** represents a straight tube-shaped mesh with variable width. The tube is composed of a number of cylindrical sections, each with the same `section_length` and number of `section_rings`. A `curve` is sampled along the total length of the tube, meaning that the curve determines the radius of the tube along its length.

This primitive mesh is usually used for particle trails.



## Tutorials


- [3D Particle trails](../tutorials/3d/particles/trails.md)

- [Particle systems (3D)](https://docs.godotengine.org/en/4.7/tutorials/3d/particles/index.html)



## Properties




```text
+---------------------------+--------------------------------------------------------------------+----------+
| :ref:`bool<class_bool>`   | :ref:`cap_bottom<class_TubeTrailMesh_property_cap_bottom>`         | ``true`` |
+---------------------------+--------------------------------------------------------------------+----------+
| :ref:`bool<class_bool>`   | :ref:`cap_top<class_TubeTrailMesh_property_cap_top>`               | ``true`` |
+---------------------------+--------------------------------------------------------------------+----------+
| :ref:`Curve<class_Curve>` | :ref:`curve<class_TubeTrailMesh_property_curve>`                   |          |
+---------------------------+--------------------------------------------------------------------+----------+
| :ref:`int<class_int>`     | :ref:`radial_steps<class_TubeTrailMesh_property_radial_steps>`     | ``8``    |
+---------------------------+--------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`radius<class_TubeTrailMesh_property_radius>`                 | ``0.5``  |
+---------------------------+--------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`section_length<class_TubeTrailMesh_property_section_length>` | ``0.2``  |
+---------------------------+--------------------------------------------------------------------+----------+
| :ref:`int<class_int>`     | :ref:`section_rings<class_TubeTrailMesh_property_section_rings>`   | ``3``    |
+---------------------------+--------------------------------------------------------------------+----------+
| :ref:`int<class_int>`     | :ref:`sections<class_TubeTrailMesh_property_sections>`             | ``5``    |
+---------------------------+--------------------------------------------------------------------+----------+
```



----



## Property Descriptions






- |void| **set_cap_bottom**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_cap_bottom**\ (\ )

If `true`, generates a cap at the bottom of the tube. This can be set to `false` to speed up generation and rendering when the cap is never seen by the camera.


----





- |void| **set_cap_top**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_cap_top**\ (\ )

If `true`, generates a cap at the top of the tube. This can be set to `false` to speed up generation and rendering when the cap is never seen by the camera.


----





- |void| **set_curve**\ (\ value\: [Curve](class_curve.md)\ )
- [Curve](class_curve.md) **get_curve**\ (\ )

Determines the radius of the tube along its length. The radius of a particular section ring is obtained by multiplying the baseline `radius` by the value of this curve at the given distance. For values smaller than `0`, the faces will be inverted. Should be a unit [Curve](class_curve.md).


----





- |void| **set_radial_steps**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_radial_steps**\ (\ )

The number of sides on the tube. For example, a value of `5` means the tube will be pentagonal. Higher values result in a more detailed tube at the cost of performance.


----





- |void| **set_radius**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_radius**\ (\ )

The baseline radius of the tube. The radius of a particular section ring is obtained by multiplying this radius by the value of the `curve` at the given distance.


----





- |void| **set_section_length**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_section_length**\ (\ )

The length of a section of the tube.


----





- |void| **set_section_rings**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_section_rings**\ (\ )

The number of rings in a section. The `curve` is sampled on each ring to determine its radius. Higher values result in a more detailed tube at the cost of performance.


----





- |void| **set_sections**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_sections**\ (\ )

The total number of sections on the tube.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [PrimitiveMesh](class_primitivemesh.md) · [Mesh](class_mesh.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [bool](class_bool.md) · [Curve](class_curve.md) · [int](class_int.md) · [float](class_float.md) · [3D Particle trails](../tutorials/3d/particles/trails.md)
