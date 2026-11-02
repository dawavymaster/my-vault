---
title: "Keyed"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/particles/emitter/physics/keyed.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/physics/keyed.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/physics/keyed.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.types.ParticleHairKey`. ^rst-8f1f3f6e5f2b28f1

Reference anchor: `bpy.types.ParticleKey`. ^rst-515bf2dfca8134b0

Reference anchor: `bpy.types.ParticleTarget`. ^rst-35189edbcf923ef1

# Keyed

Section anchor. ^rst-67c3f3ff88bc4e7d

**UI reference**
:Panel:     **Particle System → Physics**
:Type:      Keyed
The path of Keyed particles is determined between particles of any two (or more) particle systems.
This allows the creation of a chains of systems to create long strands or groovy moving particles.
Basically the particles have no dynamics but are interpolated from one system to the next each frame.

To setup *Keyed* particles you need at least two particle systems in the *Keys* list.

## Options

Section anchor. ^rst-6aca557fe83e5ca7

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_particles_emitter_physics_keyed_panel.png).
> Figure option: :align: right
Keyed Physics settings.

**Loops**
Sets the number of times the entire *Keys* list is repeated. Disabled if *Use Timing* is enabled.
**Use Timing**
Enabling this option allows you to specify the timing for each key independently,
using the *Time* and *Duration* options.
By default, the *Use Timing* option is deactivated, and the particles will pass through all keys
for a time equal to its lifetime. A shorter lifetime means faster movement.
The lifetime will be split equally between the keys,
this may lead to varying particle speeds between the targets.

## Relations

Section anchor. ^rst-9855ade64e14513b

**UI reference**
:Panel:     **Particle System → Physics → Relations**
**Key Targets**
The [list view](../../../../interface/controls/templates/list_view.md#^rst-30b0b2b861105e66) of keys (target particle systems).
**Object**
The name of a target object for the selected key. If empty it uses the current particle system.
**System**
Index of particle system on the target object.
**Time**
The time (frame number) at which the particles will be at the position of the selected system.
Note also that the *Start* frame of the Keyed system adds an offset to this time.
**Duration**
How long (in frames) the particles stay on this system before they start moving to the next one.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/physics/keyed.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/particles/emitter/physics/keyed.html)
