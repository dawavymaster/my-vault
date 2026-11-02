---
title: "Collisions"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/cloth/settings/collisions.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/cloth/settings/collisions.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/cloth/settings/collisions.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ClothCollisionSettings`. ^rst-c233563521a592c6

# Collisions

Section anchor. ^rst-6095e8ac64d8c9fa

**UI reference**
:Panel:     **Physics → Cloth → Collision**
In most cases, a piece of cloth does not just hang there in 3D space,
it collides with other objects in the environment. To ensure proper simulation,
there are several items that have to be set up and working together:

- The *Cloth* object must be told to participate in collisions.
- Optionally (but recommended) tell the cloth to collide with itself.
- Other objects must be visible to the *Cloth* object *via* shared layers.
- The other objects must be mesh objects.
- The other objects may move or be themselves deformed by other objects (like an armature or shape key).
- The other mesh objects must be told to deflect the cloth object.
- The blend-file must be saved in a directory so that simulation results can be saved.
- You then *Bake* the simulation. The simulator computes the shape of the cloth for a frame range.
- You can then edit the simulation results, or make adjustments to the cloth mesh, at specific frames.
- You can make adjustments to the environment or deforming objects,
and then re-run the cloth simulation from the current frame forward.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_cloth_settings_collisions_panel.png).
Cloth Collisions panel.

Reference anchor: `bpy.types.ClothCollisionSettings.collision_quality`. ^rst-c993645001c4242e

**Quality**
A general setting for how fine and good a simulation you wish.
Higher numbers take more time but ensure less tears and penetrations through the cloth.

Reference anchor: `bpy.types.ClothCollisionSettings.use_collision`. ^rst-27a0b4a7ca60011f

## Object Collisions

Section anchor. ^rst-a1f3a36088943d18

If the cloth object needs to be deflected by some other object. To deflect a cloth,
the object must be enabled as an object that collides with the cloth object.
To enable objects to collide with cloth objects enable
[collision physics](../../collision.md#^rst-f171b242cde529dd)
for the collider object (not on the cloth object).

**Note**
If your colliding object is not a mesh object, such as a NURBS surface, or a text object,
you must convert it to a mesh object using [object-convert-to](../../../scene_layout/object/editing/convert.md#^rst-c6dd79acbfcca6d8).

Reference anchor: `bpy.types.ClothCollisionSettings.distance_min`. ^rst-2167c04b620b0433

**Distance**
The distance another object must get to the cloth for
the simulation to repel the cloth out of the way.
Smaller values might give errors but gives some speed-up while
larger will give unrealistic results if too large and can be slow.
It is best to find a good in between value.

Reference anchor: `bpy.types.ClothCollisionSettings.impulse_clamp`. ^rst-303f4a42d3ae6e12

**Impulse Clamping**
Prevents explosions in tight and complicated collision situations
by restricting the amount of movement after a collision.

Reference anchor: `bpy.types.ClothCollisionSettings.vertex_group_object_collisions`. ^rst-f0aeff26b14af1fc

**Vertex Group**
Faces that have all vertices assigned to this
[Vertex Group](../../../modeling/meshes/properties/vertex_groups/index.md) are excluded from collision with objects.

Reference anchor: `bpy.types.ClothCollisionSettings.collection`. ^rst-b362a3a7260a0a94

**Collision Collection**
Only objects that are a part of this [Collection](../../../scene_layout/collections/index.md)
can collide with the cloth. Note that these objects must also have Collision physics enabled.

Reference anchor: `bpy.types.ClothCollisionSettings.use_self_collision`. ^rst-6e817ef1baf9f8f0

## Self-Collisions

Section anchor. ^rst-156a5ca5cd1189ab

Real cloth cannot penetrate itself, so you normally want the cloth to self-collide.
Enable this to tell the cloth object that it should not penetrate itself.
This adds to the simulation's compute time, but provides more realistic results.

**Tip**
A flag, viewed from a distance does not need this enabled,
but a close-up of a cape or blouse on a character should have this enabled.

Reference anchor: `bpy.types.ClothCollisionSettings.self_friction`. ^rst-8e41d64ad0ff5ae3

**Friction**
A coefficient for how slippery the cloth is when it collides with itself.
For example, silk has a lower coefficient of friction than cotton.

Reference anchor: `bpy.types.ClothCollisionSettings.self_distance_min`. ^rst-72aa0346e6fccb54

**Distance**
As cloth at this distance begins to repel away from itself.
Smaller values might give errors but gives some speed-up while
larger will give unrealistic results if too large and can be slow.
It is best to find a good in between value.

Reference anchor: `bpy.types.ClothCollisionSettings.self_impulse_clamp`. ^rst-d12bbf3aeec5ad0f

**Impulse Clamping**
Prevents explosions in tight and complicated collision situations
by restricting the amount of movement after a collision.

Reference anchor: `bpy.types.ClothCollisionSettings.vertex_group_self_collisions`. ^rst-f71d207dea04da7c

**Vertex Group**
Faces that have all vertices assigned to this
[Vertex Group](../../../modeling/meshes/properties/vertex_groups/index.md) are excluded from self-collision.

**See also**
Example blend-file:
[Cloth self-collisions ](https://archive.blender.org/wiki/2015/index.php/File:Cloth-regression-selfcollisions.blend).

### Troubleshooting

Section anchor. ^rst-28545277b7c61a01

If you encounter some problems with collision detection, there are a few ways to fix them:

- The fastest solution is to increase the *Distance* for Object/Self Collisions.
This will be the fastest way to fix the clipping; however, it will be less accurate and will not look as good.
Using this method tends to make it look like the cloth is resting on air, and gives it a very rounded look.
- A second method is to increase the *Quality* (in the *Cloth* panel).
This results in smaller steps for the simulator and
therefore to a higher probability that fast-moving collisions get caught.
You can also increase the Collisions *Quality* to perform more iterations to get collisions solved.
- If none of the methods help, you can easily edit the cached/baked result in *Edit Mode* afterwards.
- If the Cloth is torn by the deforming mesh; increase the stiffness settings.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/cloth/settings/collisions.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/cloth/settings/collisions.html)
