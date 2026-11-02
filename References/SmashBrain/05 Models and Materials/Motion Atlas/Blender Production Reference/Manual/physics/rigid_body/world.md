---
title: "Rigid Body World"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/rigid_body/world.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/rigid_body/world.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/rigid_body/world.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.RigidBodyWorld`. ^rst-36c7e10d85876cc6

Reference anchor: `bpy.ops.rigidbody.world`. ^rst-c557528fff5dfdab

# Rigid Body World

Section anchor. ^rst-fac00592b73f6eea

**UI reference**
:Panel:     **Scene → Rigid Body World**
The *Rigid Body World* is a group of rigid body objects,
which holds settings that apply to all rigid bodies in this simulation.

When you add rigid body physics to an object,
primary there is created a group of objects with default "RigidBodyWorld" name.
Rigid body objects automatically are added to this group when you add rigid body physics for them.
You can create several Rigid Body World [Collections](../../scene_layout/collections/collections.md)
and allocate the rigid body objects with the [Collections panel](../../scene_layout/collections/collections.md#^rst-1b64777127764820).

Rigid body objects and constraints are only taken into account by the simulation
if they are in the collection specified in the *Collection* field of the *Rigid Body World* panel in the *Scene* tab.

## Settings

Section anchor. ^rst-fc8625d15bd9f04f

**Rigid Body World**
Enable/disable evaluation of the rigid body simulation based on the rigid body objects
participating in the specified group of Rigid Body World.
**Remove Rigid Body World**
Remove rigid body simulation from the current scene.
**Collection**
Containing rigid body objects participating in this simulation.
**Constraints**
Containing rigid body object constraints participating in the simulation.

Simulation quality and timing settings:

**Speed**
Can be used to speed up/slow down the simulation.
**Split Impulse**
Enable/disable reducing extra velocity that can build up when objects collide
(lowers the simulation stability a little so use only when necessary).
Limits the force with which objects are separated on collision, generally produces nicer
results, but makes the simulation less stable (especially when stacking many objects).
**Substeps Per Frame**
Number of simulation steps taken per frame (higher values are more accurate but slower).
This only influences the accuracy and not the speed of the simulation.
**Solver Iterations**
Amount of constraint solver iterations made per simulation step (higher values are more accurate but slower).
Increasing this makes constraints and object stacking more stable.

## Rigid Body Cache

Section anchor. ^rst-86e7e654a18b0463

**UI reference**
:Panel:     **Scene → Rigid Body World → Cache**
The *Cache* subpanel specifies the frame range in which the simulation is active.
Can be used to bake the simulation.

**Start/End**
First and last frame of the simulation.
**Bake**
Calculates the simulation and protects the cache. You need to be in *Object Mode* to bake.
**Delete Bake**
Active after the baking of simulation. Clears the baked cache.
**Calculate to Frame**
Bake physics to current frame.
**Current Cache to Bake**
Bake from Cache.
**Bake All Dynamics**
Bake all physics.
**Delete All Bakes**
Deletes all baked caches of all objects in the current scene.
**Update All to Frame**
Update cache to current frame.

If you have not saved the blend-file, the cache is created in memory,
so save your file first or the cache may be lost.

## Rigid Body Field Weights

Section anchor. ^rst-2b1ff99dd1ebfc7a

**UI reference**
:Panel:     **Scene → Rigid Body World → Field Weights**
As other physics dynamics systems, rigid body simulation are also influenced by external force effectors.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/rigid_body/world.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/rigid_body/world.html)
