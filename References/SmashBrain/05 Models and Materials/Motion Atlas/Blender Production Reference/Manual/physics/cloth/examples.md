---
title: "Examples"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/cloth/examples.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/cloth/examples.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/cloth/examples.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Examples

Section anchor. ^rst-59baef454428d768

To start with cloth, the first thing you need, of course, is some fabric. So,
let us delete the default cube and add a plane. In order to get some good floppy and flexible fabric,
you will need to subdivide it several times, about eight is a good number.
So **Tab** into *Edit Mode* and subdivide the mesh a couple of times.

Now, we will make this cloth by going to the Physics tab.
Scroll down until you see the *Cloth* panel, and press the *Cloth* button.
Now, a lot of settings will appear, most of which we will ignore for now.

That is all you need to do to set your cloth up for animating,
but if you playback the animation, the drop of your newly created fabric will be quite unspectacular.
That is what we will cover in the next two sections about pinning and colliding.

## Using Simulation to Shape/Sculpt a Mesh

Section anchor. ^rst-73464ddc5b896d41

You can *Apply* the Cloth Modifier at any point to freeze the mesh in
position at that frame. You can then re-enable the cloth,
setting the start and end frames from which to run the simulation forward.

Another example of aging is a flag.
Define the flag as a simple grid shape and pin the edge against the flagpole.
Simulate for 50 frames or so, and the flag will drop to its "rest" position.
Apply the *Cloth* Modifier.
If you want the flag to flap or otherwise move in the scene,
re-enable it for the frame range when it is in camera view.

## Smoothing of Cloth

Section anchor. ^rst-1032d1f76614f017

Now, if you followed this from the previous section, your cloth is probably looking a little blocky.
In order to make it look nice and smooth like the picture you need to apply
a Smooth and/or Subdivision Surface Modifier in the *Modifiers* tab.
Then, in the Toolbar, find the *Edit* panel and Press *Smooth*.

## Cloth on Armature

Section anchor. ^rst-1d1305a3807d8120

Clothing can be simulated and pinned to an armature.
For example, a character could have a baggy tunic pinned to the character's waist with a belt.

The typical workflow for pinning:

1. Set the armature to its bind pose.
1. Model clothing that encloses but does not penetrate the character's mesh.
1. Parent the clothing objects to the armature. The armature will now have several child meshes bound to it.
1. Create a new vertex group on each cloth object for its pinned vertices.
1. Add vertices to be pinned to this vertex group and give these vertices nonzero weights
    (you probably want weight = 1).
    For example the belt area of the tunic would be in the vertex group and have weight one.
1. Designate the clothing objects as "cloth" in the Physics tab of the Properties.
    Make sure the Cloth Modifier is below the Armature Modifier in the modifier stack.
1. In the cloth Shape panel select the vertex group.
1. Add [collision physics](../collision.md) to the character's mesh.
1. The clothing is now ready; non-pinned vertices will be under control of the Cloth modifier.
    Pinned vertices will be under control of the Armature modifier.

**Note**
When animating or posing the character you must begin from the bind pose.
Move the character to its initial pose over several frames so the physics engine can simulate the clothing moving.
Very fast movements and teleport jumps can break the physics simulation.

[Regression blend-file ](https://archive.blender.org/wiki/2015/index.php/File:Cloth-regression-armature.blend).

## Cloth with Animated Vertex Groups

Section anchor. ^rst-24ab0a500aea2e60

Cloth with animated pinned vertices:
[Regression blend-file ](https://archive.blender.org/wiki/2015/index.php/File:Cloth_anim_vertex.blend).
Unsupported: Starting with a goal of 0 and increasing it,
but still having the vertex not pinned will **not** work (e.g. from goal = 0 to goal = 0.5).

## Cloth with Dynamic Paint

Section anchor. ^rst-7ab5f275001dd833

Cloth with Dynamic Paint using animated vertex groups:
[Regression blend-file ](https://archive.blender.org/wiki/2015/index.php/File:Cloth_dynamic_paint.blend).
Unsupported: Starting with a goal of 0 and increasing it, but still having the vertex not pinned will **not** work
(e.g. from goal = 0 to goal = 0.5) because the necessary "goal springs" cannot be generated on-the-fly.

## Using Cloth for Soft Bodies

Section anchor. ^rst-3726c793a023a3cf

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_cloth_examples_softbody1.jpg).
> Figure option: :width: 200px
Using cloth for soft bodies.

Cloth can also be used to simulate soft bodies.
It is for sure not its main purpose but it works nonetheless.
The example image uses standard *Rubber* material, no fancy settings,
just **Alt-A**.

Blend-file for the example image:
[Using Cloth for soft bodies ](https://archive.blender.org/wiki/2015/index.php/File:Cloth-sb1.blend).

## Cloth with Wind

Section anchor. ^rst-3e214d6b101f777e

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_cloth_examples_flag2.jpg).
> Figure option: :width: 200px
Flag with wind applied.

Regression blend-file for Cloth with wind and self-collisions (also the blend for the image above):
[Cloth flag with wind and self-collisions ](https://archive.blender.org/wiki/2015/index.php/File:Cloth-flag2.blend).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/cloth/examples.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/cloth/examples.html)
