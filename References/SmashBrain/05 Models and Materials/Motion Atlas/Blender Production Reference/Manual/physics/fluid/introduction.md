---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/fluid/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/fluid/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/fluid/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Introduction

Section anchor. ^rst-f9f3ac60d58e51b9

## Liquid Simulations

Section anchor. ^rst-948ab3bf790b791c

Fluid physics are used to simulate physical properties of liquids especially water.
While creating a scene in Blender, certain objects can be marked to become a part of the fluid simulation.
For a fluid simulation you have to have a domain to define the space that the simulation takes up.
In the domain settings you will be able to define the global simulation parameters (such as viscosity
and gravity).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_fluid_introduction_liquid-example.png).
> Figure option: :align: center
Example of a liquid simulation.

## Gas Simulations

Section anchor. ^rst-ad8cd6bd39ec140a

Gas or smoke simulations are a subset of the fluids system, and can be used for simulating collections
of airborne solids, liquid particulates and gases, such as those that make up smoke.
It simulates the fluid movement of air and generates animated [Voxel](../../glossary/index.md#^rst-da3e71d13a500f68)
textures representing the density, heat, and velocity of other fluids or suspended particles
(e.g. smoke) which can be used for rendering.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_fluid_introduction_fire-example.png).
> Figure option: :align: center
Example of a fire simulation.

Gases or smoke are emitted inside of a [Domain](type/domain/index.md) from
a mesh object or particle system. The smoke movement is controlled by airflow inside the domain,
which can be influenced by [Effector](type/effector.md) objects.
Smoke will also be affected by the scene's gravity and [force fields](../forces/force_fields/index.md).
Airflow inside the domain can affect other physics simulations
via the [Fluid Flow](../forces/force_fields/types/fluid_flow.md) force field.

## Workflow

Section anchor. ^rst-6603305a5da9669c

At least a [Domain](type/domain/index.md) object and
one [Flow](type/flow.md) object are required to create a fluid simulation.

1. Create a [Domain object](type/domain/index.md)
    that defines the bounds of the simulation volume.
1. Set up [Flow](type/flow.md) objects which will emit fluid.
1. Set up [Effector](type/effector.md) objects to make
    the fluid interact with objects in the scene.
1. Assign a [material](material.md) to the domain object.
1. Save the blend-file.
1. [Bake the Cache](type/domain/cache.md) for the simulation.

**Note**
There are [Quick Liquid and Quick Smoke](../introduction.md#^rst-62bcd6049d303b44) tools
which will automatically create a domain object with a basic liquid or smoke and fire material.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/fluid/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/fluid/introduction.html)
