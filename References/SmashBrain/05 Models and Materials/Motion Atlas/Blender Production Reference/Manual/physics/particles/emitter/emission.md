---
title: "Emission"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/particles/emitter/emission.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/emission.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/emission.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Emission

Section anchor. ^rst-fc2e91b47c730c50

**UI reference**
:Panel:     **Particle System → Emission**
The *Emitter* system works just like its name says: it emits/produces particles for a certain amount of time.
In such a system, particles are emitted from the selected object from the *Start*
frame to the *End* frame and have a certain lifespan.
These particles are rendered default as [Halos](render.md#^rst-64f1dfff03e54630),
but you may also render this kind of particles as objects
(depending on the particle system's render settings,
see [Visualization](render.md)).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_particles_emitter_emission_settings.png).
Particle Emission settings.

The buttons in the *Emission* panel control the way particles are emitted over time:

**Number**
The maximum amount of parent particles used in the simulation.
**Seed**
Blender uses this as starting point to produce random numbers during the simulation.
**Frame Start**
The start frame of particle emission. You may set negative values,
which enables you to start the simulation before the actual rendering.
**End**
The end frame of particle emission.
**Lifetime**
The lifespan (in frames) of the particles.
**Lifetime Randomness**
A random variation of the lifetime of a given particle.
The shortest possible lifetime is *Lifetime* × (1 - *Random*).
Values above 1.0 are not allowed.
For example with the default *Lifetime* value of 50 a *Random* setting of 0.5
will give you particles with a live span ranging from 50 frames to $50 × (1.0 - 0.5) = 25$
frames, and with a *Random* setting of 0.75 you will get particles with live spans ranging
from 50 frames to $50 × (1.0 - 0.75) = 12.5$ frames.

## Source

Section anchor. ^rst-99716f37d55e203c

**UI reference**
:Panel:     **Particle System → Emission → Source**
**Emit From**
Defines how and where the particles are emitted,
giving precise control over their distribution.

**Tip**
You may use vertex groups to confine the emission, that is done in the *Vertex Groups* panel.

**Vertices**
Emits particles from the vertices of a mesh.
**Faces**
Emits particles from the surface of a mesh's faces.
**Volume**
Emits particles from the volume of an enclosed mesh.

**Tip**
Your mesh must be [Manifold](../../../glossary/index.md#^rst-5d2b8ff9ecb7bb92) to emit particles from the volume.
Some modifiers like the Edge Split Modifier break up the surface,
in which case volume emission will not work correctly!

Reference anchor: `bpy.types.ParticleSettings.use_modifier_stack`. ^rst-9c45761479c9d2e4

**Use Modifier Stack**
Take any [Modifiers](../../../modeling/modifiers/introduction.md) above the Particle Modifier
in the [modifier stack](../../../modeling/modifiers/introduction.md#^rst-24542c819fd65d05) into account when emitting particles,
else it uses the original mesh geometry.

**Note**
Note that particles may differ in the final render if these modifiers
generate different geometry between the viewport and render.

**Distribution**
These settings control how the emissions of particles are distributed
throughout the emission locations when emitting from either *Faces* or *Volume*.

**Jittered**
Particles are placed at jittered intervals on the emitter elements.

**Particles/Face**
Number of emissions per face (0 = automatic).
**Jittering Amount**
Amount of jitter applied to the sampling.
**Random**
Particles are emitted from random locations in the emitter's elements.
**Grid**
Particles are set in a 3D grid and particles near/in the elements are kept.

**Invert Grid**
Invert what is considered the object and what is not.
**Hexagonal**
Uses a hexagonal-shaped grid instead of a rectangular one.
**Resolution**
Resolution of the grid.
**Random**
Add a random offset to grid locations.

**Random Order**
The emitter element indices are gone through
in a random order instead of linearly (one after the other).

Not available for *Grid* distribution.
**Even Distribution**
Particle distribution is made even based on surface area of the elements,
i.e. small elements emit less particles than large elements, so that the particle density is even.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/emission.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/particles/emitter/emission.html)
