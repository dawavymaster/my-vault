---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/particles/hair/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/hair/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/hair/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Introduction

Section anchor. ^rst-f9f3ac60d58e51b9

Hair type particle system can be used for strand-like objects,
such as hair, fur, grass, quills, etc.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_particles_hair_introduction_example.jpg).
Particle hair systems example. Used for the grass and fur.

## Growing

Section anchor. ^rst-0a733e05b1dff998

The first step is to create the hair, specifying the amount of hair strands and their lengths.

The complete path of the particles is calculated in advance.
So everything a particle does a hair may do also.
A hair is as long as the particle path would be for a particle with a lifetime of 100 frames.
Instead of rendering every frame of the particle animation point by point there are calculated
control points with an interpolation, the segments.

## Styling

Section anchor. ^rst-ff7de4f7207ae1ab

The next step is to style the hair. You can change the look of base hairs by changing
the [Physics Settings](../emitter/physics/index.md).

A more advanced way of changing the hair appearance is to use
[Children](../emitter/children.md).
This adds child hairs to the original ones, and has settings for giving them different types of shapes.

You can also interactively style hairs in [Particle Edit Mode](../mode.md).
In this mode, the particle settings become disabled, and you can comb, trim, lengthen, etc. the hair curves.

## Animating

Section anchor. ^rst-704b6a53f4575930

Hair can be made dynamic using the cloth solver.
This is covered in the [Hair Dynamics](dynamics.md#^rst-682655ee12d87aa0) page.

## Rendering

Section anchor. ^rst-8a22725794264ac2

With Cycles you can render hair with specialized hair BSDFs
[Hair BSDF](../../../render/shader_nodes/shader/hair.md) or
[Principled Hair BSDF](../../../render/shader_nodes/shader/hair_principled.md).

Hair can also be used as a basis for
the [Particle Instance Modifier](../../../modeling/modifiers/physics/particle_instance.md),
which allows you to have a mesh be deformed along the curves,
which is useful for thicker strands, or things like grass, or feathers, which may have a more specific look.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/hair/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/particles/hair/introduction.html)
