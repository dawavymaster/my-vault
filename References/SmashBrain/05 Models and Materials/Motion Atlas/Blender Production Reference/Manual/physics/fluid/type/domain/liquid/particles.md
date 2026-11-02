---
title: "Particles"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/fluid/type/domain/liquid/particles.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/fluid/type/domain/liquid/particles.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/fluid/type/domain/liquid/particles.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

# Particles

Section anchor. ^rst-d1cb47d61e0ac3a8

**Note**
Enabling a secondary particle type will also create a particle system for that type of particle.
Disabling a particle type will delete this particle system including its settings.
These particle systems are not part of the mesh generation.
They will need to have geometry assigned in order to be rendered.

Reference anchor: `bpy.types.FluidDomainSettings.use_spray_particles`. ^rst-e286fe24b2ff3f1a

**Spray**
Create spray particles during the secondary particle simulation. Spray particles are those that
appear to fly through the air above the liquid surface when there is a bigger splash.

Reference anchor: `bpy.types.FluidDomainSettings.use_foam_particles`. ^rst-d4778e875f8b6f02

**Foam**
Create foam particles during the secondary particle simulation. Foam particles are those that
solely move on the liquid surface.

Reference anchor: `bpy.types.FluidDomainSettings.use_bubble_particles`. ^rst-f41e13cc93496b7c

**Bubbles**
Create bubble particles during the secondary particle simulation. Bubble particles are those that
move below the liquid surface.

Reference anchor: `bpy.types.FluidDomainSettings.sndparticle_combined_export`. ^rst-656120842201d735

**Combined Export**
Select particle types that should go into the same particle system. This option has no effect
on the outcome of the simulation. It only changes the way particle systems are allocated in
the particle settings.

Reference anchor: `bpy.types.FluidDomainSettings.particle_scale`. ^rst-c2d98f8d8fd76184

**Upres Factor**
Factor by which to enhance the resolution of the particle simulation. The scaling factor is coupled
to the [Resolution Divisions](../settings.md#^rst-2587cfbe93c1b744) (i.e. the particle
simulation is this times bigger than the base simulation).

Reference anchor: `bpy.types.FluidDomainSettings.sndparticle_potential_max_wavecrest`. ^rst-c0a595724e35db7a

**Wave Crest Potential Maximum**
Upper clamping threshold for marking fluid cells as wave crests. A higher value results in less
marked cells.

Reference anchor: `bpy.types.FluidDomainSettings.sndparticle_potential_min_wavecrest`. ^rst-5307d1c821e3c901

**Wave Crest Potential Minimum**
Lower clamping threshold for marking fluid cells as wave crests. A lower value results in more
marked cells.

Reference anchor: `bpy.types.FluidDomainSettings.sndparticle_potential_max_trappedair`. ^rst-907bec89677d5fb4

**Trapped Air Potential Maximum**
Upper clamping threshold for marking fluid cells where air is trapped.
A higher value results in less marked cells.

Reference anchor: `bpy.types.FluidDomainSettings.sndparticle_potential_min_trappedair`. ^rst-cf5ed94ea48982c0

**Trapped Air Potential Minimum**
Lower clamping threshold for marking fluid cells where air is trapped.
A lower value results in more marked cells.

Reference anchor: `bpy.types.FluidDomainSettings.sndparticle_potential_max_energy`. ^rst-dfab2b5a8039411d

**Kinetic Energy Potential Maximum**
Upper clamping threshold that indicates the fluid speed where cells start to emit particles.
A higher value results in generally less particles.

Reference anchor: `bpy.types.FluidDomainSettings.sndparticle_potential_min_energy`. ^rst-ce6310c7c7d31099

**Kinetic Energy Potential Minimum**
Lower clamping threshold that indicates the fluid speed where cells start to emit particles.
A lower value results in generally more particles.

Reference anchor: `bpy.types.FluidDomainSettings.sndparticle_potential_radius`. ^rst-d3c448719a35dc18

**Potential Radius**
Radius to compute potential for each cell. Higher values are slower but create smoother potential grids.

Reference anchor: `bpy.types.FluidDomainSettings.sndparticle_update_radius`. ^rst-ddfb4d3ad44290e1

**Particle Update Radius**
Radius to compute position update for each particle.
Higher values are slower but particles move less chaotic.

Reference anchor: `bpy.types.FluidDomainSettings.sndparticle_sampling_wavecrest`. ^rst-bb3760d50b3f798b

**Wave Crest Particle Sampling**
Maximum number of particles generated per wave crest cell per frame.

Reference anchor: `bpy.types.FluidDomainSettings.sndparticle_sampling_trappedair`. ^rst-c3a4faee473ffbe2

**Trapped Air Particle Sampling**
Maximum number of particles generated per trapped air cell per frame.

Reference anchor: `bpy.types.FluidDomainSettings.sndparticle_life_max`. ^rst-fa4576432d5b1bea

**Particle Life Maximum**
Highest possible particle lifetime.

Reference anchor: `bpy.types.FluidDomainSettings.sndparticle_life_min`. ^rst-57dd16d34a2d5cd2

**Particle Life Minimum**
Lowest possible particle lifetime.

Reference anchor: `bpy.types.FluidDomainSettings.sndparticle_bubble_buoyancy`. ^rst-21967e55d1c702cd

**Bubble Buoyancy**
Amount of buoyancy force that rises bubbles. A high value results in bubble movement mainly upwards.

Reference anchor: `bpy.types.FluidDomainSettings.sndparticle_bubble_drag`. ^rst-4c53bcd261699db2

**Bubble Drag**
Amount of drag force that moves bubbles along with the fluid. A high value results in bubble movement
mainly along with the fluid.

Reference anchor: `bpy.types.FluidDomainSettings.sndparticle_boundary`. ^rst-fa62cf671f18e173

**Particles in Boundary**
- :Delete: Delete secondary particles that are inside obstacles or left the domain.
- :Push Out: Push secondary particles that left the domain back into the domain.

Reference anchor: `bpy.ops.fluid.bake_particles`. ^rst-41c5d430e14075a8

Reference anchor: `bpy.ops.fluid.free_particles`. ^rst-ac647a05cca191b6

**Bake Particles, Free Particles**
This option is only available when using the [Modular](../cache.md#^rst-6b6a935cb36643e4) cache type.

The progress will be displayed in the status bar. Pressing **Esc** will pause the simulation.

Once the simulation has been baked, the cache can be deleted by pressing *Free Particles*.
It is possible to pause or resume a *Bake Particles* process.

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/fluid/type/domain/liquid/particles.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/fluid/type/domain/liquid/particles.html)
