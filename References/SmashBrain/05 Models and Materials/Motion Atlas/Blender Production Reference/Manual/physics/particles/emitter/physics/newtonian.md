---
title: "Newtonian"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/particles/emitter/physics/newtonian.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/physics/newtonian.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/physics/newtonian.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Newtonian

Section anchor. ^rst-c11ccf16c9c77e38

**UI reference**
:Panel:     **Particle System → Physics**
:Type:      Newtonian
The particles will move according to classical (Newtonian) mechanics.
Particles start their life with the specified initial velocities and angular velocities,
and move according to external forces.
The response to environment and to forces is computed differently,
according to the given integrator chosen by the animator.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_particles_emitter_physics_newtonian_panel.png).
Newtonian Physics settings.

## Forces

Section anchor. ^rst-3782335cbefc93b6

**UI reference**
:Panel:     **Particle System → Physics → Forces**
**Brownian**
Specify the amount of Brownian motion.
Brownian motion adds random motion to the particles based on a Brownian noise field.
This is nice to simulate small, random wind forces.
**Drag**
A force that reduces particle velocity in relation to its speed and size
(useful in order to simulate air drag or water drag).
**Damp**
Reduces particle velocity (deceleration, friction, dampening).

## Integration

Section anchor. ^rst-5f2c227117fc992a

**UI reference**
:Panel:     **Particle System → Physics → Integration**
Integrators are a set of mathematical methods available to calculate the movement of particles.
The following guidelines will help to choose a proper integrator,
according to the behavior aimed at by the animator.

**Integration**
**Euler**
Also known as "Forward Euler". Simplest integrator.
Very fast but also with less exact results.
If no dampening is used, particles get more and more energy over time.
For example, bouncing particles will bounce higher and higher each time.
Should not be confused with "Backward Euler" (not implemented) which has the opposite feature,
the energy decrease over time, even with no dampening.
Use this integrator for short simulations or simulations with a lot of
dampening where speedy calculations are more important than accuracy.
**Verlet**
Very fast and stable integrator, energy is conserved over time with very little numerical dissipation.
**Midpoint**
Also known as "2nd order Runge-Kutta". Slower than Euler but much more stable.
If the acceleration is constant (no drag for example), it is energy conservative.
It should be noted that in example of the bouncing particles,
the particles might bounce higher than they started once in a while, but this is not a trend.
This integrator is a generally good integrator for use in most cases.
**RK4**
Short for "4th order Runge-Kutta". Similar to Midpoint but slower and in most cases more accurate.
It is energy conservative even if the acceleration is not constant.
Only needed in complex simulations where Midpoint is found not to be accurate enough.
**Timestep**
The amount of simulation time (in seconds) that passes during each frame.
**Subframes**
The number of simulation steps per frame.
Subframes to simulate for improved stability and finer granularity in simulations.
Use higher values for faster-moving particles.

The following options are only available for Fluid type physics:

**Adaptive**
Automatically set the number of subframes.

**Threshold**
A tolerance value that allows the number of subframes to vary.
It sets the relative distance a particle can move before requiring more subframes.

The number of steps per frame will be at least Subframes + 1.
More subframes may be simulated if the fluid becomes turbulent, according to the Threshold.

## Deflection

Section anchor. ^rst-10422683bb73a01f

**UI reference**
:Panel:     **Particle System → Physics → Deflection**
**Size Deflect**
Use the particle size in deflections.
**Die on Hit**
Kill particle when it hits a deflector object.
**Collision Collection**
If set, particles collide with objects from the collection.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/physics/newtonian.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/particles/emitter/physics/newtonian.html)
