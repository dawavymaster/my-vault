---
title: "Armature Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/deform/armature.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/armature.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/armature.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Armature Modifier
Reference anchor: `bpy.types.ArmatureModifier`. ^rst-2a426eeac77ea313

# Armature Modifier

Section anchor. ^rst-53d9cd6ecbb07190

The *Armature* modifier is used for building skeletal systems (rigs) for animating
the poses of characters and anything else which needs to be posed.

By adding an armature system to an object,
that object can be deformed accurately so that geometry does not have to be animated by hand.

**See also**
For more details on armatures usage, see the [armature section](../../../animation/armatures/index.md).

## Options

Section anchor. ^rst-4d27da80ca83ab36

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_armature_panel.png).
> Figure option: :align: right
> Figure option: :width: 300px
The Armature modifier.

**Object**
The name of the armature object used by this modifier.

**Vertex Group**
A vertex group of the object, whose weights will be used to determine the influence of this
modifier's results when mixing it with the results from other *Armature* ones.

Only meaningful when having at least two of these modifiers on the same object,
with *Multi Modifier* activated.

**[icon omitted: arrow_leftright] Invert**
Inverts the influence set by the vertex group defined in previous setting
(i.e. reverses the weight values of this group).

**Preserve Volume**
Use quaternions for preserving volume of object during deformation. It can be better in many situations.

Without it, rotations at joints tend to scale down the neighboring geometry,
up to nearly zero at 180 degrees from rest position.
With it, the geometry is no longer scaled down, but there is a "gap",
a discontinuity when reaching 180 degrees from rest position.

**Table: Example of *Preserve Volume* effects. — structured rows**
**Row 1**
**Column 1:**
Note that the icosphere is deformed using the envelopes weights.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_armature_preserve-volume-1.png).
> Figure option: :width: 200px
Initial state.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_armature_preserve-volume-2.png).
> Figure option: :width: 200px
100° rotation, *Preserve Volume* disabled.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_armature_preserve-volume-3.png).
> Figure option: :width: 200px
180° rotation, *Preserve Volume* disabled.

**Row 3**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_armature_preserve-volume-4.png).
> Figure option: :width: 200px
100° rotation, *Preserve Volume* enabled.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_armature_preserve-volume-5.png).
> Figure option: :width: 200px
179.9° rotation, *Preserve Volume* enabled.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_armature_preserve-volume-6.png).
> Figure option: :width: 200px
180.1° rotation, *Preserve Volume* enabled.

**Multi Modifier**
Use the same data as a previous modifier (usually also an *Armature* one) as input.
This allows you to use several armatures to deform the same object, all based on the "non-deformed" data
(i.e. this avoids having the second *Armature* modifier deform the result of the first one...).

The results of the *Armature* modifiers are then mixed together, using the weights of
the *Vertex Group* as "mixing guides".

**Tip**
*Armature* modifiers can quickly be added to objects by [parenting](../../../scene_layout/object/editing/parent.md#^rst-a17d26a430bc3fb8)
them to an armature.

**Bind to**
Methods to bind the armature to the mesh.

**Vertex Groups**
Meshes and lattices only. When enabled, bones of a given name will deform vertices which belong to
[vertex groups](../../meshes/properties/vertex_groups/index.md) of the same name.
E.g. a bone named "forearm", will only affect the vertices in the "forearm" vertex group.

The influence of one bone on a given vertex is controlled by the weight of this vertex in the relevant group.
A much more precise method than *Bone Envelopes*, but also generally longer to set up.

**Bone Envelopes**
When enabled, bones will deform vertices or control points near them,
defined by each bone's envelope radius and distance.
This lets [bone envelopes](../../../animation/armatures/bones/properties/deform.md#^rst-3fc9ff6d00e7412d) control the deformation
(i.e. bones deform vertices in their neighborhood).

**Table: Example of skinning methods. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_armature_vertex-groups-skinning-1.png).
> Figure option: :width: 320px
The weights of the "arm" vertex group.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_armature_vertex-groups-skinning-2.png).
> Figure option: :width: 320px
The weights of the "forearm" vertex group.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_armature_vertex-groups-skinning-3.png).
> Figure option: :width: 320px
The result when posing the armature.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_armature_vertex-groups-skinning-4.png).
> Figure option: :width: 320px
The same pose, but using envelopes method rather that vertex groups.

**Tip**
When envelopes are disabled, Blender uses the set of existing vertex group names to
determine which bones are actually necessary to evaluate the modifier.
Removing empty vertex groups helps to reduce dependencies, and can be essential
if the mesh is used during evaluation of other bones in the same armature,
e.g. as the target of a [Shrinkwrap](../../../animation/constraints/relationship/shrinkwrap.md) constraint.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/armature.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/deform/armature.html)
