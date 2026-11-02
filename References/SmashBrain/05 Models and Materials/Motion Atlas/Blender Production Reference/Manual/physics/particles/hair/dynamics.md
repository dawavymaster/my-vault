---
title: "Hair Dynamics"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/particles/hair/dynamics.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/hair/dynamics.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/hair/dynamics.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `hair-dynamics`. ^rst-682655ee12d87aa0

# Hair Dynamics

Section anchor. ^rst-320a9372c0c41cac

**UI reference**
:Panel:     **Particle System → Hair Dynamics**
Hair particles can have dynamic properties using physics.
To enable hair physics, click the checkbox beside *Hair Dynamics*.

**Quality Steps**
Quality of the simulation in steps per frame (higher is better quality but slower).

**Pin Goal Strength**
Spring stiffness of the vertex target position.

**Warning**
If you use motion blur in your animation,
you will need to bake one extra frame past the last frame which you will be rendering.

## Collisions

Section anchor. ^rst-b7386fc84f1c7a07

**Quality**
A general setting for how fine and good a simulation you wish.
Higher numbers take more time but ensure less tears and penetrations through the hair.
**Distance**
The distance another object must get to the hair for
the simulation to repel the hair out of the way.
Smaller values might cause errors but provide some speed-up while
larger will give unrealistic results if too large and can be slow.
It is best to find a good in between value.
**Impulse Clamping**
Prevents explosions in tight and complicated collision situations
by restricting the amount of movement after a collision.
**Collision Collection**
Only objects that are a part of this [Collection](../../../scene_layout/collections/index.md)
can collide with the hair. Note that these objects must also have Collision physics enabled.

## Structure

Section anchor. ^rst-829327fbfb0b6b8b

**UI reference**
:Panel:     **Particle System → Hair Dynamics → Structure**
**Vertex Mass**
Value for the mass of the hair.
**Stiffness**
Controls the bending stiffness of the hair strands.

**Random**
Random stiffness of hair.

**Damping**
Damping of bending motion.

## Volume

Section anchor. ^rst-53a47fcdff17b5b2

**UI reference**
:Panel:     **Particle System → Hair Dynamics → Volume**
Some phenomena of real-world hair can be simulated more efficiently using a volumetric model instead
of the basic geometric strand model. This means constructing a regular grid such as those used in
fluid simulations and interpolating hair properties between the grid cells.

**Air Drag**
Controls how thick the air is around the hair causing the hair to flow slower.
**Internal Friction**
Amount of friction between individual hairs.
**Voxel Grid Cell Size**
Size of the voxel grid cells for interaction effects.

**Density Target**
Maximum density of the hair.
**Density Strength**
The influence that the *Density Target* has on the simulation.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/hair/dynamics.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/particles/hair/dynamics.html)
