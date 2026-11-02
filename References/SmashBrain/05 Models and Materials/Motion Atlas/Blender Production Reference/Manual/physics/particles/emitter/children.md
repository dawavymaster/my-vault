---
title: "Children"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/particles/emitter/children.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/children.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/children.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Children

Section anchor. ^rst-c3ff6c21487e40c7

**UI reference**
:Panel:     **Particle System → Children**
*Children* are *Hair* or *Emitter* particles originating from individual particles.
They make it possible to work primarily with a relatively low amount of Parent particles,
for whom the physics are calculated. The children are then aligned to their parents.
The number and visualization of the children can be changed without a recalculation of the physics.

If you activate children, the parents are no longer rendered. This can be enabled in the Render panel
[Parent Particles](render.md#^rst-9ba2e7289ef331db). By default, parent particles
are not rendered because the shape of the children can be quite different from that of their parents.

## Common Options

Section anchor. ^rst-29634f9bb5184de4

**Child Type**
**None**
No children are generated.
**Simple**
Children are emitted from the parent position.
**Interpolated**
Children are emitted between the *Parent* particles on the faces of a mesh.
They interpolate between adjacent parents. This is especially useful for fur,
because you can achieve an even distribution.
Some of the children can become virtual parents, which are influencing other particles nearby.
**Display Amount**
The number of children in the 3D Viewport.
**Render Amount**
The number of children to be rendered.
**Length**
Length of child paths.
**Threshold**
Amount of particles left untouched by child path length.
**Seed**
Offset in the random number table for child particles, to get a different randomized result.

### Clumping

Section anchor. ^rst-c264a9a9cabba1c2

**UI reference**
:Panel:     **Particle System → Children → Clumping**
**Use Clump Curve**
Use [ui-curve-widget](../../../interface/controls/templates/curve.md#^rst-ead66f21540f0584) instead of parameters.
**Clump**
Clumping amount along child strands.
The children may meet at their tip (1.0) or start together at their root (-1.0).
**Shape**
Form of *Clump*. Either inverse parabolic (0.99) or exponentially (-0.99).
**Twist**
**Todo: Add this information.**
**Use Twist Curve**
**Todo: Add this information.**
#### Clump Noise

Section anchor. ^rst-4dff53dc54f35f96

Creates random clumps around the parent hair.

**Clump Noise Size**
The size of the clumps.

### Roughness

Section anchor. ^rst-d313ddb3c9c5b65f

**UI reference**
:Panel:     **Particle System → Children → Roughness**
**Use Roughness Curve**
Use [ui-curve-widget](../../../interface/controls/templates/curve.md#^rst-ead66f21540f0584) instead of parameters.
**Uniform, Size**
It is based on children location so it varies the paths in a similar way when the children are near.
**Endpoint, Shape**
"Rough End" randomizes path ends (a bit like random negative clumping).
Shape may be varied from <1 (parabolic) to 10.0 (hyperbolic).
**Random, Size, Threshold**
It is based on a random vector so it is not the same for nearby children.
The threshold can be specified to apply this to only a part of children.
This is useful for creating a few stray children that will not do what others do.

### Kink

Section anchor. ^rst-7ff291a273e6faac

**UI reference**
:Panel:     **Particle System → Children → Kink**
Reference anchor: `fig-particle-child-kink`. ^rst-d9bcf1370585ab99

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_particles_emitter_children_kink.png).
Child particles with Kink.

From left to right: Curl, Radial, Wave, Braid, Spiral.

With *Kink* you can rotate the children around the parent.
See Fig. [fig-particle-child-kink](children.md#^rst-d9bcf1370585ab99) above picture for the different types of *Kink*.

**Kink Type**
**Nothing**
Deactivated.
**Curl**
Children grow in a spiral around the parent hairs.
**Radial**
Children form around the parent a wave shape that passes through the parent hair.
**Wave**
Children form a wave, all in the same direction.
**Braid**
Children braid themselves around the parent hair.
**Spiral**
Generates a spiral at the end of each hair.

**Radius, Resolution**
Define the overall size.
**Shape**
Makes the spiral grow in- or outward.

**Note: Alignment Limitations**
When hair is pointing straight up (along the chosen spiral axis, default Z), spirals may not show up!
This is a limitation of the projection method used.
Giving a slight tilt or random orientation to hairs fixes this.

**Amplitude**
The amplitude of the offset.
**Clump**
How much clump effects kink amplitude.
**Flatness**
How flat the hairs are.

**Frequency**
The frequency of the offset (1/total length). The higher the frequency the more rotations are done.
**Shape**
Where the rotation starts (offset of rotation).

## Simple

Section anchor. ^rst-c631953c7ae7a83c

**Size**
A multiplier for children size.
**Random Size**
Random variation to the size of child particles.

**Radius**
The radius in which the children are distributed around their parents.
This is 3D, so children may be emitted higher or lower than their parents.
**Roundness**
The roundness of the children around their parents. Either in a sphere (1.0) or in-plane (0.0).

## Interpolated

Section anchor. ^rst-8b388021522e9ab8

**Virtual Parents**
Relative amount of virtual parents.
**Long Hair**
Calculate children that suit long hair well.

### Parting

Section anchor. ^rst-b9e1e3ca0e033f56

**Parting**
Creates parting in the children based on parent strands.

**Min/Max**
The minimum/maximum root to tip angle (tip distance/root distance for long hair).

## Example

Section anchor. ^rst-aa6d95703c4b8343

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_particles_emitter_children_round-clump.png).
From left to right: Round: 0.0, Round: 1.0, Clump: 1.0, Clump: -1.0, Shape: -0.99.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/children.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/particles/emitter/children.html)
