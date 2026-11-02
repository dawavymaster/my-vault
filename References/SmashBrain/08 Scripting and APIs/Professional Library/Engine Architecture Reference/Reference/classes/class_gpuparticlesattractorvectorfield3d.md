---
title: "Godot 4.7 - GPUParticlesAttractorVectorField3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_gpuparticlesattractorvectorfield3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_gpuparticlesattractorvectorfield3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_gpuparticlesattractorvectorfield3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# GPUParticlesAttractorVectorField3D


**Inherits:** [GPUParticlesAttractor3D](class_gpuparticlesattractor3d.md) **<** [VisualInstance3D](class_visualinstance3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A box-shaped attractor with varying directions and strengths defined in it that influences particles from [GPUParticles3D](class_gpuparticles3d.md) nodes.



## Description


A box-shaped attractor with varying directions and strengths defined in it that influences particles from [GPUParticles3D](class_gpuparticles3d.md) nodes.

Unlike [GPUParticlesAttractorBox3D](https://docs.godotengine.org/en/4.7/classes/class_gpuparticlesattractorbox3d.html), **GPUParticlesAttractorVectorField3D** uses a `texture` to affect attraction strength within the box. This can be used to create complex attraction scenarios where particles travel in different directions depending on their location. This can be useful for weather effects such as sandstorms.

Particle attractors work in real-time and can be moved, rotated and scaled during gameplay. Unlike collision shapes, non-uniform scaling of attractors is also supported.

**Note:** Particle attractors only affect [GPUParticles3D](class_gpuparticles3d.md), not [CPUParticles3D](class_cpuparticles3d.md).



## Properties




```text
+-----------------------------------+---------------------------------------------------------------------------+----------------------+
| :ref:`Vector3<class_Vector3>`     | :ref:`size<class_GPUParticlesAttractorVectorField3D_property_size>`       | ``Vector3(2, 2, 2)`` |
+-----------------------------------+---------------------------------------------------------------------------+----------------------+
| :ref:`Texture3D<class_Texture3D>` | :ref:`texture<class_GPUParticlesAttractorVectorField3D_property_texture>` |                      |
+-----------------------------------+---------------------------------------------------------------------------+----------------------+
```



----



## Property Descriptions






- |void| **set_size**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_size**\ (\ )

The size of the vector field box in 3D units.


----





- |void| **set_texture**\ (\ value\: [Texture3D](class_texture3d.md)\ )
- [Texture3D](class_texture3d.md) **get_texture**\ (\ )

The 3D texture to be used. Values are linearly interpolated between the texture's pixels.

**Note:** To get better performance, the 3D texture's resolution should reflect the `size` of the attractor. Since particle attraction is usually low-frequency data, the texture can be kept at a low resolution such as 64×64×64.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [GPUParticlesAttractor3D](class_gpuparticlesattractor3d.md) · [VisualInstance3D](class_visualinstance3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [GPUParticles3D](class_gpuparticles3d.md) · [CPUParticles3D](class_cpuparticles3d.md) · [Vector3](class_vector3.md) · [Texture3D](class_texture3d.md)
