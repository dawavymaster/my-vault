---
title: "Deform"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/bones/properties/deform.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/properties/deform.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/properties/deform.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.types.Bone.use_deform`. ^rst-8df603687ef705e5

Reference anchor: `bpy.types.EditBone.use_deform`. ^rst-59714d7048da5a0f

# Deform

Section anchor. ^rst-b8f4eaf6deab42ae

**UI reference**
:Mode:      All Modes
:Panel:     **Bone → Deform**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_properties_deform_panel.png).
The Deform panel.

In this panel you can set deformation options for each bone.

Toggling the checkbox in the panel header off,
prevents the bone from deforming the geometry at all,
overriding any weights that it might have been assigned before; it mutes its influence.

It also excludes the active bone in the automatic weight calculation when the mesh is
parented to the armature using the *Armature Deform* tool with the *With Automatic Weights* option.

Reference anchor: `armature-bones-envelope`. ^rst-3fc9ff6d00e7412d

## Envelope

Section anchor. ^rst-11d02057bc8ca371

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_structure_envelope-edit-mode.png).
> Figure option: :align: right
> Figure option: :figwidth: 180px
Bone influence areas for envelopes method.

Envelopes is the most general skinning method. It works with all available object types for
skinning (meshes, lattices, curves, surfaces and texts).
It is based on proximity between bones and their geometry,
each bone having two different areas of influence,
shown in the *Envelope* visualization:

- The inside area, materialized by the "solid" part of the bone, and controlled by both root and tip radius.
- The outside area, materialized by the lighter part around the bone,
and controlled by the *Distance* setting.

> Source layout/condition: `container lead`. Content below is preserved without Sphinx layout/conditional evaluation.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/properties/deform.rst#L50).

**See also**
The [editing pages](../editing/transform.md) for how to edit these properties.

Reference anchor: `bpy.types.Bone.envelope_distance`. ^rst-c73cad9d42a1b143

**Envelope Distance**
The Distance defines a volume which is the range within which the bone
has an influence on vertices of the deformed object.
The geometry is less and less affected by the bone as it goes away by following a quadratic decay.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_properties_deform_envelope-distance.png).
Single bone with various envelope sizes.

Reference anchor: `bpy.types.Bone.envelope_weight`. ^rst-8d0d4af09cb0c9d9

**Envelope Weight**
A bone property, that controls the global influence of the bone over the deformed object,
when using the envelopes method.

It is only useful for the parts of geometry that are "shared",
influenced by more than one bone (generally, at the joints...) -- a bone with a high weight will
have more influence on the result than one with a low weight...
Note that when set to 0.0, it has the same effect as disabling the *Deform* option.

Reference anchor: `bpy.types.Bone.use_envelope_multiply`. ^rst-e855dcc34056b714

**Envelope Multiply**
This option controls how the two deforming methods interact, when they are both enabled.
By default, when they are both active, all vertices belonging to at least one vertex group are only deformed
through the vertex groups method. The other "orphan" vertices being handled by the envelopes one.
When you enable this option, the "deformation influence" that this bone would have on a vertex
(based from its envelope settings) is multiplied with this vertex's weight in the corresponding vertex group.
In other words, the vertex groups method is further "weighted" by the envelopes method.

Reference anchor: `bpy.types.Bone.head_radius`. ^rst-3efd04baf5a3633f

Reference anchor: `bpy.types.Bone.tail_radius`. ^rst-f76023bb46aa7193

**Radius Head, Tail**
Set the radius for the head and the tail of envelope bones.
Inside this volume, the geometry if fully affected by the bone.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_properties_deform_envelope-radius.png).
Three Armature Bones all using Envelope Weight.

The 1st with a default radius value, the two others with differing Tail and Head radius values.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/properties/deform.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/bones/properties/deform.html)
