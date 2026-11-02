---
title: "Boids"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/particles/emitter/physics/boids.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/physics/boids.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/physics/boids.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.types.Boid`. ^rst-75ebd22d6385029c

Reference anchor: `bpy.ops.boid`. ^rst-15ad83bf8feaa34e

# Boids

Section anchor. ^rst-0e4998b5ffd43e3d

**UI reference**
:Panel:     **Particle System → Physics**
:Type:      Boids
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_particles_emitter_physics_boids_panel.png).
Boid Physics settings.

Boids particle systems are controlled by a limited artificial intelligence,
which can be programmed to follow basic rules and behaviors.
They are ideal for simulating flocks, swarms, herds and schools of various kind of animals,
insects and fishes or predators vs. preys simulations.
They can react on the presence of other objects and on the members of their own system.
Boids can handle only a certain amount of information,
therefore the sequence of the *Boid Brain* rules is very important.
In certain situations only the first three parameter are evaluated.

## Movement

Section anchor. ^rst-007932e97cfb87ea

**UI reference**
:Panel:     **Particle System → Physics → Movement**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_particles_emitter_physics_boids_movement.png).
Boid Movement settings.

Boids avoid objects with Collision enabled, move toward goals, and flee from "predators" based on the *Boid Brain*.
Their behavior changes depending on whether they are in the air or on land.

**Allow Flight**
Enables movement in the air.
**Allow Land**
Enables movement on land.
**Allow Climbing**
Enables climbing toward goal objects.

**Max Air Speed**
The maximum velocity boids can achieve while in the air.
**Min Air Speed**
The minimum velocity boids maintain while flying.
**Max Air Acceleration**
Controls how quickly boids can change direction in the air, expressed as a percentage of their maximum velocity.
Higher values result in more agile movements.
**Max Air Angular Velocity**
Limits how sharply boids can turn in the air, expressed as a percentage of 180 degrees.
Lower values create smoother curves during flight.
**Air Personal Space**
The radius of personal space for boids in the air, as a percentage of their particle size.
Larger values reduce crowding in swarms.
**Landing Smoothness**
Adjusts how softly boids land on surfaces.
Higher values ensure gradual transitions when landing.

**Max Land Speed**
The maximum velocity boids can achieve on land.
**Jump Speed**
The velocity boids achieve during jumps.
**Max Land Acceleration**
Controls how quickly boids can change direction on land, expressed as a percentage of their maximum velocity.
**Max Land Angular Velocity**
Limits how sharply boids can turn on land, expressed as a percentage of 180 degrees.
Lower values create smoother, less abrupt turns.
**Land Personal Space**
The radius of personal space for boids on land, as a percentage of their particle size.
Larger values reduce crowding in herds or groups.
**Land Stick Force**
Determines the strength of a force required to influence boids on land.
Use lower values to allow boids to move more freely when interacting with forces.

**Collision Collection**
Restricts collisions to objects within the specified collection.
This is useful for limiting interactions to certain objects or environments.

## Battle

Section anchor. ^rst-6fd81419d2cce1f7

**UI reference**
:Panel:     **Particle System → Physics → Battle**
**Health**
Initial boid health when born.
**Strength**
Maximum caused damage per second on attack.
**Aggression**
Boid will fight this time stronger than enemy.
**Accuracy**
Accuracy of attack.
**Range**
Maximum distance of which a boid can attack.

## Misc

Section anchor. ^rst-ae7f1614a87e2809

**UI reference**
:Panel:     **Particle System → Physics → Misc**
**Banking**
Amount of rotation around velocity vector on turns. Banking of 1.0 gives a natural banking effect.
**Pitch**
Amount of rotation around side vector.
**Height**
Boid height relative to particle size.

## Relations

Section anchor. ^rst-1f03172934d002ba

**UI reference**
:Panel:     **Particle System → Physics → Relations**
**Target**
This [list view](../../../../interface/controls/templates/list_view.md#^rst-30b0b2b861105e66) allows you to set up other particle systems to react with the boids.
**Target Object**
A [data ID](../../../../interface/controls/templates/data_block.md#^rst-eb3d55a97429e6ec) to select an object with a particle system set on.
**System**
Index of the *Object*\ 's particle system as set in the list view in the particle panel.

**Mode**
- :Enemy: Setting the type to *Enemy* will cause the systems to fight with each other.
- :Friend: Will make the systems work together.
- :Neutral: Will not cause them to align or fight with each other.

### Deflection

Section anchor. ^rst-4179d7d6a3f1d6a1

Boids will try to avoid deflector objects according to the Collision rule's weight.
It works best for convex surfaces (some work needed for concave surfaces).

### Force Fields

Section anchor. ^rst-7f08dcf4d58bc680

As other physics types, Boids is also influenced by external force fields.

In addition, special *Boid* force fields can be used with the Boids physics.
These effectors could be predators (positive Strength) that boids try to avoid,
or targets (negative Strength) that boids try to reach
according to the (respectively) *Avoid* and *Goal* rules of the *Boid Brain*.

## Boid Brain

Section anchor. ^rst-ca6297ca362f18f1

**UI reference**
:Panel:     **Particle System → Physics → Boid Brain**
The Boid Brain panel controls how the boids particles will react with each other.
The boids' behavior is controlled by a list of rules.
Only a certain amount of information in the list can be evaluated.
If the memory capacity is exceeded, the remaining rules are ignored.

The rules are by default parsed from top-list to bottom-list
(thus giving explicit priorities),
and the order can be modified using the little arrows buttons on the right side.

**Rule Evaluation**
There are three ways to control how rules are evaluated:

**Average**
All rules are averaged.
**Random**
A random rule is selected for each boid.
**Fuzzy**
Uses fuzzy logic to evaluate rules. Rules are gone through top to bottom.
Only the first rule that affect above the *Rule Fuzziness* threshold is evaluated.
The value should be considered how hard the boid will try to respect a given rule
(a value of 1 means the Boid will always stick to it, a value of 0 means it will never).
If the boid meets more than one conflicting condition at the same time,
it will try to fulfill all the rules according to the respective weight of each.

**Note**
A given boid will try as much as it can to comply to each of the rules it is given,
but it is more than likely that some rule will take precedence on other in some cases.
For example, in order to avoid a predator, a boid could probably "forget" about Collision,
Separate and Flock rules, meaning that "while panicked" it could well run into obstacles,
e.g. even if instructed not to, most of the time.

**In Air**
The current rule affects boids while they are flying.
**On Land**
The current rule affects boids while they are not flying.

### Goal Rule

Section anchor. ^rst-b06a5fd3f2768ec6

Seek goal.

**Object**
Specifies the goal object. If not specified, Boid force fields with negative Strength are used as goals.
**Predict**
Predict target's movements.

### Avoid Rule

Section anchor. ^rst-0b7dee2b8e26578a

Avoid "predators".

**Object**
Specifies the object to avoid.
If not specified, Boid force fields with positive Strength are used as predators.
**Predict**
Predict target's movements.
**Fear Factor**
Avoid object if danger from it is above this threshold.

### Avoid Collision Rule

Section anchor. ^rst-d0d31b000252f415

Avoid objects with activated Deflection.

**Boids**
Avoid collision with other boids.
**Deflectors**
Avoid collision with deflector objects.
**Look Ahead**
Time to look ahead in seconds.

### Separate Rule

Section anchor. ^rst-bff51c11677fd045

Boids move away from each other.

### Flock Rule

Section anchor. ^rst-79c78b7a3c24ec20

Copy movements of neighboring boids, but avoid each other.

### Follow Leader Rule

Section anchor. ^rst-7479315f24e17591

Follows a leader object instead of a boid.

**Distance**
Distance behind leader to follow.
**Line**
Follow the leader in a line.

**Queue Size**
How many boids that are allowed to follow in a line.

### Average Speed Rule

Section anchor. ^rst-5d33eb90e784a622

Maintain average velocity.

**Speed**
Percentage of maximum speed.
**Wander**
How fast velocity's direction is randomized.
**Level**
How much velocity's Z component is kept constant.

### Fight Rule

Section anchor. ^rst-24002d722e348025

Move toward nearby boids.

**Fight Distance**
Attack boids at a maximum of this distance.
**Flee Distance**
Flee to this distance.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/physics/boids.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/particles/emitter/physics/boids.html)
