---
title: "Godot 4.7 - GLTFMesh"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_gltfmesh.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_gltfmesh.rst) · [Unmodified local source](../../Source%20Files/classes/class_gltfmesh.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# GLTFMesh


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

GLTFMesh represents a glTF mesh.



## Description


GLTFMesh handles 3D mesh data imported from glTF files. It includes properties for blend channels, blend weights, instance materials, and the mesh itself.



## Tutorials


- [Runtime file loading and saving](../tutorials/io/runtime_file_loading_and_saving.md)



## Properties




```text
+--------------------------------------------------------------+-----------------------------------------------------------------------+--------------------------+
| :ref:`PackedFloat32Array<class_PackedFloat32Array>`          | :ref:`blend_weights<class_GLTFMesh_property_blend_weights>`           | ``PackedFloat32Array()`` |
+--------------------------------------------------------------+-----------------------------------------------------------------------+--------------------------+
| :ref:`Array<class_Array>`\[:ref:`Material<class_Material>`\] | :ref:`instance_materials<class_GLTFMesh_property_instance_materials>` | ``[]``                   |
+--------------------------------------------------------------+-----------------------------------------------------------------------+--------------------------+
| :ref:`ImporterMesh<class_ImporterMesh>`                      | :ref:`mesh<class_GLTFMesh_property_mesh>`                             |                          |
+--------------------------------------------------------------+-----------------------------------------------------------------------+--------------------------+
| :ref:`String<class_String>`                                  | :ref:`original_name<class_GLTFMesh_property_original_name>`           | ``""``                   |
+--------------------------------------------------------------+-----------------------------------------------------------------------+--------------------------+
```




## Methods




```text
+-------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>` | :ref:`get_additional_data<class_GLTFMesh_method_get_additional_data>`\ (\ extension_name\: :ref:`StringName<class_StringName>`\ )                                                  |
+-------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`set_additional_data<class_GLTFMesh_method_set_additional_data>`\ (\ extension_name\: :ref:`StringName<class_StringName>`, additional_data\: :ref:`Variant<class_Variant>`\ ) |
+-------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_blend_weights**\ (\ value\: [PackedFloat32Array](class_packedfloat32array.md)\ )
- [PackedFloat32Array](class_packedfloat32array.md) **get_blend_weights**\ (\ )

An array of floats representing the blend weights of the mesh.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedFloat32Array](class_packedfloat32array.md) for more details.


----





- |void| **set_instance_materials**\ (\ value\: [Array](class_array.md)\[[Material](class_material.md)\]\ )
- [Array](class_array.md)\[[Material](class_material.md)\] **get_instance_materials**\ (\ )

An array of Material objects representing the materials used in the mesh.


----





- |void| **set_mesh**\ (\ value\: [ImporterMesh](class_importermesh.md)\ )
- [ImporterMesh](class_importermesh.md) **get_mesh**\ (\ )

The [ImporterMesh](class_importermesh.md) object representing the mesh itself.


----





- |void| **set_original_name**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_original_name**\ (\ )

The original name of the mesh.


----



## Method Descriptions





Gets additional arbitrary data in this **GLTFMesh** instance. This can be used to keep per-node state data in [GLTFDocumentExtension](class_gltfdocumentextension.md) classes, which is important because they are stateless.

The argument should be the [GLTFDocumentExtension](class_gltfdocumentextension.md) name (does not have to match the extension name in the glTF file), and the return value can be anything you set. If nothing was set, the return value is `null`.


----



|void| **set_additional_data**\ (\ extension_name\: [StringName](class_stringname.md), additional_data\: [Variant](class_variant.md)\ ) `🔗`

Sets additional arbitrary data in this **GLTFMesh** instance. This can be used to keep per-node state data in [GLTFDocumentExtension](class_gltfdocumentextension.md) classes, which is important because they are stateless.

The first argument should be the [GLTFDocumentExtension](class_gltfdocumentextension.md) name (does not have to match the extension name in the glTF file), and the second argument can be anything you want.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [PackedFloat32Array](class_packedfloat32array.md) · [Array](class_array.md) · [Material](class_material.md) · [ImporterMesh](class_importermesh.md) · [String](class_string.md) · [Variant](class_variant.md) · [StringName](class_stringname.md) · [GLTFDocumentExtension](class_gltfdocumentextension.md) · [Runtime file loading and saving](../tutorials/io/runtime_file_loading_and_saving.md)
