---
title: "Collision"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/collision.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/collision.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/collision.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

Reference anchor: `bpy.types.CollisionModifier`. ^rst-fd66173a522ed366

Reference anchor: `bpy.types.CollisionSettings`. ^rst-53766a2ef076b696

# Collision

Section anchor. ^rst-dc0944a562d3380c

**UI reference**
:Mode:      Object Mode
:Panel:     **Physics → Collision**
[Particles](particles/index.md), [Soft Bodies](soft_body/index.md)
and [Cloth objects](cloth/index.md) may collide with mesh objects.
[Boids](particles/emitter/physics/boids.md) try to avoid *Collision* objects.

- You may limit the effect on particles to a group of objects
(in the [Field Weights panel](particles/emitter/force_field.md)).
- *Deflection* for soft body objects is difficult, they often penetrate the colliding objects.
- Hair particles ignore deflecting objects
(but you can animate them as soft bodies which take deflection into account).

If you change the deflection settings for an object you have to recalculate the particle,
soft body or cloth system by *Delete Bake*, this is not done automatically.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_collision_toggle.png).
> Figure option: :align: right
A collider object can be temporarily disabled via an animatable toggle to
the right of the button that permanently activates or deactivates it.

## Options

Section anchor. ^rst-811271f58222e9f6

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_collision_panel.png).
Collision panel.

### Collision

Section anchor. ^rst-818485e3b6841331

**Field Absorption**
A deflector can also deflect effectors. You can specify some collision/deflector objects which deflect
a specific portion of the effector force using the *Field Absorption* value. 100% absorption results in no force
getting through the collision/deflector object at all. If you have three collision object behind each other with
e.g. 10%, 43% and 3%, the absorption ends up at around 50% $100 × (1 - 0.1) × (1 - 0.43) × (1 - 0.03)$.

### Particle

Section anchor. ^rst-4ab6e6e323666950

**Permeability**
Fraction of particles passing through the mesh.
**Stickiness**
How much particles stick to the object.
**Kill Particles**
Deletes Particles upon impact.

**Damping**
Damping during a collision (independent of the velocity of the particles).

**Randomize**
Random variation of damping.

**Friction**
Friction during movements along the surface.

**Randomize**
Random variation of friction.

Reference anchor: `physics-collision-soft-body-cloth`. ^rst-f171b242cde529dd

### Soft Body and Cloth

Section anchor. ^rst-0eb912605624c982

It is also important to note that this collision panel is used to tell
all simulations that this object is to participate in colliding/deflecting other objects
on a shared layer (particles, soft bodies, and cloth).

**Note**
The object's shape deforms the cloth,
so the cloth simulation must be inputted the "true" shape of that mesh object at that frame.
This true shape is the basis shape as modified by shape keys or armatures. Therefore,
the Collision Modifier must be **after** any of those.
The image below shows the *Modifiers* panel for the Character mesh object
(not the cloth object).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_collision_stack.png).
Collision stack.

**Damping**
Damping during a collision.
The amount of bounce that the surfaces will have.

  - 0.0 - No damping, soft bodies will have a maximum bounciness.
  - 1.0 - Maximum damping, soft bodies will not bounce at all.

**Thickness**
A padding distance is added to the inside and outside of each face, to help to prevent intersections.
The soft body will come to rest at this distance away from the face of the colliding object.
Outside and inside is defined by the face normal, depicted as blue arrow in Fig. [fig-collision-soft-plane](collision.md#^rst-e8ee73ef6e09721a).

**Outer**
Size of the outer collision zone.
**Inner**
Size of the inner collision zone (padding distance).

Reference anchor: `fig-collision-soft-plane`. ^rst-e8ee73ef6e09721a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_collision_outer-inner.png).
> Figure option: :width: 380px
A soft body vertex colliding with a plane.

**Friction**
A coefficient for how slippery the cloth is when it collides with itself.
For example, silk has a lower coefficient of friction than cotton.

**Single Sided**
When enabled, the collider is considered to represent the boundary of a solid object
rather than a thin surface, and ejects intersecting cloth in the direction of its normal.

**Override Normals**
When enabled, cloth collision impulses act in the direction of the collider normals.

**Note**
*Soft body* collisions are difficult to get perfect.
If one of the objects moves too fast, the soft body will penetrate the mesh.
See also the section about [Soft Bodies](soft_body/index.md).

## Examples

Section anchor. ^rst-152e0d3e762056a1

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_collision_defected-particles.png).
Deflected particles.

Here is a *Meta* object, using Instancing Vertices to a particle system emitting downwards,
and deflected by a mesh cube.

## Hints

Section anchor. ^rst-5ae55a1e8e3e1dba

- Make sure that the normals of the mesh surface are facing towards the particles/points
for correct deflection. Negative scales on the object can have a similar effect.
Make sure to recalculate the normals after applying the scale.
- Hair particles react directly to force fields,
so if you use a force field with a short range you do not need necessarily collision.
- Hair particles avoid their emitting mesh if you edit them in *Particle Edit Mode*.
So you can at least model the hair with collision.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/collision.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/collision.html)
