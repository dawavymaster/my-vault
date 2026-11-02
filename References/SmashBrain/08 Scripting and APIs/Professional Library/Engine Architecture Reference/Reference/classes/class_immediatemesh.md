---
title: "Godot 4.7 - ImmediateMesh"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_immediatemesh.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_immediatemesh.rst) · [Unmodified local source](../../Source%20Files/classes/class_immediatemesh.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ImmediateMesh


**Inherits:** [Mesh](class_mesh.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Mesh optimized for creating geometry manually.



## Description


A mesh type optimized for creating geometry manually, similar to OpenGL 1.x immediate mode.

Here's a sample on how to generate a triangular face:




```gdscript
var mesh = ImmediateMesh.new()
mesh.surface_begin(Mesh.PRIMITIVE_TRIANGLES)
mesh.surface_add_vertex(Vector3.LEFT)
mesh.surface_add_vertex(Vector3.FORWARD)
mesh.surface_add_vertex(Vector3.ZERO)
mesh.surface_end()
```


```csharp
var mesh = new ImmediateMesh();
mesh.SurfaceBegin(Mesh.PrimitiveType.Triangles);
mesh.SurfaceAddVertex(Vector3.Left);
mesh.SurfaceAddVertex(Vector3.Forward);
mesh.SurfaceAddVertex(Vector3.Zero);
mesh.SurfaceEnd();
```

**Note:** Generating complex geometries with **ImmediateMesh** is highly inefficient. Instead, it is designed to generate simple geometry that changes often.



## Tutorials


- [Using ImmediateMesh](../tutorials/3d/procedural_geometry/immediatemesh.md)



## Methods




```text
+--------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`clear_surfaces<class_ImmediateMesh_method_clear_surfaces>`\ (\ )                                                                                                             |
+--------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`surface_add_vertex<class_ImmediateMesh_method_surface_add_vertex>`\ (\ vertex\: :ref:`Vector3<class_Vector3>`\ )                                                             |
+--------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`surface_add_vertex_2d<class_ImmediateMesh_method_surface_add_vertex_2d>`\ (\ vertex\: :ref:`Vector2<class_Vector2>`\ )                                                       |
+--------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`surface_begin<class_ImmediateMesh_method_surface_begin>`\ (\ primitive\: :ref:`PrimitiveType<enum_Mesh_PrimitiveType>`, material\: :ref:`Material<class_Material>` = null\ ) |
+--------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`surface_end<class_ImmediateMesh_method_surface_end>`\ (\ )                                                                                                                   |
+--------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`surface_set_color<class_ImmediateMesh_method_surface_set_color>`\ (\ color\: :ref:`Color<class_Color>`\ )                                                                    |
+--------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`surface_set_normal<class_ImmediateMesh_method_surface_set_normal>`\ (\ normal\: :ref:`Vector3<class_Vector3>`\ )                                                             |
+--------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`surface_set_tangent<class_ImmediateMesh_method_surface_set_tangent>`\ (\ tangent\: :ref:`Plane<class_Plane>`\ )                                                              |
+--------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`surface_set_uv<class_ImmediateMesh_method_surface_set_uv>`\ (\ uv\: :ref:`Vector2<class_Vector2>`\ )                                                                         |
+--------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`surface_set_uv2<class_ImmediateMesh_method_surface_set_uv2>`\ (\ uv2\: :ref:`Vector2<class_Vector2>`\ )                                                                      |
+--------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions




|void| **clear_surfaces**\ (\ ) `🔗`

Clear all surfaces.


----



|void| **surface_add_vertex**\ (\ vertex\: [Vector3](class_vector3.md)\ ) `🔗`

Add a 3D vertex using the current attributes previously set.


----



|void| **surface_add_vertex_2d**\ (\ vertex\: [Vector2](class_vector2.md)\ ) `🔗`

Add a 2D vertex using the current attributes previously set.


----



|void| **surface_begin**\ (\ primitive\: [PrimitiveType](class_mesh.md), material\: [Material](class_material.md) = null\ ) `🔗`

Begin a new surface.


----



|void| **surface_end**\ (\ ) `🔗`

End and commit current surface. Note that surface being created will not be visible until this function is called.


----



|void| **surface_set_color**\ (\ color\: [Color](class_color.md)\ ) `🔗`

Set the color attribute that will be pushed with the next vertex.


----



|void| **surface_set_normal**\ (\ normal\: [Vector3](class_vector3.md)\ ) `🔗`

Set the normal attribute that will be pushed with the next vertex.


----



|void| **surface_set_tangent**\ (\ tangent\: [Plane](class_plane.md)\ ) `🔗`

Set the tangent attribute that will be pushed with the next vertex.

**Note:** Even though `tangent` is a [Plane](class_plane.md), it does not directly represent the tangent plane. Its [Plane.x](class_plane.md), [Plane.y](class_plane.md), and [Plane.z](class_plane.md) represent the tangent vector and [Plane.d](class_plane.md) should be either `-1` or `1`. See also [Mesh.ARRAY_TANGENT](class_mesh.md).


----



|void| **surface_set_uv**\ (\ uv\: [Vector2](class_vector2.md)\ ) `🔗`

Set the UV attribute that will be pushed with the next vertex.


----



|void| **surface_set_uv2**\ (\ uv2\: [Vector2](class_vector2.md)\ ) `🔗`

Set the UV2 attribute that will be pushed with the next vertex.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Mesh](class_mesh.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Vector3](class_vector3.md) · [Vector2](class_vector2.md) · [Material](class_material.md) · [Color](class_color.md) · [Plane](class_plane.md) · [Using ImmediateMesh](../tutorials/3d/procedural_geometry/immediatemesh.md)
