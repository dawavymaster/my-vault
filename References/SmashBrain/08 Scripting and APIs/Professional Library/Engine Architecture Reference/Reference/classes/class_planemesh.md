---
title: "Godot 4.7 - PlaneMesh"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_planemesh.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_planemesh.rst) · [Unmodified local source](../../Source%20Files/classes/class_planemesh.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# PlaneMesh


**Inherits:** [PrimitiveMesh](class_primitivemesh.md) **<** [Mesh](class_mesh.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [QuadMesh](https://docs.godotengine.org/en/4.7/classes/class_quadmesh.html)

Class representing a planar [PrimitiveMesh](class_primitivemesh.md).



## Description


Class representing a planar [PrimitiveMesh](class_primitivemesh.md). This flat mesh does not have a thickness. By default, this mesh is aligned on the X and Z axes; this default rotation isn't suited for use with billboarded materials. For billboarded materials, change `orientation` to `FACE_Z`.

**Note:** When using a large textured **PlaneMesh** (e.g. as a floor), you may stumble upon UV jittering issues depending on the camera angle. To solve this, increase `subdivide_depth` and `subdivide_width` until you no longer notice UV jittering.



## Properties




```text
+------------------------------------------------+------------------------------------------------------------------+----------------------+
| :ref:`Vector3<class_Vector3>`                  | :ref:`center_offset<class_PlaneMesh_property_center_offset>`     | ``Vector3(0, 0, 0)`` |
+------------------------------------------------+------------------------------------------------------------------+----------------------+
| :ref:`Orientation<enum_PlaneMesh_Orientation>` | :ref:`orientation<class_PlaneMesh_property_orientation>`         | ``1``                |
+------------------------------------------------+------------------------------------------------------------------+----------------------+
| :ref:`Vector2<class_Vector2>`                  | :ref:`size<class_PlaneMesh_property_size>`                       | ``Vector2(2, 2)``    |
+------------------------------------------------+------------------------------------------------------------------+----------------------+
| :ref:`int<class_int>`                          | :ref:`subdivide_depth<class_PlaneMesh_property_subdivide_depth>` | ``0``                |
+------------------------------------------------+------------------------------------------------------------------+----------------------+
| :ref:`int<class_int>`                          | :ref:`subdivide_width<class_PlaneMesh_property_subdivide_width>` | ``0``                |
+------------------------------------------------+------------------------------------------------------------------+----------------------+
```



----



## Enumerations




enum **Orientation**: `🔗`




**PlaneMesh** will face the positive X-axis.




**PlaneMesh** will face the positive Y-axis. This matches the behavior of the **PlaneMesh** in Godot 3.x.




**PlaneMesh** will face the positive Z-axis. This matches the behavior of the QuadMesh in Godot 3.x.


----



## Property Descriptions






- |void| **set_center_offset**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_center_offset**\ (\ )

Offset of the generated plane. Useful for particles.


----





- |void| **set_orientation**\ (\ value\: `Orientation`\ )
- `Orientation` **get_orientation**\ (\ )

Direction that the **PlaneMesh** is facing.


----





- |void| **set_size**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_size**\ (\ )

Size of the generated plane.


----





- |void| **set_subdivide_depth**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_subdivide_depth**\ (\ )

Number of subdivision along the Z axis.


----





- |void| **set_subdivide_width**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_subdivide_width**\ (\ )

Number of subdivision along the X axis.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [PrimitiveMesh](class_primitivemesh.md) · [Mesh](class_mesh.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Vector3](class_vector3.md) · [Vector2](class_vector2.md) · [int](class_int.md)
