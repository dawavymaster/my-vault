---
title: "Exterior"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/soft_body/forces/exterior.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/soft_body/forces/exterior.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/soft_body/forces/exterior.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Exterior

Section anchor. ^rst-d056a2d73cb221cf

Exterior forces are applied to the vertices (and nearly exclusively to the vertices)
of soft body objects. This is done using Newton's Laws of Physics:

- If there is no force on a vertex, it stays either unmoved or moves with constant speed in a straight line.
- The acceleration of a vertex depends on its mass and the force.
The heavier the mass of a vertex the slower the acceleration. The larger the force the greater the acceleration.
- For every action there is an equal and opposite reaction.

Well, this is done only in the range of computing accurateness,
there is always a little damping to avoid overshoot of the calculation.

## Example

Section anchor. ^rst-be03e95dc4f1b7c9

We will begin with a very simple example: the default cube.

- To judge the effect of the external forces you should at first turn off the *Goal*,
so that the vertices are not retracted to their original position.
- Start playback to run the simulation.

What happens? The cube moves in negative Z direction.
Each of its eight vertices is affected by a global, constant force -- the gravitation.
Gravitation without friction is independent from the weight of an object,
so each object you would use as a soft body here would fall with the same acceleration.
The object does not deform, because every vertex moves with the same speed in the same direction.

## Force Fields

Section anchor. ^rst-b7bfe05a906b5cc7

Soft body vertices interact with all the [Force Fields](../../forces/force_fields/index.md)
applied (usually to particles) in the layer, such as wind, force fields,
and what ever physics field effect is on a common layer.

### Soft Body Field Weights

Section anchor. ^rst-7d4af6c7f0d297bf

**UI reference**
:Panel:     **Physics → Soft Body → Field Weights**
The *Soft Body Field Weights* panel allows you to control how much influence
each type of external force field has on the soft body system.

**Effector Collection**
Limit effectors to a specified group. Only effectors in this group will have an effect on the current system.
**Gravity**
Control how much the Global Gravity has an effect on the system.
**All**
Scale all of the effector weights.

Reference anchor: `physics-softbody-forces-exterior-aerodynamics`. ^rst-851ba12e9a210d53

## Aerodynamics

Section anchor. ^rst-c41220643978dfaa

Edges can be affected by wind as they move, and sail or flutter in a breeze.
A simple aerodynamic model of a flag sailing in the wind.

This special exterior force is not applied to the vertices but to the connecting edges.
Technically, a force perpendicular to the edge is applied.
The force scales with the projection of the relative speed on the edge (dot product).
Note that the force is the same if wind is blowing or if you drag the edge through the air
with the same speed. That means that an edge moving in its own direction subject to no force,
and an edge moving perpendicular to its own direction is subjected to maximum force.

The angle and the relative speed between medium and edge is used to calculate the force on the edge.
This force results that vertices with few connecting edges (front of a plane)
fall faster than vertices with more connecting edges (middle of a plane).
If all vertices have the same amount of edges in a direction they fall with equal speed.

The *Aerodynamics* settings are set in the [Soft Body Edges](../settings/edges.md#^rst-0dd17325e1515831) panel.

Reference anchor: `physics-softbody-forces-exterior-goal`. ^rst-aa5e6426120e43e2

## Goal

Section anchor. ^rst-d3c01a752c57077a

A "goal" is a shape that a soft body object tries to conform to.
It acts like a pin on a chosen set of vertices, controlling how much of an effect soft body has on them.

Enabling *Soft Body Goal* tells Blender to use the position (or animated position) of a vertex in the simulation.
Animating the vertices can be done in all the usual ways (F-Curves, armatures, parents, lattices, etc.)
before the soft body simulation is applied. The "goal" is the desired end position for vertices.
How a soft body tries to achieve this goal can be defined using stiffness forces and damping.

See the [Goal Settings](../settings/goal.md) for details.

### Goal Strength

Section anchor. ^rst-4e9b7fb38c58c693

The *Goal Strength* defines how much motion from an animation system gets applied.

A *Goal* value of 1.0 means no soft body simulation,
the object act like any regular animated object (i.e. the vertex is kept at its original position).
When setting *Goal* to 0.0 (or no goal), the vertex is only influenced by physical laws
according to soft body simulation.

By setting goal values between 0.0 and 1.0,
you can blend between having the object affected only by the animation system,
and having the object affected only by the soft body effect.

Goal also serves as a memory, to make sure soft objects don't deform too much,
ending up in the non-soft animated shape. Using the *Vertex Group* weight system,
you can define a *Goal* weight per vertex. To make this look more natural,
spring forces can be defined to control how far vertices can move from their original position.

Often [painting-weight-index](../../../sculpt_paint/weight_paint/index.md#^rst-cae7fe58689439cd) is used to adjust the weight comfortably.
For non-mesh objects the *Weight* parameter of their vertices/control points is used instead;
Use the Context menu in Edit Mode or the *Transform* panel in the Sidebar region.
The weight of *Hair* particles can also be painted in [Particle Edit Mode](../../particles/mode.md).

## Technical Details

Section anchor. ^rst-9ecde1ce67ea22de

In the Soft Body world, vertices of meshes are treated as particles having a mass.
Their movement is determined by the forces affecting them. Beside other forces
the individual particles can interact with another along edges using a physical model
which is very close to shock absorbers used in cars. The working parts are:

- A spring trying to keep the particles at a certain distance.
How hard the spring tries to do that is controlled by the soft body parameter *Stiffness*.
- A damping element to calm the movement down.
The resistance the element builds up against motion is controlled by the soft body parameter *Damping*.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/soft_body/forces/exterior.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/soft_body/forces/exterior.html)
