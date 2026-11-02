---
title: "Collision"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/soft_body/collision.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/soft_body/collision.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/soft_body/collision.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Collision

Section anchor. ^rst-db89746a1493cb89

There are two different collision types that you may use:
collision between different objects and internal collision.
We should set one thing straight from the start --
the primary targets of the collision calculation are the vertices of a soft body.
So if you have too few vertices too few collision takes place.
Secondarily, you can use edges and faces to improve the collision calculation.

## Collisions with Other Objects

Section anchor. ^rst-ec9bb6db1d7ec8f1

For a soft body to collide with another object there are a few prerequisites:

- If *Collision Collection* is set, the object must belong to the collection.
- The collision object has to be a mesh object.
- You have to activate the *Collision* in the *Physics* tab for the collision object.
The collision object may also be a soft body.

### Examples

Section anchor. ^rst-1a19971aa7740a1b

A soft body cube colliding with a plane (Fig. [fig-softbody-collision-plane1](collision.md#^rst-8f27f3bc9ae6325e))
works pretty well, but a soft body plane falls right through a cube
that it is supposed to collide with (Fig. [fig-softbody-collision-plane2](collision.md#^rst-7ce00f184135ca48)).

**Table — structured rows**
**Row 1**
**Column 1:**
Reference anchor: `fig-softbody-collision-plane1`. ^rst-8f27f3bc9ae6325e

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_soft-body_collision_cube-plane-1.png).
A soft body cube colliding with a plane.

**Column 2:**
Reference anchor: `fig-softbody-collision-plane2`. ^rst-7ce00f184135ca48

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_soft-body_collision_cube-plane-2.png).
A soft body plane colliding with a cube, so no interaction at all.

Why is that? Because the default method of calculation only checks to see if the four vertices
of the soft body plane collides with the cube as the plane is pulled down by gravity.
You can activate *Collision: Face* (in the *Soft Body Edges* panel) to enable collision between
the face of the plane and the object instead, but this type of calculation takes much longer.

Let us have a closer look at the collision calculation, so you can get an idea of how we might optimize it.

### Calculating Collisions

Section anchor. ^rst-73314d6d454557b9

Soft body simulations are by default done on a per-vertex basis. If the vertices of the soft body
do not collide with the collision object, there will be no interaction between the two objects.

In the video below, you can see the vertices colliding with a plane.
If a vertex penetrates the zone between *Outer* and *Inner*, it is repulsed by a force in
the direction of the face normal. The position that a vertex finally ends up in is dependent
on the forces that act upon it. In the example (the first vertex on the left in the video below)
gravity and the repulsion force of the face balance out.
The speed at which the vertex is pulled out of the collision zone is influenced by the *Choke* parameter
in the [Soft Body Solver settings](settings/solver.md#^rst-5313506e5c23c04a).

[External video (not downloaded or viewed)](https://video.blender.org/w/fe40b174-484d-4715-82ac-70e10fa5bba5)
**See also**
Download the [blend-file ](https://archive.blender.org/wiki/2015/uploads/8/8d/CollidingVertices.blend).

Now let's see what happens if we make vertices heavier and let them travel at a faster speed.
In the video above, you can see vertices traveling at different speeds.
The two on the far right (fifth and sixth) are traveling so fast that they pass right through
the collision zone (this is because of the default solver precision, which we can fix later).
You will notice that the fourth vertex also travels quite fast and because it is heavier
it breaches the inner zone. The first three vertices collide correctly.

You can set up your collision so that edges and even faces are included in the collision calculation
in the *Soft Body Edges* panel with the Collision *Face* and *Edge* options.
The collision is then calculated differently. It is checked whether the edge or face
intersects with the collision object, the collision zones are not used.

### Good Collisions

Section anchor. ^rst-a556f63a02afb9a5

If the collision you have set up is not behaving properly, you can try the following:

- The soft body object must have more subdivisions than the collision object.
Add loop cuts to the soft body object in strategic areas that
you know are most likely to be involved in a collision.
- Check the direction of the face normals.
- If the collision object has sharp spikes, they might penetrate the soft body.
- The resolution of the solver must match the speed at which soft body vertices are traveling.
Lower the parameter *Error Limit* and carefully increase *Min Step*.
- *Outer* and *Inner* should be large enough, but zones of opposite faces should not overlap,
or you have forces in opposite directions.
- If you use strong forces you should use large zones.
- Set *Choke* to a high enough value (all the way up if necessary) if you have difficulties with repelled vertices.
- Colliding faces are difficult to control and need long calculation times. Try not to use them.

Often it is better to create a simplified mesh to use as your collision object,
however, this may be difficult if you are using an animated mesh.

## Self-Collisions

Section anchor. ^rst-be9d97ef60a8c757

For information on self-collision please refer to
the [Self Collision](settings/self_collision.md) settings.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/soft_body/collision.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/soft_body/collision.html)
