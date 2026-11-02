---
title: "Godot 4.7 - PrimitiveMesh"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_primitivemesh.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_primitivemesh.rst) · [Unmodified local source](../../Source%20Files/classes/class_primitivemesh.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# PrimitiveMesh


**Inherits:** [Mesh](class_mesh.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [BoxMesh](https://docs.godotengine.org/en/4.7/classes/class_boxmesh.html), [CapsuleMesh](https://docs.godotengine.org/en/4.7/classes/class_capsulemesh.html), [CylinderMesh](class_cylindermesh.md), [PlaneMesh](class_planemesh.md), [PointMesh](https://docs.godotengine.org/en/4.7/classes/class_pointmesh.html), [PrismMesh](https://docs.godotengine.org/en/4.7/classes/class_prismmesh.html), [RibbonTrailMesh](class_ribbontrailmesh.md), [SphereMesh](https://docs.godotengine.org/en/4.7/classes/class_spheremesh.html), [TextMesh](class_textmesh.md), [TorusMesh](https://docs.godotengine.org/en/4.7/classes/class_torusmesh.html), [TubeTrailMesh](class_tubetrailmesh.md)

Base class for all primitive meshes. Handles applying a [Material](class_material.md) to a primitive mesh.



## Description


Base class for all primitive meshes. Handles applying a [Material](class_material.md) to a primitive mesh. Examples include [BoxMesh](https://docs.godotengine.org/en/4.7/classes/class_boxmesh.html), [CapsuleMesh](https://docs.godotengine.org/en/4.7/classes/class_capsulemesh.html), [CylinderMesh](class_cylindermesh.md), [PlaneMesh](class_planemesh.md), [PrismMesh](https://docs.godotengine.org/en/4.7/classes/class_prismmesh.html), and [SphereMesh](https://docs.godotengine.org/en/4.7/classes/class_spheremesh.html).



## Properties




```text
+---------------------------------+--------------------------------------------------------------+----------------------------+
| :ref:`bool<class_bool>`         | :ref:`add_uv2<class_PrimitiveMesh_property_add_uv2>`         | ``false``                  |
+---------------------------------+--------------------------------------------------------------+----------------------------+
| :ref:`AABB<class_AABB>`         | :ref:`custom_aabb<class_PrimitiveMesh_property_custom_aabb>` | ``AABB(0, 0, 0, 0, 0, 0)`` |
+---------------------------------+--------------------------------------------------------------+----------------------------+
| :ref:`bool<class_bool>`         | :ref:`flip_faces<class_PrimitiveMesh_property_flip_faces>`   | ``false``                  |
+---------------------------------+--------------------------------------------------------------+----------------------------+
| :ref:`Material<class_Material>` | :ref:`material<class_PrimitiveMesh_property_material>`       |                            |
+---------------------------------+--------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`       | :ref:`uv2_padding<class_PrimitiveMesh_property_uv2_padding>` | ``2.0``                    |
+---------------------------------+--------------------------------------------------------------+----------------------------+
```




## Methods




```text
+---------------------------+----------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>` | :ref:`_create_mesh_array<class_PrimitiveMesh_private_method__create_mesh_array>`\ (\ ) |virtual| |const| |
+---------------------------+----------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>` | :ref:`get_mesh_arrays<class_PrimitiveMesh_method_get_mesh_arrays>`\ (\ ) |const|                         |
+---------------------------+----------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`request_update<class_PrimitiveMesh_method_request_update>`\ (\ )                                   |
+---------------------------+----------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_add_uv2**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_add_uv2**\ (\ )

If set, generates UV2 UV coordinates applying a padding using the `uv2_padding` setting. UV2 is needed for lightmapping.


----





- |void| **set_custom_aabb**\ (\ value\: [AABB](class_aabb.md)\ )
- [AABB](class_aabb.md) **get_custom_aabb**\ (\ )

Overrides the [AABB](class_aabb.md) with one defined by user for use with frustum culling. Especially useful to avoid unexpected culling when using a shader to offset vertices.


----





- |void| **set_flip_faces**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_flip_faces**\ (\ )

If `true`, the order of the vertices in each triangle is reversed, resulting in the backside of the mesh being drawn.

This gives the same result as using [BaseMaterial3D.CULL_FRONT](class_basematerial3d.md) in [BaseMaterial3D.cull_mode](class_basematerial3d.md).


----





- |void| **set_material**\ (\ value\: [Material](class_material.md)\ )
- [Material](class_material.md) **get_material**\ (\ )

The current [Material](class_material.md) of the primitive mesh.


----





- |void| **set_uv2_padding**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_uv2_padding**\ (\ )

If `add_uv2` is set, specifies the padding in pixels applied along seams of the mesh. Lower padding values allow making better use of the lightmap texture (resulting in higher texel density), but may introduce visible lightmap bleeding along edges.

If the size of the lightmap texture can't be determined when generating the mesh, UV2 is calculated assuming a texture size of 1024x1024.


----



## Method Descriptions





Override this method to customize how this primitive mesh should be generated. Should return an [Array](class_array.md) where each element is another Array of values required for the mesh (see the [ArrayType](class_mesh.md) constants).


----




Returns the mesh arrays used to make up the surface of this primitive mesh.

**Example:** Pass the result to [ArrayMesh.add_surface_from_arrays()](class_arraymesh.md) to create a new surface:




```gdscript
var c = CylinderMesh.new()
var arr_mesh = ArrayMesh.new()
arr_mesh.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, c.get_mesh_arrays())
```


```csharp
var c = new CylinderMesh();
var arrMesh = new ArrayMesh();
arrMesh.AddSurfaceFromArrays(Mesh.PrimitiveType.Triangles, c.GetMeshArrays());
```


----



|void| **request_update**\ (\ ) `🔗`

Request an update of this primitive mesh based on its properties.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Mesh](class_mesh.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [CylinderMesh](class_cylindermesh.md) · [PlaneMesh](class_planemesh.md) · [RibbonTrailMesh](class_ribbontrailmesh.md) · [TextMesh](class_textmesh.md) · [TubeTrailMesh](class_tubetrailmesh.md) · [Material](class_material.md) · [bool](class_bool.md) · [AABB](class_aabb.md) · [float](class_float.md) · [Array](class_array.md) · [BaseMaterial3D](class_basematerial3d.md) · [ArrayMesh](class_arraymesh.md)
