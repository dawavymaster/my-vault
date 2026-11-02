---
title: "Fluid"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/particles/emitter/physics/fluid.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/physics/fluid.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/physics/fluid.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.types.SPHFluidSettings`. ^rst-c5cf599c72b0187f

# Fluid

Section anchor. ^rst-8998bb79ac4c3486

**UI reference**
:Panel:     **Particle System → Physics**
:Type:      Fluid
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_particles_emitter_physics_fluid_panel.png).
Fluid Physics settings.

Fluid particles are similar to Newtonian ones but this time particles are influenced by
internal forces like pressure, surface tension, viscosity, springs, etc.
From liquids to slime, goo to sand and wispy smoke the number of possible use cases is endless.

Blender particle fluids use the SPH techniques to solve the particles fluid equations.
Smoothed-particle hydrodynamics (SPH) is a computational method used for simulating fluid flows.
It has been used in many fields of research, including astrophysics, ballistics, vulcanology,
and oceanography. It is a mesh-free Lagrangian method (where the coordinates move with the fluid),
and the resolution of the method can easily be adjusted with respect to variables such as the density.

## Options

Section anchor. ^rst-6e27a3991b716cf0

Fluid physics share options with [Newtonian Physics](newtonian.md).
These are covered on that page.

### Fluid Properties

Section anchor. ^rst-4192c91d36da010f

**Stiffness**
How incompressible the fluid is.
**Viscosity**
Linear viscosity. Use lower viscosity for thicker fluids.
**Buoyancy**
Artificial buoyancy force in negative gravity direction based on pressure differences inside the fluid.

### Advanced

Section anchor. ^rst-9b54432ad6a74051

**UI reference**
:Panel:     **Particle System → Physics → Advanced**
**Repulsion Factor**
How strongly the fluid tries to keep from clustering (factor of stiffness).
Checkbox sets repulsion as a factor of stiffness.
**Stiff Viscosity**
Creates viscosity for expanding fluid. Checkbox sets this to be a factor of normal viscosity.
**Interaction Radius**
Fluid's interaction radius. Checkbox sets this to be a factor of 4 × *particle size*.
**Rest Density**
Density of fluid when at rest. Checkbox sets this to be a factor of default density.

### Springs

Section anchor. ^rst-e3ded9d0a1d69f98

**UI reference**
:Panel:     **Particle System → Physics → Springs**
**Force**
Spring force.
**Rest Length**
Rest length of springs. Factor of particle radius. Checkbox sets this to be a factor of 2 × *particle size*.

**Viscoelastic Springs**
Use viscoelastic springs instead of Hooke's springs.
**Elastic Limit**
How much the spring has to be stretched/compressed in order to change its rest length.
**Plasticity**
How much the spring rest length can change after the elastic limit is crossed.
**Initial Rest Length**
Use initial length as spring rest length instead of 2 × *particle size*.
**Frames**
Create springs for this number of frames since particle's birth (0 is always).

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/physics/fluid.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/particles/emitter/physics/fluid.html)
