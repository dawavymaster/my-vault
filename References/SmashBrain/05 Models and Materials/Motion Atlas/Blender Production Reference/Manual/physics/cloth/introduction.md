---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/cloth/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/cloth/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/cloth/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Introduction

Section anchor. ^rst-f9f3ac60d58e51b9

Cloth simulation is one of the hardest aspects of computer graphics,
it is a deceptively simple real-world item that is taken for granted,
but it actually has very complex internal and environmental interactions.
Cloth is commonly modeled as a 2D mesh to simulate real world objects such as fabrics, flags, banners.
And yet cloth can also be used to model 3D objects such as teddy bears, pillows, balloons, or balls.

Cloth interacts with and is affected by other moving objects,
the wind and other forces, as well as a general aerodynamic model,
all of which is under your control.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_cloth_introduction_example1.jpg).
Cloth example.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_cloth_introduction_oncarved-wood.jpg).
Cloth on carved wooden men (made by motorsep).

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_cloth_introduction_example2.jpg).
Cloth example.

Once Cloth physics have been added to a mesh, a [Cloth Modifier](../../modeling/modifiers/physics/cloth.md)
will be added to the object's modifier stack. As a modifier then,
it can interact with other modifiers, such as *Armature* and *Smooth*. In these cases,
the ultimate shape of the mesh is computed in accordance with the order of the modifier stack.
For example, you should smooth the cloth *after* the modifier computes the shape of the cloth.

You can *Apply* the Cloth Modifier to freeze, or lock in,
the shape of the mesh at that frame, which removes the modifier. For example,
you can drape a flat cloth over a table, let the simulation run, and then apply the modifier.
In this sense, you are using the simulator to save yourself a lot of modeling time.

Results of the simulation are saved in a cache, so that the shape of the mesh,
once calculated for a frame in an animation, does not have to be recomputed again.
If changes to the simulation are made, you have full control over clearing the cache and re-running the simulation.
Running the simulation for the first time is fully automatic and no baking or separate step interrupts the workflow.

Computation of the shape of the cloth at every frame is automatic and done in the background;
thus you can continue working while the simulation is computed. However, it is CPU-intensive
and depending on the power of your PC and the complexity of the simulation,
the amount of CPU needed to compute the mesh varies, as does the lag you might notice.

**Note: Do Not Jump Ahead**
If you set up a cloth simulation but Blender has not computed the shapes for the duration of the simulation,
and if you jump ahead a lot of frames forward in your animation,
the cloth simulator may not be able to compute or show you an accurate mesh shape for that frame,
if it has not previously computed the shape for the previous frame(s).

## Workflow

Section anchor. ^rst-e2fec5c7e934929e

A general process for working with cloth is to:

1. Model the cloth object as a general starting shape.
1. Designate the object as a "cloth" in the *Physics* tab of the Properties.
1. Model other Collision objects that will interact with the cloth.
    Ensure the Collision modifier is last on the modifier stack, after any other mesh deforming modifiers.
1. Light the cloth and assign materials and textures, UV unwrapping if desired.
1. If desired, give the object particles, such as steam coming off the surface.
1. Run the simulation and adjust settings to obtain satisfactory results.
    The Timeline editors playback controls are great for this step.
1. Optionally age the mesh to some point in the simulation to obtain a new default starting shape.
1. Make minor edits to the mesh on a frame-by-frame basis to correct minor tears.

**Tip**
To avoid unstable simulation, make sure that the cloth object does not penetrate any of the Collision objects.

Reference anchor: `physics-cloth-introduction-springs`. ^rst-4fd56b335647f763

## Springs

Section anchor. ^rst-70feb0e4baac631d

Internally, cloth physics is simulated with virtual springs that connect the vertices of a mesh.
There are four types of springs that control how the cloth bends.
These four types are defined below and illustrated in the following image:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_cloth_introduction_springs.png).
> Figure option: :align: center
Illustration of cloth springs; tension springs (blue),
compression springs (red), shear springs (cyan),
and angular bending springs (green).

**Tension Springs**
Control the stiffness of the cloth.
**Compression Springs**
Control the amount of force required to collapse or compress the cloth.
**Shear Springs**
Like compression springs but it controls the angular deformation.
**Angular Bending Springs**
Control how resilient the cloth is to folding or crumpling.

All four of these spring types can be controlled independently in
the [Physical Properties](settings/physical_properties.md) panel. While these settings
control surface springs, optionally, internal springs can be used for 3D meshes
and behave similarly to [Soft Bodies](../soft_body/index.md).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/cloth/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/cloth/introduction.html)
