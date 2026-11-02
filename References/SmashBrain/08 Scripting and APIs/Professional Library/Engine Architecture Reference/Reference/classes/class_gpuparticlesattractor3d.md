---
title: "Godot 4.7 - GPUParticlesAttractor3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_gpuparticlesattractor3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_gpuparticlesattractor3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_gpuparticlesattractor3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# GPUParticlesAttractor3D


**Inherits:** [VisualInstance3D](class_visualinstance3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [GPUParticlesAttractorBox3D](https://docs.godotengine.org/en/4.7/classes/class_gpuparticlesattractorbox3d.html), [GPUParticlesAttractorSphere3D](https://docs.godotengine.org/en/4.7/classes/class_gpuparticlesattractorsphere3d.html), [GPUParticlesAttractorVectorField3D](class_gpuparticlesattractorvectorfield3d.md)

Abstract base class for 3D particle attractors.



## Description


Particle attractors can be used to attract particles towards the attractor's origin, or to push them away from the attractor's origin.

Particle attractors work in real-time and can be moved, rotated and scaled during gameplay. Unlike collision shapes, non-uniform scaling of attractors is also supported.

Attractors can be temporarily disabled by hiding them, or by setting their `strength` to `0.0`.

**Note:** Particle attractors only affect [GPUParticles3D](class_gpuparticles3d.md), not [CPUParticles3D](class_cpuparticles3d.md).



## Properties




```text
+---------------------------+------------------------------------------------------------------------------+----------------+
| :ref:`float<class_float>` | :ref:`attenuation<class_GPUParticlesAttractor3D_property_attenuation>`       | ``1.0``        |
+---------------------------+------------------------------------------------------------------------------+----------------+
| :ref:`int<class_int>`     | :ref:`cull_mask<class_GPUParticlesAttractor3D_property_cull_mask>`           | ``4294967295`` |
+---------------------------+------------------------------------------------------------------------------+----------------+
| :ref:`float<class_float>` | :ref:`directionality<class_GPUParticlesAttractor3D_property_directionality>` | ``0.0``        |
+---------------------------+------------------------------------------------------------------------------+----------------+
| :ref:`float<class_float>` | :ref:`strength<class_GPUParticlesAttractor3D_property_strength>`             | ``1.0``        |
+---------------------------+------------------------------------------------------------------------------+----------------+
```



----



## Property Descriptions






- |void| **set_attenuation**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_attenuation**\ (\ )

The particle attractor's attenuation. Higher values result in more gradual pushing of particles as they come closer to the attractor's origin. Zero or negative values will cause particles to be pushed very fast as soon as the touch the attractor's edges.


----





- |void| **set_cull_mask**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_cull_mask**\ (\ )

The particle rendering layers ([VisualInstance3D.layers](class_visualinstance3d.md)) that will be affected by the attractor. By default, all particles are affected by an attractor.

After configuring particle nodes accordingly, specific layers can be unchecked to prevent certain particles from being affected by attractors. For example, this can be used if you're using an attractor as part of a spell effect but don't want the attractor to affect unrelated weather particles at the same position.

Particle attraction can also be disabled on a per-process material basis by setting [ParticleProcessMaterial.attractor_interaction_enabled](class_particleprocessmaterial.md) on the [GPUParticles3D](class_gpuparticles3d.md) node.


----





- |void| **set_directionality**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_directionality**\ (\ )

Adjusts how directional the attractor is. At `0.0`, the attractor is not directional at all: it will attract particles towards its center. At `1.0`, the attractor is fully directional: particles will always be pushed towards local -Z (or +Z if `strength` is negative).

**Note:** If `directionality` is greater than `0.0`, the direction in which particles are pushed can be changed by rotating the **GPUParticlesAttractor3D** node.


----





- |void| **set_strength**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_strength**\ (\ )

Adjusts the strength of the attractor. If `strength` is negative, particles will be pushed in the opposite direction. Particles will be pushed *away* from the attractor's origin if `directionality` is `0.0`, or towards local +Z if `directionality` is greater than `0.0`.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [VisualInstance3D](class_visualinstance3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [GPUParticlesAttractorVectorField3D](class_gpuparticlesattractorvectorfield3d.md) · [GPUParticles3D](class_gpuparticles3d.md) · [CPUParticles3D](class_cpuparticles3d.md) · [float](class_float.md) · [int](class_int.md) · [ParticleProcessMaterial](class_particleprocessmaterial.md)
