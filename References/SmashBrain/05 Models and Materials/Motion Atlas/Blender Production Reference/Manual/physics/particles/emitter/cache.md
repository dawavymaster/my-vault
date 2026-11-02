---
title: "Cache"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/particles/emitter/cache.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/cache.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/cache.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Cache

Section anchor. ^rst-009bc64b4e35e408

**UI reference**
:Panel:     **Particle System → Cache**
In order to improve real-time response and avoid unnecessary recalculation of particles,
the particle data can be cached in memory or stored on a drive.

The *Emitter* particle system uses a unified system for caching and baking (together with Soft Body and Cloth).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_particles_emitter_cache_settings.png).
Particles Cache settings.

**See also**
See the [General Baking](../../baking.md) docs for more information.

## Hints

Section anchor. ^rst-6d3686ef6d2da814

- The simulation is only calculated for positive frames
in between the *Start* and *End* frames of the *Cache* panel, whether you bake or not.
So if you want a simulation that is longer than the default frame range, you have to change the *End* frame.
- When an animation is played, each physics system writes each frame to the cache.
Note that for the cache to fill up,
one has to start the playback before or on the frame that the simulation starts.
- The cache is cleared automatically on changes. But not on all changes,
so it may be necessary to delete it manually, e.g. if you change a force field.
- The system is protected against changes after baking.
If for example the mesh changes the simulation is not calculated anew.
- The bake result can be cleared by clicking on the *Delete Bake* button in the simulation cache settings.
- A simulation can only be edited in Particle Edit Mode when it has been baked in memory.
And cannot be edited if the Disk Cache is used.
- If you are not allowed to write to the required subdirectory caching will not take place,
e.g. if your blend-file path is very long and your operating system
has a limit on the path length that is supported.
- Be careful with the sequence of modifiers in the modifier stack.
You may have a different number of faces in the 3D Viewport and
for rendering (e.g. when using subdivision surface), if so,
the rendered result may be very different from what you see in
the 3D Viewport.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/cache.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/particles/emitter/cache.html)
