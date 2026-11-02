---
title: "Godot 4.7 - GLTFPhysicsShape"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_gltfphysicsshape.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_gltfphysicsshape.rst) · [Unmodified local source](../../Source%20Files/classes/class_gltfphysicsshape.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# GLTFPhysicsShape


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Represents a glTF physics shape.



## Description


Represents a physics shape as defined by the `OMI_physics_shape` or `OMI_collider` glTF extensions. This class is an intermediary between the glTF data and Godot's nodes, and it's abstracted in a way that allows adding support for different glTF physics extensions in the future.



## Tutorials


- [Runtime file loading and saving](../tutorials/io/runtime_file_loading_and_saving.md)

- [OMI_physics_shape glTF extension](https://github.com/omigroup/gltf-extensions/tree/main/extensions/2.0/OMI_physics_shape)

- [OMI_collider glTF extension](https://github.com/omigroup/gltf-extensions/tree/main/extensions/2.0/Archived/OMI_collider)



## Properties




```text
+-----------------------------------------+---------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`               | :ref:`height<class_GLTFPhysicsShape_property_height>`               | ``2.0``              |
+-----------------------------------------+---------------------------------------------------------------------+----------------------+
| :ref:`ImporterMesh<class_ImporterMesh>` | :ref:`importer_mesh<class_GLTFPhysicsShape_property_importer_mesh>` |                      |
+-----------------------------------------+---------------------------------------------------------------------+----------------------+
| :ref:`bool<class_bool>`                 | :ref:`is_trigger<class_GLTFPhysicsShape_property_is_trigger>`       | ``false``            |
+-----------------------------------------+---------------------------------------------------------------------+----------------------+
| :ref:`int<class_int>`                   | :ref:`mesh_index<class_GLTFPhysicsShape_property_mesh_index>`       | ``-1``               |
+-----------------------------------------+---------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`               | :ref:`radius<class_GLTFPhysicsShape_property_radius>`               | ``0.5``              |
+-----------------------------------------+---------------------------------------------------------------------+----------------------+
| :ref:`String<class_String>`             | :ref:`shape_type<class_GLTFPhysicsShape_property_shape_type>`       | ``""``               |
+-----------------------------------------+---------------------------------------------------------------------+----------------------+
| :ref:`Vector3<class_Vector3>`           | :ref:`size<class_GLTFPhysicsShape_property_size>`                   | ``Vector3(1, 1, 1)`` |
+-----------------------------------------+---------------------------------------------------------------------+----------------------+
```




## Methods




```text
+-------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`GLTFPhysicsShape<class_GLTFPhysicsShape>` | :ref:`from_dictionary<class_GLTFPhysicsShape_method_from_dictionary>`\ (\ dictionary\: :ref:`Dictionary<class_Dictionary>`\ ) |static| |
+-------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`GLTFPhysicsShape<class_GLTFPhysicsShape>` | :ref:`from_node<class_GLTFPhysicsShape_method_from_node>`\ (\ shape_node\: :ref:`CollisionShape3D<class_CollisionShape3D>`\ ) |static| |
+-------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`GLTFPhysicsShape<class_GLTFPhysicsShape>` | :ref:`from_resource<class_GLTFPhysicsShape_method_from_resource>`\ (\ shape_resource\: :ref:`Shape3D<class_Shape3D>`\ ) |static|       |
+-------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Dictionary<class_Dictionary>`             | :ref:`to_dictionary<class_GLTFPhysicsShape_method_to_dictionary>`\ (\ ) |const|                                                        |
+-------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`CollisionShape3D<class_CollisionShape3D>` | :ref:`to_node<class_GLTFPhysicsShape_method_to_node>`\ (\ cache_shapes\: :ref:`bool<class_bool>` = false\ )                            |
+-------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Shape3D<class_Shape3D>`                   | :ref:`to_resource<class_GLTFPhysicsShape_method_to_resource>`\ (\ cache_shapes\: :ref:`bool<class_bool>` = false\ )                    |
+-------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_height**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_height**\ (\ )

The height of the shape, in meters. This is only used when the shape type is `"capsule"` or `"cylinder"`. This value should not be negative, and for `"capsule"` it should be at least twice the radius.


----





- |void| **set_importer_mesh**\ (\ value\: [ImporterMesh](class_importermesh.md)\ )
- [ImporterMesh](class_importermesh.md) **get_importer_mesh**\ (\ )

The [ImporterMesh](class_importermesh.md) resource of the shape. This is only used when the shape type is `"hull"` (convex hull) or `"trimesh"` (concave trimesh).


----





- |void| **set_is_trigger**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_is_trigger**\ (\ )

If `true`, indicates that this shape is a trigger. For Godot, this means that the shape should be a child of an [Area3D](class_area3d.md) node.

This is the only variable not used in the `to_node()` method, it's intended to be used alongside when deciding where to add the generated node as a child.


----





- |void| **set_mesh_index**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_mesh_index**\ (\ )

The index of the shape's mesh in the glTF file. This is only used when the shape type is `"hull"` (convex hull) or `"trimesh"` (concave trimesh).


----





- |void| **set_radius**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_radius**\ (\ )

The radius of the shape, in meters. This is only used when the shape type is `"capsule"`, `"cylinder"`, or `"sphere"`. This value should not be negative.


----





- |void| **set_shape_type**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_shape_type**\ (\ )

The type of shape this shape represents. Valid values are `"box"`, `"capsule"`, `"cylinder"`, `"sphere"`, `"hull"`, and `"trimesh"`.


----





- |void| **set_size**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_size**\ (\ )

The size of the shape, in meters. This is only used when the shape type is `"box"`, and it represents the `"diameter"` of the box. This value should not be negative.


----



## Method Descriptions





Creates a new GLTFPhysicsShape instance by parsing the given [Dictionary](class_dictionary.md).


----




Creates a new GLTFPhysicsShape instance from the given Godot [CollisionShape3D](class_collisionshape3d.md) node.


----




Creates a new GLTFPhysicsShape instance from the given Godot [Shape3D](class_shape3d.md) resource.


----




Serializes this GLTFPhysicsShape instance into a [Dictionary](class_dictionary.md) in the format defined by `OMI_physics_shape`.


----




Converts this GLTFPhysicsShape instance into a Godot [CollisionShape3D](class_collisionshape3d.md) node.


----




Converts this GLTFPhysicsShape instance into a Godot [Shape3D](class_shape3d.md) resource.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [float](class_float.md) · [ImporterMesh](class_importermesh.md) · [bool](class_bool.md) · [int](class_int.md) · [String](class_string.md) · [Vector3](class_vector3.md) · [Dictionary](class_dictionary.md) · [CollisionShape3D](class_collisionshape3d.md) · [Shape3D](class_shape3d.md) · [Area3D](class_area3d.md) · [Runtime file loading and saving](../tutorials/io/runtime_file_loading_and_saving.md)
