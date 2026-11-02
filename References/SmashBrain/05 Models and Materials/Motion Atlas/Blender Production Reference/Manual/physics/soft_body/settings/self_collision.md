---
title: "Self Collision"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/soft_body/settings/self_collision.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/soft_body/settings/self_collision.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/soft_body/settings/self_collision.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.SoftBodySettings.use_self_collision`. ^rst-d6cc692fa73d80c5

# Self Collision

Section anchor. ^rst-7d7e30b4449dd473

**UI reference**
:Panel:     **Physics → Soft Body → Self Collision**
**Note**
*Self-Collision* is working only if you have activated *Use Edges*.

When enabled, allows you to control how Blender will prevent the soft body from intersecting with itself.
Every vertex is surrounded with an elastic virtual ball.
Vertices may not penetrate the balls of other vertices.
If you want a good result you may have to adjust the size of these balls.
Normally it works pretty well with the default options.

Reference anchor: `bpy.types.SoftBodySettings.collision_type`. ^rst-db7d7fdd8a79a88c

**Calculation Type**
**:Manual:**
The *Ball Size* directly sets the ball size.
**:Average:**
The average length of all edges attached to the vertex is calculated and then multiplied
with the *Ball Size* setting. Works well with evenly distributed vertices.
**:Minimal/Maximal:**
The ball size is as large as the smallest/largest spring length of the vertex multiplied with the *Ball Size*.
**:Average Min Max:**
Size = ((Min + Max)/2) × *Ball Size*.

Reference anchor: `bpy.types.SoftBodySettings.ball_size`. ^rst-d5659ca611efe66d

**Ball Size**
Fraction of the length of attached edges.
The edge length is computed based on the chosen algorithm.
This setting is the factor that is multiplied by the spring length.
It is a spherical distance (radius) within which, if another vertex of the same mesh enters,
the vertex starts to deflect in order to avoid a self-collision.

Set this value to the fractional distance between vertices that you want them to have their own "space".
Too high of a value will include too many vertices at all times and slow down the calculation.
Too low of a level will let other vertices get too close and thus possibly intersect because
there will not be enough time to slow them down.

Reference anchor: `bpy.types.SoftBodySettings.ball_stiff`. ^rst-23d97052387821ba

**Stiffness**
How elastic that ball of personal space is.
A high stiffness means that the vertex reacts immediately to another vertex enters their space.

Reference anchor: `bpy.types.SoftBodySettings.ball_damp`. ^rst-a3516749ec5737d0

**Dampening**
How the vertex reacts.
A low value just slows down the vertex as it gets too close. A high value repulses it.

**Note**
Collisions with other objects are set in the (other) [Collision panel](../../collision.md).
To collide with another object they have to share at least one common layer.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/soft_body/settings/self_collision.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/soft_body/settings/self_collision.html)
