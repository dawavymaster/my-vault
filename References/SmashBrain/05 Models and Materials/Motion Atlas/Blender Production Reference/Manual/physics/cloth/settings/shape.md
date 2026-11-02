---
title: "Shape"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/cloth/settings/shape.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/cloth/settings/shape.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/cloth/settings/shape.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Shape

Section anchor. ^rst-abf1505ec3ceef9b

**UI reference**
:Panel:     **Physics → Cloth → Shape**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_cloth_settings_shape_pinning.png).
Cloth Shape.

Reference anchor: `bpy.types.ClothSettings.vertex_group_mass`. ^rst-d5db8390ce015f55

**Pin Group**
Vertex group to use for pinning.

The shape of the cloth can be controlled by pinning cloth to
a [Vertex Group](../../../modeling/meshes/properties/vertex_groups/index.md).
There are several ways of doing this including
[Weight Painting](../../../sculpt_paint/weight_paint/index.md) areas you want to pin.
The weight of each vertex in the group controls how strongly it is pinned.

Reference anchor: `bpy.types.ClothSettings.pin_stiffness`. ^rst-bd86d4bff93bc08c

**Stiffness**
Target position stiffness.

Reference anchor: `bpy.types.ClothSettings.use_sewing_springs`. ^rst-9fd8a1ebe6d8d8a2

**Sewing**
Another method of restraining cloth similar to pinning is sewing springs.
Sewing springs are virtual springs that pull vertices in one part of
a cloth mesh toward vertices in another part of the cloth mesh.
This is different from pinning which binds vertices of the cloth mesh in place or to another object.
A clasp on a cloak could be created with a sewing spring.
The spring could pull two corners of a cloak about a character's neck.
This could result in a more realistic simulation than pinning the cloak to
the character's neck since the cloak would be free to slide about the character's neck and shoulders.

Sewing springs are created by adding extra edges to a cloth mesh that are not included in any faces.
They should connect vertices in the mesh that should be pulled together.
For example the corners of a cloak.

Reference anchor: `bpy.types.ClothSettings.sewing_force_max`. ^rst-4a10ae5fd07b96c0

**Max Sewing Force**
Maximum force that can be applied by sewing springs. Zero means unbounded, but it is not
recommended to leave the field at zero in most cases, as it can cause instability due to
extreme forces in the initial frames where the ends of the sewing springs are far apart.

Reference anchor: `bpy.types.ClothSettings.shrink_min`. ^rst-12405fc7647a7b8f

**Shrinking Factor**
Factor by which to shrink the cloth, specifying a negative value controls the amount for the cloth to grow.

Reference anchor: `bpy.types.ClothSettings.use_dynamic_mesh`. ^rst-c2fbc4b21b0da8e0

**Dynamic Mesh**
Allows animating the rest shape of cloth using shape keys or
modifiers (e.g. an Armature modifier or any deformation modifier) placed above the Cloth modifier.
When it is enabled, the rest shape is recalculated every frame, allowing unpinned
cloth to squash and stretch following the character with the help of shape keys or modifiers, but
otherwise move freely under control of the physics simulation.

Normally cloth uses the state of the object in the first frame to compute
the natural rest shape of the cloth, and keeps that constant throughout the simulation.
This is reasonable for fully realistic scenes, but does not quite work for clothing
on cartoon style characters that use a lot of squash and stretch.

Reference anchor: `bpy.types.ClothSettings.rest_shape_key`. ^rst-979407ab2f69183b

**Rest Shape Key**
Allows starting the cloth simulation using a specific
[Shape Key](../../../animation/shape_keys/index.md) as the rest state,
instead of the shape that results from evaluating shape keys and preceding modifiers
in the regular way. This option is mutually exclusive with *Dynamic Mesh*.

This can be used to start the simulation with the cloth in a pre-draped state without
applying that shape as a plastic deformation that relaxes all springs as a side effect.

This property is only visible if the mesh has shape keys.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/cloth/settings/shape.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/cloth/settings/shape.html)
