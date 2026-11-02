---
title: "Godot 4.7 - ResourceImporterOBJ"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "data-and-assets"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_resourceimporterobj.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_resourceimporterobj.rst) · [Unmodified local source](../../Source%20Files/classes/class_resourceimporterobj.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ResourceImporterOBJ


**Inherits:** [ResourceImporter](class_resourceimporter.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Imports an OBJ 3D model as an independent [Mesh](class_mesh.md) or scene.



## Description


Unlike [ResourceImporterScene](class_resourceimporterscene.md), **ResourceImporterOBJ** will import a single [Mesh](class_mesh.md) resource by default instead of importing a [PackedScene](class_packedscene.md). This makes it easier to use the [Mesh](class_mesh.md) resource in nodes that expect direct [Mesh](class_mesh.md) resources, such as [GridMap](class_gridmap.md), [GPUParticles3D](class_gpuparticles3d.md) or [CPUParticles3D](class_cpuparticles3d.md). Note that it is still possible to save mesh resources from 3D scenes using the **Advanced Import Settings** dialog, regardless of the source format.

See also [ResourceImporterScene](class_resourceimporterscene.md), which is used for more advanced 3D formats such as glTF.



## Tutorials


- [Importing 3D scenes](https://docs.godotengine.org/en/4.7/tutorials/assets_pipeline/importing_3d_scenes/index.html)



## Properties




```text
+-------------------------------+--------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`bool<class_bool>`       | :ref:`force_disable_mesh_compression<class_ResourceImporterOBJ_property_force_disable_mesh_compression>`     | ``false``            |
+-------------------------------+--------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`bool<class_bool>`       | :ref:`generate_lightmap_uv2<class_ResourceImporterOBJ_property_generate_lightmap_uv2>`                       | ``false``            |
+-------------------------------+--------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`     | :ref:`generate_lightmap_uv2_texel_size<class_ResourceImporterOBJ_property_generate_lightmap_uv2_texel_size>` | ``0.2``              |
+-------------------------------+--------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`bool<class_bool>`       | :ref:`generate_lods<class_ResourceImporterOBJ_property_generate_lods>`                                       | ``true``             |
+-------------------------------+--------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`bool<class_bool>`       | :ref:`generate_shadow_mesh<class_ResourceImporterOBJ_property_generate_shadow_mesh>`                         | ``true``             |
+-------------------------------+--------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`bool<class_bool>`       | :ref:`generate_tangents<class_ResourceImporterOBJ_property_generate_tangents>`                               | ``true``             |
+-------------------------------+--------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`Vector3<class_Vector3>` | :ref:`offset_mesh<class_ResourceImporterOBJ_property_offset_mesh>`                                           | ``Vector3(0, 0, 0)`` |
+-------------------------------+--------------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`Vector3<class_Vector3>` | :ref:`scale_mesh<class_ResourceImporterOBJ_property_scale_mesh>`                                             | ``Vector3(1, 1, 1)`` |
+-------------------------------+--------------------------------------------------------------------------------------------------------------+----------------------+
```



----



## Property Descriptions





If `true`, mesh compression will not be used. Consider enabling if you notice blocky artifacts in your mesh normals or UVs, or if you have meshes that are larger than a few thousand meters in each direction.


----




If `true`, generates UV2 on import for [LightmapGI](class_lightmapgi.md) baking.


----




Controls the size of each texel on the baked lightmap. A smaller value results in more precise lightmaps, at the cost of larger lightmap sizes and longer bake times.

**Note:** Only effective if `generate_lightmap_uv2` is `true`.


----




If `true`, generates lower detail variants of the mesh which will be displayed in the distance to improve rendering performance. Not all meshes benefit from LOD, especially if they are never rendered from far away. Disabling this can reduce output file size and speed up importing. See `Mesh level of detail (LOD) <../tutorials/3d/mesh_lod.html#doc-mesh-lod>`__ for more information.


----




If `true`, enables the generation of shadow meshes on import. This optimizes shadow rendering without reducing quality by welding vertices together when possible. This in turn reduces the memory bandwidth required to render shadows. Shadow mesh generation currently doesn't support using a lower detail level than the source mesh (but shadow rendering will make use of LODs when relevant).


----




If `true`, generate vertex tangents using [Mikktspace](http://www.mikktspace.com/) if the source mesh doesn't have tangent data. When possible, it's recommended to let the 3D modeling software generate tangents on export instead of relying on this option. Tangents are required for correct display of normal and height maps, along with any material/shader features that require tangents.

If you don't need material features that require tangents, disabling this can reduce output file size and speed up importing if the source 3D file doesn't contain tangents.


----




Offsets the mesh's data by the specified value. This can be used to work around misaligned meshes without having to modify the source file.


----




Scales the mesh's data by the specified value. This can be used to work around misscaled meshes without having to modify the source file.

Related: [Data and Assets hub](../../Topic%20Hubs/Data%20and%20Assets.md) · [Library index](../../INDEX.md) · [ResourceImporter](class_resourceimporter.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Mesh](class_mesh.md) · [ResourceImporterScene](class_resourceimporterscene.md) · [PackedScene](class_packedscene.md) · [GridMap](class_gridmap.md) · [GPUParticles3D](class_gpuparticles3d.md) · [CPUParticles3D](class_cpuparticles3d.md) · [bool](class_bool.md) · [float](class_float.md) · [Vector3](class_vector3.md) · [LightmapGI](class_lightmapgi.md)
