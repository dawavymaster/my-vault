---
title: "Godot 4.7 - GPUParticlesCollision3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_gpuparticlescollision3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_gpuparticlescollision3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_gpuparticlescollision3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# GPUParticlesCollision3D


**Inherits:** [VisualInstance3D](class_visualinstance3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [GPUParticlesCollisionBox3D](https://docs.godotengine.org/en/4.7/classes/class_gpuparticlescollisionbox3d.html), [GPUParticlesCollisionHeightField3D](class_gpuparticlescollisionheightfield3d.md), [GPUParticlesCollisionSDF3D](class_gpuparticlescollisionsdf3d.md), [GPUParticlesCollisionSphere3D](https://docs.godotengine.org/en/4.7/classes/class_gpuparticlescollisionsphere3d.html)

Abstract base class for 3D particle collision shapes affecting [GPUParticles3D](class_gpuparticles3d.md) nodes.



## Description


Particle collision shapes can be used to make particles stop or bounce against them.

Particle collision shapes work in real-time and can be moved, rotated and scaled during gameplay. Unlike attractors, non-uniform scaling of collision shapes is *not* supported.

Particle collision shapes can be temporarily disabled by hiding them.

**Note:** [ParticleProcessMaterial.collision_mode](class_particleprocessmaterial.md) must be [ParticleProcessMaterial.COLLISION_RIGID](class_particleprocessmaterial.md) or [ParticleProcessMaterial.COLLISION_HIDE_ON_CONTACT](class_particleprocessmaterial.md) on the [GPUParticles3D](class_gpuparticles3d.md)'s process material for collision to work.

**Note:** Particle collision only affects [GPUParticles3D](class_gpuparticles3d.md), not [CPUParticles3D](class_cpuparticles3d.md).

**Note:** Particles pushed by a collider that is being moved will not be interpolated, which can result in visible stuttering. This can be alleviated by setting [GPUParticles3D.fixed_fps](class_gpuparticles3d.md) to `0` or a value that matches or exceeds the target framerate.



## Properties




```text
+-----------------------+--------------------------------------------------------------------+----------------+
| :ref:`int<class_int>` | :ref:`cull_mask<class_GPUParticlesCollision3D_property_cull_mask>` | ``4294967295`` |
+-----------------------+--------------------------------------------------------------------+----------------+
```



----



## Property Descriptions






- |void| **set_cull_mask**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_cull_mask**\ (\ )

The particle rendering layers ([VisualInstance3D.layers](class_visualinstance3d.md)) that will be affected by the collision shape. By default, all particles that have [ParticleProcessMaterial.collision_mode](class_particleprocessmaterial.md) set to [ParticleProcessMaterial.COLLISION_RIGID](class_particleprocessmaterial.md) or [ParticleProcessMaterial.COLLISION_HIDE_ON_CONTACT](class_particleprocessmaterial.md) will be affected by a collision shape.

After configuring particle nodes accordingly, specific layers can be unchecked to prevent certain particles from being affected by colliders. For example, this can be used if you're using a collider as part of a spell effect but don't want the collider to affect unrelated weather particles at the same position.

Particle collision can also be disabled on a per-process material basis by setting [ParticleProcessMaterial.collision_mode](class_particleprocessmaterial.md) on the [GPUParticles3D](class_gpuparticles3d.md) node.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [VisualInstance3D](class_visualinstance3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [GPUParticlesCollisionHeightField3D](class_gpuparticlescollisionheightfield3d.md) · [GPUParticlesCollisionSDF3D](class_gpuparticlescollisionsdf3d.md) · [GPUParticles3D](class_gpuparticles3d.md) · [ParticleProcessMaterial](class_particleprocessmaterial.md) · [CPUParticles3D](class_cpuparticles3d.md) · [int](class_int.md)
