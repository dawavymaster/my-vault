---
title: "Godot 4.7 - GPUParticlesCollisionSDF3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_gpuparticlescollisionsdf3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_gpuparticlescollisionsdf3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_gpuparticlescollisionsdf3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# GPUParticlesCollisionSDF3D


**Inherits:** [GPUParticlesCollision3D](class_gpuparticlescollision3d.md) **<** [VisualInstance3D](class_visualinstance3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A baked signed distance field 3D particle collision shape affecting [GPUParticles3D](class_gpuparticles3d.md) nodes.



## Description


A baked signed distance field 3D particle collision shape affecting [GPUParticles3D](class_gpuparticles3d.md) nodes.

Signed distance fields (SDF) allow for efficiently representing approximate collision shapes for convex and concave objects of any shape. This is more flexible than [GPUParticlesCollisionHeightField3D](class_gpuparticlescollisionheightfield3d.md), but it requires a baking step.

**Baking:** The signed distance field texture can be baked by selecting the **GPUParticlesCollisionSDF3D** node in the editor, then clicking **Bake SDF** at the top of the 3D viewport. Any *visible* [MeshInstance3D](class_meshinstance3d.md)\ s within the `size` will be taken into account for baking, regardless of their [GeometryInstance3D.gi_mode](class_geometryinstance3d.md).

**Note:** Baking a **GPUParticlesCollisionSDF3D**'s `texture` is only possible within the editor, as there is no bake method exposed for use in exported projects. However, it's still possible to load pre-baked [Texture3D](class_texture3d.md)\ s into its `texture` property in an exported project.

**Note:** [ParticleProcessMaterial.collision_mode](class_particleprocessmaterial.md) must be [ParticleProcessMaterial.COLLISION_RIGID](class_particleprocessmaterial.md) or [ParticleProcessMaterial.COLLISION_HIDE_ON_CONTACT](class_particleprocessmaterial.md) on the [GPUParticles3D](class_gpuparticles3d.md)'s process material for collision to work.

**Note:** Particle collision only affects [GPUParticles3D](class_gpuparticles3d.md), not [CPUParticles3D](class_cpuparticles3d.md).



## Properties




```text
+---------------------------------------------------------------+-------------------------------------------------------------------------+----------------------+
| :ref:`int<class_int>`                                         | :ref:`bake_mask<class_GPUParticlesCollisionSDF3D_property_bake_mask>`   | ``4294967295``       |
+---------------------------------------------------------------+-------------------------------------------------------------------------+----------------------+
| :ref:`Resolution<enum_GPUParticlesCollisionSDF3D_Resolution>` | :ref:`resolution<class_GPUParticlesCollisionSDF3D_property_resolution>` | ``2``                |
+---------------------------------------------------------------+-------------------------------------------------------------------------+----------------------+
| :ref:`Vector3<class_Vector3>`                                 | :ref:`size<class_GPUParticlesCollisionSDF3D_property_size>`             | ``Vector3(2, 2, 2)`` |
+---------------------------------------------------------------+-------------------------------------------------------------------------+----------------------+
| :ref:`Texture3D<class_Texture3D>`                             | :ref:`texture<class_GPUParticlesCollisionSDF3D_property_texture>`       |                      |
+---------------------------------------------------------------+-------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                                     | :ref:`thickness<class_GPUParticlesCollisionSDF3D_property_thickness>`   | ``1.0``              |
+---------------------------------------------------------------+-------------------------------------------------------------------------+----------------------+
```




## Methods




```text
+-------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`get_bake_mask_value<class_GPUParticlesCollisionSDF3D_method_get_bake_mask_value>`\ (\ layer_number\: :ref:`int<class_int>`\ ) |const|                          |
+-------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`set_bake_mask_value<class_GPUParticlesCollisionSDF3D_method_set_bake_mask_value>`\ (\ layer_number\: :ref:`int<class_int>`, value\: :ref:`bool<class_bool>`\ ) |
+-------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **Resolution**: `🔗`




Bake a 16×16×16 signed distance field. This is the fastest option, but also the least precise.




Bake a 32×32×32 signed distance field.




Bake a 64×64×64 signed distance field.




Bake a 128×128×128 signed distance field.




Bake a 256×256×256 signed distance field.




Bake a 512×512×512 signed distance field. This is the slowest option, but also the most precise.




Represents the size of the `Resolution` enum.


----



## Property Descriptions






- |void| **set_bake_mask**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_bake_mask**\ (\ )

The visual layers to account for when baking the particle collision SDF. Only [MeshInstance3D](class_meshinstance3d.md)\ s whose [VisualInstance3D.layers](class_visualinstance3d.md) match with this `bake_mask` will be included in the generated particle collision SDF. By default, all objects are taken into account for the particle collision SDF baking.


----





- |void| **set_resolution**\ (\ value\: `Resolution`\ )
- `Resolution` **get_resolution**\ (\ )

The bake resolution to use for the signed distance field `texture`. The texture must be baked again for changes to the `resolution` property to be effective. Higher resolutions have a greater performance cost and take more time to bake. Higher resolutions also result in larger baked textures, leading to increased VRAM and storage space requirements. To improve performance and reduce bake times, use the lowest resolution possible for the object you're representing the collision of.


----





- |void| **set_size**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_size**\ (\ )

The collision SDF's size in 3D units. To improve SDF quality, the `size` should be set as small as possible while covering the parts of the scene you need.


----





- |void| **set_texture**\ (\ value\: [Texture3D](class_texture3d.md)\ )
- [Texture3D](class_texture3d.md) **get_texture**\ (\ )

The 3D texture representing the signed distance field.


----





- |void| **set_thickness**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_thickness**\ (\ )

The collision shape's thickness. Unlike other particle colliders, **GPUParticlesCollisionSDF3D** is actually hollow on the inside. `thickness` can be increased to prevent particles from tunneling through the collision shape at high speeds, or when the **GPUParticlesCollisionSDF3D** is moved.


----



## Method Descriptions





Returns whether or not the specified layer of the `bake_mask` is enabled, given a `layer_number` between 1 and 32.


----



|void| **set_bake_mask_value**\ (\ layer_number\: [int](class_int.md), value\: [bool](class_bool.md)\ ) `🔗`

Based on `value`, enables or disables the specified layer in the `bake_mask`, given a `layer_number` between 1 and 32.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [GPUParticlesCollision3D](class_gpuparticlescollision3d.md) · [VisualInstance3D](class_visualinstance3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [GPUParticles3D](class_gpuparticles3d.md) · [GPUParticlesCollisionHeightField3D](class_gpuparticlescollisionheightfield3d.md) · [MeshInstance3D](class_meshinstance3d.md) · [GeometryInstance3D](class_geometryinstance3d.md) · [Texture3D](class_texture3d.md) · [ParticleProcessMaterial](class_particleprocessmaterial.md) · [CPUParticles3D](class_cpuparticles3d.md) · [int](class_int.md) · [Vector3](class_vector3.md) · [float](class_float.md) · [bool](class_bool.md)
