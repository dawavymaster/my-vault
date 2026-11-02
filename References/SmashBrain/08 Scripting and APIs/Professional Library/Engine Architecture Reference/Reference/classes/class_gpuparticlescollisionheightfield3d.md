---
title: "Godot 4.7 - GPUParticlesCollisionHeightField3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_gpuparticlescollisionheightfield3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_gpuparticlescollisionheightfield3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_gpuparticlescollisionheightfield3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# GPUParticlesCollisionHeightField3D


**Inherits:** [GPUParticlesCollision3D](class_gpuparticlescollision3d.md) **<** [VisualInstance3D](class_visualinstance3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A real-time heightmap-shaped 3D particle collision shape affecting [GPUParticles3D](class_gpuparticles3d.md) nodes.



## Description


A real-time heightmap-shaped 3D particle collision shape affecting [GPUParticles3D](class_gpuparticles3d.md) nodes.

Heightmap shapes allow for efficiently representing collisions for convex and concave objects with a single "floor" (such as terrain). This is less flexible than [GPUParticlesCollisionSDF3D](class_gpuparticlescollisionsdf3d.md), but it doesn't require a baking step.

**GPUParticlesCollisionHeightField3D** can also be regenerated in real-time when it is moved, when the camera moves, or even continuously. This makes **GPUParticlesCollisionHeightField3D** a good choice for weather effects such as rain and snow and games with highly dynamic geometry. However, this class is limited since heightmaps cannot represent overhangs (e.g. indoors or caves).

**Note:** [ParticleProcessMaterial.collision_mode](class_particleprocessmaterial.md) must be `true` on the [GPUParticles3D](class_gpuparticles3d.md)'s process material for collision to work.

**Note:** Particle collision only affects [GPUParticles3D](class_gpuparticles3d.md), not [CPUParticles3D](class_cpuparticles3d.md).



## Properties




```text
+-----------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`bool<class_bool>`                                               | :ref:`follow_camera_enabled<class_GPUParticlesCollisionHeightField3D_property_follow_camera_enabled>` | ``false``            |
+-----------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`int<class_int>`                                                 | :ref:`heightfield_mask<class_GPUParticlesCollisionHeightField3D_property_heightfield_mask>`           | ``1048575``          |
+-----------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`Resolution<enum_GPUParticlesCollisionHeightField3D_Resolution>` | :ref:`resolution<class_GPUParticlesCollisionHeightField3D_property_resolution>`                       | ``2``                |
+-----------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`Vector3<class_Vector3>`                                         | :ref:`size<class_GPUParticlesCollisionHeightField3D_property_size>`                                   | ``Vector3(2, 2, 2)`` |
+-----------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+----------------------+
| :ref:`UpdateMode<enum_GPUParticlesCollisionHeightField3D_UpdateMode>` | :ref:`update_mode<class_GPUParticlesCollisionHeightField3D_property_update_mode>`                     | ``0``                |
+-----------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+----------------------+
```




## Methods




```text
+-------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`get_heightfield_mask_value<class_GPUParticlesCollisionHeightField3D_method_get_heightfield_mask_value>`\ (\ layer_number\: :ref:`int<class_int>`\ ) |const|                          |
+-------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`set_heightfield_mask_value<class_GPUParticlesCollisionHeightField3D_method_set_heightfield_mask_value>`\ (\ layer_number\: :ref:`int<class_int>`, value\: :ref:`bool<class_bool>`\ ) |
+-------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **Resolution**: `🔗`




Generate a 256×256 heightmap. Intended for small-scale scenes, or larger scenes with no distant particles.




Generate a 512×512 heightmap. Intended for medium-scale scenes, or larger scenes with no distant particles.




Generate a 1024×1024 heightmap. Intended for large scenes with distant particles.




Generate a 2048×2048 heightmap. Intended for very large scenes with distant particles.




Generate a 4096×4096 heightmap. Intended for huge scenes with distant particles.




Generate a 8192×8192 heightmap. Intended for gigantic scenes with distant particles.




Represents the size of the `Resolution` enum.


----



enum **UpdateMode**: `🔗`




Only update the heightmap when the **GPUParticlesCollisionHeightField3D** node is moved, or when the camera moves if `follow_camera_enabled` is `true`. An update can be forced by slightly moving the **GPUParticlesCollisionHeightField3D** in any direction, or by calling [RenderingServer.particles_collision_height_field_update()](class_renderingserver.md).




Update the heightmap every frame. This has a significant performance cost. This update should only be used when geometry that particles can collide with changes significantly during gameplay.


----



## Property Descriptions






- |void| **set_follow_camera_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_follow_camera_enabled**\ (\ )

If `true`, the **GPUParticlesCollisionHeightField3D** will follow the current camera in global space. The **GPUParticlesCollisionHeightField3D** does not need to be a child of the [Camera3D](class_camera3d.md) node for this to work.

Following the camera has a performance cost, as it will force the heightmap to update whenever the camera moves. Consider lowering `resolution` to improve performance if `follow_camera_enabled` is `true`.


----





- |void| **set_heightfield_mask**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_heightfield_mask**\ (\ )

The visual layers to account for when updating the heightmap. Only [MeshInstance3D](class_meshinstance3d.md)\ s whose [VisualInstance3D.layers](class_visualinstance3d.md) match with this `heightfield_mask` will be included in the heightmap collision update. By default, all 20 user-visible layers are taken into account for updating the heightmap collision.

**Note:** Since the `heightfield_mask` allows for 32 layers to be stored in total, there are an additional 12 layers that are only used internally by the engine and aren't exposed in the editor. Setting `heightfield_mask` using a script allows you to toggle those reserved layers, which can be useful for editor plugins.

To adjust `heightfield_mask` more easily using a script, use `get_heightfield_mask_value()` and `set_heightfield_mask_value()`.


----





- |void| **set_resolution**\ (\ value\: `Resolution`\ )
- `Resolution` **get_resolution**\ (\ )

Higher resolutions can represent small details more accurately in large scenes, at the cost of lower performance. If `update_mode` is `UPDATE_MODE_ALWAYS`, consider using the lowest resolution possible.


----





- |void| **set_size**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_size**\ (\ )

The collision heightmap's size in 3D units. To improve heightmap quality, `size` should be set as small as possible while covering the parts of the scene you need.


----





- |void| **set_update_mode**\ (\ value\: `UpdateMode`\ )
- `UpdateMode` **get_update_mode**\ (\ )

The update policy to use for the generated heightmap.


----



## Method Descriptions





Returns `true` if the specified layer of the `heightfield_mask` is enabled, given a `layer_number` between `1` and `20`, inclusive.


----



|void| **set_heightfield_mask_value**\ (\ layer_number\: [int](class_int.md), value\: [bool](class_bool.md)\ ) `🔗`

Based on `value`, enables or disables the specified layer in the `heightfield_mask`, given a `layer_number` between `1` and `20`, inclusive.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [GPUParticlesCollision3D](class_gpuparticlescollision3d.md) · [VisualInstance3D](class_visualinstance3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [GPUParticles3D](class_gpuparticles3d.md) · [GPUParticlesCollisionSDF3D](class_gpuparticlescollisionsdf3d.md) · [ParticleProcessMaterial](class_particleprocessmaterial.md) · [CPUParticles3D](class_cpuparticles3d.md) · [bool](class_bool.md) · [int](class_int.md) · [Vector3](class_vector3.md) · [RenderingServer](class_renderingserver.md) · [Camera3D](class_camera3d.md) · [MeshInstance3D](class_meshinstance3d.md)
