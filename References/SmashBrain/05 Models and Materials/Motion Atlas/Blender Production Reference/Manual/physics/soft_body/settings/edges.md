---
title: "Edges"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/soft_body/settings/edges.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/soft_body/settings/edges.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/soft_body/settings/edges.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.SoftBodySettings.use_edges`. ^rst-674735d22a72438c

# Edges

Section anchor. ^rst-040d82c3423aaf76

**UI reference**
:Panel:     **Physics → Soft Body → Edges**
Allow the edges in a mesh object to act like springs.
See [interior forces](../forces/interior.md).

Reference anchor: `bpy.types.SoftBodySettings.vertex_group_spring`. ^rst-f810886510f459e7

**Springs**
Use a specified vertex group for spring strength values.

Reference anchor: `bpy.types.SoftBodySettings.pull`. ^rst-387a2c228a4686ae

**Pull**
The spring stiffness for edges (how much the edges are allowed to stretch).
A low value means very weak springs (a very elastic material),
a high value is a strong spring (a stiffer material) that resists being pulled apart.

A value of 0.5 is latex, 0.9 is like a sweater, 0.999 is a highly-starched napkin or leather.
The soft body simulation tends to get unstable if you use a value of 0.999,
so you should lower this value a bit if that happens.

Reference anchor: `bpy.types.SoftBodySettings.push`. ^rst-c77a9f0d4d1c5506

**Push**
How much the soft body resists being scrunched together, like a compression spring.
Low values for fabric, high values for inflated objects and stiff material.

Reference anchor: `bpy.types.SoftBodySettings.damping`. ^rst-c7b93f04f998f7e5

**Damp**
The friction for edge springs. High values (max of 50) dampen the *Push*/*Pull* effect and calm down the cloth.

Reference anchor: `bpy.types.SoftBodySettings.plastic`. ^rst-150a2054344a47e1

**Plasticity**
Permanent deformation of the object after a collision.
The vertices take a new position without applying the modifier.

Reference anchor: `bpy.types.SoftBodySettings.bend`. ^rst-08afbf6376b5384b

**Bending**
This option creates virtual connections between a vertex and the vertices connected to its neighbors.
This includes diagonal edges. Damping also applies to these connections.

Reference anchor: `bpy.types.SoftBodySettings.spring_length`. ^rst-1f1461c46e3665b4

**Length**
The edges can shrink or be blown up. This value is given in percent,
0 disables this function. 100% means no change, the body keeps 100% of its size.

Reference anchor: `bpy.types.SoftBodySettings.use_edge_collision`. ^rst-08274ffff3860cdd

Reference anchor: `bpy.types.SoftBodySettings.use_face_collision`. ^rst-7608b81676e179de

**Collision**
**Edge**
Checks for edges of the soft body mesh colliding.
**Face**
Checks for any portion of the face of the soft body mesh colliding (which is computationally intensive).
While *Face* enabled can solve collision errors, there does not seem to be any dampening settings for it.
So parts of the soft body object near a collision mesh tend to "jitter" as they bounce off and fall back,
even when there is no motion of any meshes. Edge collision has dampening, so that can be controlled,
but Deflection dampening value on a collision object does not seem to affect the face collision.

Reference anchor: `physics-softbody-settings-aerodynamics`. ^rst-0dd17325e1515831

## Aerodynamics

Section anchor. ^rst-0a2cff556aafb96a

Force from surrounding media.
See [exterior forces](../forces/exterior.md#^rst-851ba12e9a210d53) for details.

Reference anchor: `bpy.types.SoftBodySettings.aerodynamics_type`. ^rst-f1ad2af8ad7fc7b0

**Type**
**:Simple:**
Edges receive a drag force from the surrounding media.
**:Lift Force:**
Edges receive a lift force when passing through the surrounding media.

Reference anchor: `bpy.types.SoftBodySettings.aero`. ^rst-dcf496eefff0dbd3

**Factor**
How much aerodynamic force to use. Try a value of 30 at first.

Reference anchor: `bpy.types.SoftBodySettings.use_stiff_quads`. ^rst-c10fd51f9b306750

## Stiffness

Section anchor. ^rst-b26c47fcacf279b1

For quad faces, the diagonal edges are used as springs.
This stops quad faces to collapse completely on collisions (what they would do otherwise).

Reference anchor: `bpy.types.SoftBodySettings.shear`. ^rst-1851fe7ed801c019

**Shear**
Stiffness of the virtual springs created for quad faces.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/soft_body/settings/edges.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/soft_body/settings/edges.html)
