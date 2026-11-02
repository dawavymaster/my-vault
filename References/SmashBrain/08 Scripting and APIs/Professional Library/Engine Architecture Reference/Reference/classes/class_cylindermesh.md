---
title: "Godot 4.7 - CylinderMesh"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_cylindermesh.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_cylindermesh.rst) · [Unmodified local source](../../Source%20Files/classes/class_cylindermesh.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# CylinderMesh


**Inherits:** [PrimitiveMesh](class_primitivemesh.md) **<** [Mesh](class_mesh.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Class representing a cylindrical [PrimitiveMesh](class_primitivemesh.md).



## Description


Class representing a cylindrical [PrimitiveMesh](class_primitivemesh.md). This class can be used to create cones by setting either the `top_radius` or `bottom_radius` properties to `0.0`.



## Properties




```text
+---------------------------+---------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`bottom_radius<class_CylinderMesh_property_bottom_radius>`     | ``0.5``  |
+---------------------------+---------------------------------------------------------------------+----------+
| :ref:`bool<class_bool>`   | :ref:`cap_bottom<class_CylinderMesh_property_cap_bottom>`           | ``true`` |
+---------------------------+---------------------------------------------------------------------+----------+
| :ref:`bool<class_bool>`   | :ref:`cap_top<class_CylinderMesh_property_cap_top>`                 | ``true`` |
+---------------------------+---------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`height<class_CylinderMesh_property_height>`                   | ``2.0``  |
+---------------------------+---------------------------------------------------------------------+----------+
| :ref:`int<class_int>`     | :ref:`radial_segments<class_CylinderMesh_property_radial_segments>` | ``64``   |
+---------------------------+---------------------------------------------------------------------+----------+
| :ref:`int<class_int>`     | :ref:`rings<class_CylinderMesh_property_rings>`                     | ``4``    |
+---------------------------+---------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`top_radius<class_CylinderMesh_property_top_radius>`           | ``0.5``  |
+---------------------------+---------------------------------------------------------------------+----------+
```



----



## Property Descriptions






- |void| **set_bottom_radius**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_bottom_radius**\ (\ )

Bottom radius of the cylinder. If set to `0.0`, the bottom faces will not be generated, resulting in a conic shape. See also `cap_bottom`.


----





- |void| **set_cap_bottom**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_cap_bottom**\ (\ )

If `true`, generates a cap at the bottom of the cylinder. This can be set to `false` to speed up generation and rendering when the cap is never seen by the camera. See also `bottom_radius`.

**Note:** If `bottom_radius` is `0.0`, cap generation is always skipped even if `cap_bottom` is `true`.


----





- |void| **set_cap_top**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_cap_top**\ (\ )

If `true`, generates a cap at the top of the cylinder. This can be set to `false` to speed up generation and rendering when the cap is never seen by the camera. See also `top_radius`.

**Note:** If `top_radius` is `0.0`, cap generation is always skipped even if `cap_top` is `true`.


----





- |void| **set_height**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_height**\ (\ )

Full height of the cylinder.


----





- |void| **set_radial_segments**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_radial_segments**\ (\ )

Number of radial segments on the cylinder. Higher values result in a more detailed cylinder/cone at the cost of performance.


----





- |void| **set_rings**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_rings**\ (\ )

Number of edge rings along the height of the cylinder. Changing `rings` does not have any visual impact unless a shader or procedural mesh tool is used to alter the vertex data. Higher values result in more subdivisions, which can be used to create smoother-looking effects with shaders or procedural mesh tools (at the cost of performance). When not altering the vertex data using a shader or procedural mesh tool, `rings` should be kept to its default value.


----





- |void| **set_top_radius**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_top_radius**\ (\ )

Top radius of the cylinder. If set to `0.0`, the top faces will not be generated, resulting in a conic shape. See also `cap_top`.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [PrimitiveMesh](class_primitivemesh.md) · [Mesh](class_mesh.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [float](class_float.md) · [bool](class_bool.md) · [int](class_int.md)
