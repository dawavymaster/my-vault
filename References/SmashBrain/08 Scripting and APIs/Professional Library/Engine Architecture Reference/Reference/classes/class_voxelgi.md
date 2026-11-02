---
title: "Godot 4.7 - VoxelGI"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_voxelgi.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_voxelgi.rst) · [Unmodified local source](../../Source%20Files/classes/class_voxelgi.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# VoxelGI


**Inherits:** [VisualInstance3D](class_visualinstance3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

Real-time global illumination (GI) probe.



## Description


**VoxelGI**\ s are used to provide high-quality real-time indirect light and reflections to scenes. They precompute the effect of objects that emit light and the effect of static geometry to simulate the behavior of complex light in real-time. **VoxelGI**\ s need to be baked before having a visible effect. However, once baked, dynamic objects will receive light from them. Furthermore, lights can be fully dynamic or baked.

**Note:** **VoxelGI** is only supported in the Forward+ rendering method, not Mobile or Compatibility.

**Procedural generation:** **VoxelGI** can be baked in an exported project, which makes it suitable for procedurally generated or user-built levels as long as all the geometry is generated in advance. For games where geometry is generated at any time during gameplay, SDFGI is more suitable (see [Environment.sdfgi_enabled](class_environment.md)).

**Performance:** **VoxelGI** is relatively demanding on the GPU and is not suited to low-end hardware such as integrated graphics (consider [LightmapGI](class_lightmapgi.md) instead). To improve performance, adjust [ProjectSettings.rendering/global_illumination/voxel_gi/quality](class_projectsettings.md) and enable [ProjectSettings.rendering/global_illumination/gi/use_half_resolution](class_projectsettings.md) in the Project Settings. To provide a fallback for low-end hardware, consider adding an option to disable **VoxelGI** in your project's options menus. A **VoxelGI** node can be disabled by hiding it.

**Note:** Meshes should have sufficiently thick walls to avoid light leaks (avoid one-sided walls). For interior levels, enclose your level geometry in a sufficiently large box and bridge the loops to close the mesh. To further prevent light leaks, you can also strategically place temporary [MeshInstance3D](class_meshinstance3d.md) nodes with their [GeometryInstance3D.gi_mode](class_geometryinstance3d.md) set to [GeometryInstance3D.GI_MODE_STATIC](class_geometryinstance3d.md). These temporary nodes can then be hidden after baking the **VoxelGI** node.



## Tutorials


- [Using Voxel global illumination](../tutorials/3d/global_illumination/using_voxel_gi.md)

- [Third Person Shooter (TPS) Demo](https://godotengine.org/asset-library/asset/2710)



## Properties




```text
+-------------------------------------------------+--------------------------------------------------------------------+-------------------------+
| :ref:`CameraAttributes<class_CameraAttributes>` | :ref:`camera_attributes<class_VoxelGI_property_camera_attributes>` |                         |
+-------------------------------------------------+--------------------------------------------------------------------+-------------------------+
| :ref:`VoxelGIData<class_VoxelGIData>`           | :ref:`data<class_VoxelGI_property_data>`                           |                         |
+-------------------------------------------------+--------------------------------------------------------------------+-------------------------+
| :ref:`Vector3<class_Vector3>`                   | :ref:`size<class_VoxelGI_property_size>`                           | ``Vector3(20, 20, 20)`` |
+-------------------------------------------------+--------------------------------------------------------------------+-------------------------+
| :ref:`Subdiv<enum_VoxelGI_Subdiv>`              | :ref:`subdiv<class_VoxelGI_property_subdiv>`                       | ``1``                   |
+-------------------------------------------------+--------------------------------------------------------------------+-------------------------+
```




## Methods




```text
+--------+-------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`bake<class_VoxelGI_method_bake>`\ (\ from_node\: :ref:`Node<class_Node>` = null, create_visual_debug\: :ref:`bool<class_bool>` = false\ ) |
+--------+-------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`debug_bake<class_VoxelGI_method_debug_bake>`\ (\ )                                                                                        |
+--------+-------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **Subdiv**: `🔗`




Use 64 subdivisions. This is the lowest quality setting, but the fastest. Use it if you can, but especially use it on lower-end hardware.




Use 128 subdivisions. This is the default quality setting.




Use 256 subdivisions.




Use 512 subdivisions. This is the highest quality setting, but the slowest. On lower-end hardware, this could cause the GPU to stall.




Represents the size of the `Subdiv` enum.


----



## Property Descriptions






- |void| **set_camera_attributes**\ (\ value\: [CameraAttributes](class_cameraattributes.md)\ )
- [CameraAttributes](class_cameraattributes.md) **get_camera_attributes**\ (\ )

The [CameraAttributes](class_cameraattributes.md) resource that specifies exposure levels to bake at. Auto-exposure and non exposure properties will be ignored. Exposure settings should be used to reduce the dynamic range present when baking. If exposure is too high, the **VoxelGI** will have banding artifacts or may have over-exposure artifacts.


----





- |void| **set_probe_data**\ (\ value\: [VoxelGIData](class_voxelgidata.md)\ )
- [VoxelGIData](class_voxelgidata.md) **get_probe_data**\ (\ )

The [VoxelGIData](class_voxelgidata.md) resource that holds the data for this **VoxelGI**.


----





- |void| **set_size**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_size**\ (\ )

The size of the area covered by the **VoxelGI**. This must be `1.0` or greater on each axis.

**Note:** If you make the size larger without increasing the number of subdivisions with `subdiv`, the size of each cell will increase and result in less detailed lighting.


----





- |void| **set_subdiv**\ (\ value\: `Subdiv`\ )
- `Subdiv` **get_subdiv**\ (\ )

Number of times to subdivide the grid that the **VoxelGI** operates on. A higher number results in finer detail and thus higher visual quality, while lower numbers result in better performance.


----



## Method Descriptions




|void| **bake**\ (\ from_node\: [Node](class_node.md) = null, create_visual_debug\: [bool](class_bool.md) = false\ ) `🔗`

Bakes the effect from all [GeometryInstance3D](class_geometryinstance3d.md)\ s marked with [GeometryInstance3D.GI_MODE_STATIC](class_geometryinstance3d.md) and [Light3D](class_light3d.md)\ s marked with either [Light3D.BAKE_STATIC](class_light3d.md) or [Light3D.BAKE_DYNAMIC](class_light3d.md). If `create_visual_debug` is `true`, after baking the light, this will generate a [MultiMesh](class_multimesh.md) that has a cube representing each solid cell with each cube colored to the cell's albedo color. This can be used to visualize the **VoxelGI**'s data and debug any issues that may be occurring.

**Note:** `bake()` works from the editor and in exported projects. This makes it suitable for procedurally generated or user-built levels. Baking a **VoxelGI** node generally takes from 5 to 20 seconds in most scenes. Reducing `subdiv` can speed up baking.

**Note:** [GeometryInstance3D](class_geometryinstance3d.md)\ s and [Light3D](class_light3d.md)\ s must be fully ready before `bake()` is called. If you are procedurally creating those and some meshes or lights are missing from your baked **VoxelGI**, use `call_deferred("bake")` instead of calling `bake()` directly.


----



|void| **debug_bake**\ (\ ) `🔗`

Calls `bake()` with `create_visual_debug` enabled.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [VisualInstance3D](class_visualinstance3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [Environment](class_environment.md) · [LightmapGI](class_lightmapgi.md) · [ProjectSettings](class_projectsettings.md) · [MeshInstance3D](class_meshinstance3d.md) · [GeometryInstance3D](class_geometryinstance3d.md) · [CameraAttributes](class_cameraattributes.md) · [VoxelGIData](class_voxelgidata.md) · [Vector3](class_vector3.md) · [bool](class_bool.md) · [Light3D](class_light3d.md) · [MultiMesh](class_multimesh.md) · [Using Voxel global illumination](../tutorials/3d/global_illumination/using_voxel_gi.md)
