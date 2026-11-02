---
title: "Particle Info Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/input/particle_info.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/particle_info.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/particle_info.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeParticleInfo`. ^rst-4b910f9ef7e6af0c

# Particle Info Node

Section anchor. ^rst-1325411402f2cb75

**Cycles Only**

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeParticleInfo.webp).
> Figure option: :align: right
> Figure option: :alt: Particle Info Node.
The *Particle Info* node can be used in the material node tree for objects that are used as the instancing objects,
when you use *Object* or *Collection* [Render mode](../../../physics/particles/emitter/render.md) of a particle system.

This node gives access to the data of the particle that spawned the object instance.
It can be useful to give some variation to a single material assigned to multiple instances of instancing object.

**Note**
This node currently only supports parent particles. Info from child particles is not available.

## Inputs

Section anchor. ^rst-da0f922a9edd5595

This node has no inputs.

## Properties

Section anchor. ^rst-cc94cb0e8a22d7be

This node has no properties.

## Outputs

Section anchor. ^rst-20bbde20235969a4

**Index**
Index number of the particle (from 0 to number of particles).
**Random**
A random per-particle value in the range from 0 to 1.
It can for example be used in combination with a color ramp, to randomize the particle color.
**Age**
Age of the particle in frames.
**Lifetime**
Total lifespan of the particle in frames.
**Location**
Location of the particle.
**Size**
Size of the particle.
**Velocity**
Velocity of the particle.
**Angular Velocity**
Angular velocity of the particle.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/particle_info.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/input/particle_info.html)
