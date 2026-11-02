---
title: "Godot 4.7 - VisualInstance3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_visualinstance3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_visualinstance3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_visualinstance3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# VisualInstance3D


**Inherits:** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [Decal](class_decal.md), [FogVolume](class_fogvolume.md), [GeometryInstance3D](class_geometryinstance3d.md), [GPUParticlesAttractor3D](class_gpuparticlesattractor3d.md), [GPUParticlesCollision3D](class_gpuparticlescollision3d.md), [Light3D](class_light3d.md), [LightmapGI](class_lightmapgi.md), [OccluderInstance3D](class_occluderinstance3d.md), [OpenXRVisibilityMask](https://docs.godotengine.org/en/4.7/classes/class_openxrvisibilitymask.html), [ReflectionProbe](class_reflectionprobe.md), [RootMotionView](class_rootmotionview.md), [VisibleOnScreenNotifier3D](class_visibleonscreennotifier3d.md), [VoxelGI](class_voxelgi.md)

Parent of all visual 3D nodes.



## Description


The **VisualInstance3D** is used to connect a resource to a visual representation. All visual 3D nodes inherit from the **VisualInstance3D**. In general, you should not access the **VisualInstance3D** properties directly as they are accessed and managed by the nodes that inherit from **VisualInstance3D**. **VisualInstance3D** is the node representation of the [RenderingServer](class_renderingserver.md) instance.



## Properties




```text
+---------------------------+-----------------------------------------------------------------------------------------+---------+
| :ref:`int<class_int>`     | :ref:`layers<class_VisualInstance3D_property_layers>`                                   | ``1``   |
+---------------------------+-----------------------------------------------------------------------------------------+---------+
| :ref:`float<class_float>` | :ref:`sorting_offset<class_VisualInstance3D_property_sorting_offset>`                   | ``0.0`` |
+---------------------------+-----------------------------------------------------------------------------------------+---------+
| :ref:`bool<class_bool>`   | :ref:`sorting_use_aabb_center<class_VisualInstance3D_property_sorting_use_aabb_center>` |         |
+---------------------------+-----------------------------------------------------------------------------------------+---------+
```




## Methods




```text
+-------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`AABB<class_AABB>` | :ref:`_get_aabb<class_VisualInstance3D_private_method__get_aabb>`\ (\ ) |virtual| |const|                                                                    |
+-------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`AABB<class_AABB>` | :ref:`get_aabb<class_VisualInstance3D_method_get_aabb>`\ (\ ) |const|                                                                                        |
+-------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`RID<class_RID>`   | :ref:`get_base<class_VisualInstance3D_method_get_base>`\ (\ ) |const|                                                                                        |
+-------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`RID<class_RID>`   | :ref:`get_instance<class_VisualInstance3D_method_get_instance>`\ (\ ) |const|                                                                                |
+-------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`get_layer_mask_value<class_VisualInstance3D_method_get_layer_mask_value>`\ (\ layer_number\: :ref:`int<class_int>`\ ) |const|                          |
+-------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`set_base<class_VisualInstance3D_method_set_base>`\ (\ base\: :ref:`RID<class_RID>`\ )                                                                  |
+-------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`set_layer_mask_value<class_VisualInstance3D_method_set_layer_mask_value>`\ (\ layer_number\: :ref:`int<class_int>`, value\: :ref:`bool<class_bool>`\ ) |
+-------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_layer_mask**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_layer_mask**\ (\ )

The render layer(s) this **VisualInstance3D** is drawn on.

This object will only be visible for [Camera3D](class_camera3d.md)\ s whose cull mask includes any of the render layers this **VisualInstance3D** is set to.

For [Light3D](class_light3d.md)\ s, this can be used to control which **VisualInstance3D**\ s are affected by a specific light. For [GPUParticles3D](class_gpuparticles3d.md), this can be used to control which particles are effected by a specific attractor. For [Decal](class_decal.md)\ s, this can be used to control which **VisualInstance3D**\ s are affected by a specific decal.

To adjust `layers` more easily using a script, use `get_layer_mask_value()` and `set_layer_mask_value()`.

**Note:** [VoxelGI](class_voxelgi.md), SDFGI and [LightmapGI](class_lightmapgi.md) will always take all layers into account to determine what contributes to global illumination. If this is an issue, set [GeometryInstance3D.gi_mode](class_geometryinstance3d.md) to [GeometryInstance3D.GI_MODE_DISABLED](class_geometryinstance3d.md) for meshes and [Light3D.light_bake_mode](class_light3d.md) to [Light3D.BAKE_DISABLED](class_light3d.md) for lights to exclude them from global illumination.


----





- |void| **set_sorting_offset**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_sorting_offset**\ (\ )

The amount by which the depth of this **VisualInstance3D** will be adjusted when sorting by depth. Uses the same units as the engine (which are typically meters). Adjusting it to a higher value will make the **VisualInstance3D** reliably draw on top of other **VisualInstance3D**\ s that are otherwise positioned at the same spot. To ensure it always draws on top of other objects around it (not positioned at the same spot), set the value to be greater than the distance between this **VisualInstance3D** and the other nearby **VisualInstance3D**\ s.


----





- |void| **set_sorting_use_aabb_center**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_sorting_use_aabb_center**\ (\ )

If `true`, the object is sorted based on the [AABB](class_aabb.md) center. The object will be sorted based on the global position otherwise.

The [AABB](class_aabb.md) center based sorting is generally more accurate for 3D models. The position based sorting instead allows to better control the drawing order when working with [GPUParticles3D](class_gpuparticles3d.md) and [CPUParticles3D](class_cpuparticles3d.md).


----



## Method Descriptions






	There is currently no description for this method. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----




Returns the [AABB](class_aabb.md) (also known as the bounding box) for this **VisualInstance3D**.


----




Returns the RID of the resource associated with this **VisualInstance3D**. For example, if the Node is a [MeshInstance3D](class_meshinstance3d.md), this will return the RID of the associated [Mesh](class_mesh.md).


----




Returns the RID of this instance. This RID is the same as the RID returned by [RenderingServer.instance_create()](class_renderingserver.md). This RID is needed if you want to call [RenderingServer](class_renderingserver.md) functions directly on this **VisualInstance3D**.


----




Returns whether or not the specified layer of the `layers` is enabled, given a `layer_number` between 1 and 20.


----



|void| **set_base**\ (\ base\: [RID](class_rid.md)\ ) `🔗`

Sets the resource that is instantiated by this **VisualInstance3D**, which changes how the engine handles the **VisualInstance3D** under the hood. Equivalent to [RenderingServer.instance_set_base()](class_renderingserver.md).


----



|void| **set_layer_mask_value**\ (\ layer_number\: [int](class_int.md), value\: [bool](class_bool.md)\ ) `🔗`

Based on `value`, enables or disables the specified layer in the `layers`, given a `layer_number` between 1 and 20.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [Decal](class_decal.md) · [FogVolume](class_fogvolume.md) · [GeometryInstance3D](class_geometryinstance3d.md) · [GPUParticlesAttractor3D](class_gpuparticlesattractor3d.md) · [GPUParticlesCollision3D](class_gpuparticlescollision3d.md) · [Light3D](class_light3d.md) · [LightmapGI](class_lightmapgi.md) · [OccluderInstance3D](class_occluderinstance3d.md) · [ReflectionProbe](class_reflectionprobe.md) · [RootMotionView](class_rootmotionview.md) · [VisibleOnScreenNotifier3D](class_visibleonscreennotifier3d.md) · [VoxelGI](class_voxelgi.md) · [RenderingServer](class_renderingserver.md) · [int](class_int.md) · [float](class_float.md) · [bool](class_bool.md) · [AABB](class_aabb.md) · [RID](class_rid.md) · [Camera3D](class_camera3d.md) · [GPUParticles3D](class_gpuparticles3d.md) · [CPUParticles3D](class_cpuparticles3d.md)
