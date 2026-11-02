---
title: "Render"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/particles/emitter/render.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/render.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/render.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Render

Section anchor. ^rst-dd34d6803ee45f9a

**UI reference**
:Panel:     **Particle System → Render**
The Render Panel controls how particles appear when they are rendered.

**Note**
Cycles supports only Object and Collection render types.

## Common Settings

Section anchor. ^rst-b4bc728140e17ca7

Scale

**Todo: Add this information.**
Scale Randomness

**Todo: Add this information.**
**Material**
Set which of the object's materials is used to shade the particles.
**Coordinates System**
Use a different object's coordinates to determine the birth of particles.
**Show Emitter**
When disabled, the emitter is no longer rendered. Activate the button *Emitter* to also render the mesh.

## Render As

Section anchor. ^rst-48be305418ea8b80

### None

Section anchor. ^rst-19309be29060478e

When set to *None*, particles are not rendered.
This is useful if you are using the particles to duplicate objects.

Reference anchor: `particle-halo`. ^rst-64f1dfff03e54630

### Halo

Section anchor. ^rst-46a0f54a3d1ca498

Halos are rendered as glowing dots or a little cloud of light.
Although they are not really lights because they do not cast light into the scene like a light object.
They are called *Halos* because you can see them, but they do not have any substance.

Reference anchor: `particle-path`. ^rst-6b0eb97a9b72e41c

### Path

Section anchor. ^rst-dc1db4192458f56d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_particles_emitter_render_path.png).
The Visualization panel for Path visualization.

The *Path* visualization needs a [Hair](../hair/index.md) particle system or
[Keyed](physics/keyed.md) particles.

**B-Spline**
Interpolate hair using B-splines.
This may be an option for you if you want to use low *Render* values.
You lose a bit of control but gain smoother paths.
**Steps**
Set the number of subdivisions of the rendered paths (the value is a power of 2).
You should set this value carefully,
because if you increase the render value by two you need four times more memory to render.
Also the rendering is faster if you use low render values (sometimes drastically).
But how low you can go with this value depends on the waviness of the hair (the value is a power of 2).
This means 0 steps give 1 subdivision,
1 give 2 subdivisions, 2 → 4, 3 → 8, 4 → 16, ... 𝓃 → 2\ <sup>𝓃</sup>.

### Timing

Section anchor. ^rst-9186a104b2d86030

**UI reference**
:Panel:     **Particle System → Render → Timing**
:Type:      Hair
**Absolute Path Time**
Path timing is in absolute frames.
**End**
End time of the practical path.
**Random**
Give the path length a random variation.

Reference anchor: `particle-object`. ^rst-b320465e86e70950

### Object

Section anchor. ^rst-128c27e8c1164876

**UI reference**
:Panel:     **Particle System → Render → Object**
**Instance Object**
The specified object is instanced in place of each particle.

**Global Coordinates**
Use object's global coordinates for instancing.
**Object Rotation**
Use the rotation of the object.
**Object Scale**
Use the size of the object.

Reference anchor: `particle-collection`. ^rst-de2c7c5cdf224d0b

### Collection

Section anchor. ^rst-db0fce223efd07ef

**UI reference**
:Panel:     **Particle System → Render → Collection**
**Instance Collection**
The objects that belong to a collection are instanced sequentially in the place of the particles.
**Whole Collection**
Use the whole group at once, instead of one of its elements, the group being displayed in place of each particle.
**Pick Random**
The objects in the group are selected in a random order, and only one object is displayed in place of a particle.
**Global Coordinates**
Use object's global coordinates for instancing.
**Object Rotation**
Use the rotation of the objects.
**Object Scale**
Use the size of the objects.

#### Use Count

Section anchor. ^rst-6135c0c091de8f1d

**UI reference**
:Panel:     **Particle System → Render → Collection → Use Count**
Use objects multiple times in the same groups.
Specify the order and number of times to repeat each object with the [list view](../../../interface/controls/templates/list_view.md#^rst-30b0b2b861105e66) that appears.

**[icon omitted: add] Copy Particle Instance Object**
Duplicates the selected object in the list.
**[icon omitted: remove] Remove Particle Instance Object**
Removes the selected object from the list.

## Extra

Section anchor. ^rst-b9bcb1dcc2680e9a

**UI reference**
:Panel:     **Particle System → Render → Extra**
Reference anchor: `bpy.types.ParticleSettings.use_parent_particles`. ^rst-9ba2e7289ef331db

**Parents Particles**
Render also parent particles if child particles are used.
Children have a lot of different deformation options,
so the straight parents would stand between their curly children.
So by default *Parents* are not rendered if you activate *Children*.
See [Children](children.md).

**Unborn**
Render particles before they are born.
**Dead**
Render particles after they have died.
This is very useful if particles die in a collision *Die on hit*, so you can cover objects with particles.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/render.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/particles/emitter/render.html)
