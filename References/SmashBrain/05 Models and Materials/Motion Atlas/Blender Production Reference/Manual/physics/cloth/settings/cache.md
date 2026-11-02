---
title: "Cache"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/cloth/settings/cache.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/cloth/settings/cache.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/cloth/settings/cache.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Cache

Section anchor. ^rst-bad0984c66153ea3

**UI reference**
:Panel:     **Physics → Cloth Cache**
After you have set up the deflection mesh for the frame range you intend to run the simulation
(including animating that mesh *via* armatures),
you can now tell the cloth simulation to compute (and avoid) collisions.
Select the cloth object and in the *Object* tab,
*Physics* tab, set the *Start* and *End* settings for
the simulation frames you wish to compute, and click the *Bake* button.

Cache settings for cloth are the same as with other dynamic systems.
See [Particle Cache](../../particles/emitter/cache.md) for details.

**Note**
If you move or edit the cloth object **after** you have already run the simulations,
you must clear the cache; otherwise, Blender will use the position of
the current/cached mesh's vertices when trying to represent where they are.

**Note: Subdivision Surface Modifier**
A bake/cache is done for every subdivision level so please use
the **equal** subdivision level for render and preview.

**Note**
You cannot change *Start* or *End* without clearing the bake simulation.
When the simulation has finished, you will notice you have the option to free
the bake, edit the bake and re-bake.

## Editing the Cached Simulation

Section anchor. ^rst-682753c9f475de69

**Important**
Editing the cached simulation is not currently working, see:
[blender/blender#77114 ](https://projects.blender.org/blender/blender/issues/77114) for details.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/cloth/settings/cache.rst#L45).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/cloth/settings/cache.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/cloth/settings/cache.html)
