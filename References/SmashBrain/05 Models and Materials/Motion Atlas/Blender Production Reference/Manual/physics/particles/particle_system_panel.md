---
title: "Particle System Panel"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/particles/particle_system_panel.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/particle_system_panel.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/particle_system_panel.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Particle System Panel

Section anchor. ^rst-1aaedf6eaa305412

**UI reference**
:Panel:     **Particle System → Particle System**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_particles_particle-system-panel_panel.png).
Particle System panel.

These are the basic settings.

**Active Particle System**
The [List View](../../interface/controls/templates/list_view.md#^rst-30b0b2b861105e66) of the objects Particle Modifier(s).

**Specials**
**Copy Active to Selected Objects**
Copies the active particle system to all selected objects.
**Copy All to Selected Objects**
Copies all particle systems from the active object to all selected objects.
**Duplicate Particle Systems**
Duplicates the particle system within the active object.
The *Duplicate Settings* option (in the [bpy.ops.screen.redo_last](../../interface/undo_redo.md#^rst-aef268894086f8e8) panel) will duplicate
settings as well, so the new particle system uses its own settings.

Reference anchor: `bpy.ops.particle.particle_system_remove_all`. ^rst-ab560ea55cada02d

**Remove All Particle Systems**
Remove all particle system within the active object.

**Particle Settings**
The [Data-Block menu](../../interface/controls/templates/data_block.md#^rst-00f0f25bd9d2ab5a) for settings.

**Type**
Main selector of the system type.

**Emitter**
In such a system, particles are [emitted](emitter/index.md) from the object.
**Hair**
Use [Hair](hair/index.md) type, rendered as strands.

**Regrow**
Regrows the hair for each frame. This is useful when you are animating properties.
**Advanced**
Enables advanced settings which reflect the same ones as working in Emitter mode.

**Note**
This manual assumes that this option is enabled.

**Segments**
Controls the number of parts a hair is made of.
Increasing this value will improve the quality of animations.

## Workflow

Section anchor. ^rst-e2fec5c7e934929e

The process for working with standard particles is:

1. Create the mesh which will emit the particles.
1. Create one or more Particle Systems to emit from the mesh. Many times, multiple
    particle systems interact or merge with each other to achieve the overall desired effect.
1. Tailor each Particle System's settings to achieve the desired effect.
1. Animate the base mesh and other particle meshes involved in the scene.
1. Define and shape the path and flow of the particles.
1. For [Hair](hair/index.md) particle systems: Sculpt the emitter's flow
    (cut the hair to length and comb it for example).
1. Make final render and do physics simulation(s), and tweak as needed.

### Creating a Particle System

Section anchor. ^rst-d738810bd00c55d0

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_particles_particle-system-panel_create-new.png).
Adding a particle system.

To add a new particle system to an object, go to the *Particles* tab of the Properties
editor and click the [icon omitted: add] button. An object can have many Particle Systems.

Each particle system has separate settings attached to it.
These settings can be shared among different particle systems, so one does not have to copy
every setting manually and can use the same effect on multiple objects.

#### Types of Particle Systems

Section anchor. ^rst-8d39d4580c0fa452

Reference anchor: `fig-particle-intro-system-type`. ^rst-354db8d8f7654485

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_particles_particle-system-panel_select-type.png).
Particle System Types.

After you have created a particle system,
the Properties fills with many panels and buttons.
But do not panic! There are two different types of particle systems,
and you can change between these two with the *Type* selector:
Emitter and Hair.

The settings in the *Particle System* tab are partially different for each system type.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/particle_system_panel.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/particles/particle_system_panel.html)
