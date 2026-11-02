---
title: "Armature Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modifiers/deform/armature.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/deform/armature.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/deform/armature.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Grease Pencil Modifiers; Armature Modifier
Reference anchor: `bpy.types.GreasePencilArmatureModifier`. ^rst-e620dc03eecf07da

# Armature Modifier

Section anchor. ^rst-53d9cd6ecbb07190

The *Armature* Modifier is used for building skeletal systems for animating
the poses of characters and anything else which needs to be posed.

By adding an armature to an object,
this object can be deformed accurately so that geometry does not have to be animated by hand.

**See also**
For more details on armatures usage, see the [armature section](../../../animation/armatures/index.md).

**See also**
This documentation refers to the Armature Modifier specific to the Grease Pencil object.
For uses with other object types refer to the general [Armature Modifier](../../../modeling/modifiers/deform/armature.md).

## Options

Section anchor. ^rst-37dbefecc55f34b2

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_deform_armature_panel.png).
> Figure option: :align: right
The Armature modifier.

**Object**
The name of the armature object used by this modifier.

**Vertex Group**
The name of a vertex group of the object, the weights of which will be used to determine the influence of this
Armature Modifier's result when mixing it with the results from other *Armature* ones.

Only meaningful when having at least two of these modifiers on the same object,
with *Multi Modifier* activated.

**[icon omitted: arrow_leftright] Invert**
Inverts the influence set by the vertex group defined in previous setting
(i.e. reverses the weight values of this group).

**Bind to**
**Vertex Groups**
When enabled, bones of a given name will deform points which belong to
[vertex groups](../../../modeling/meshes/properties/vertex_groups/index.md) of the same name.
E.g. a bone named "forearm", will only affect the points in the "forearm" vertex group.

The influence of one bone on a given point is controlled by the weight of this point in the relevant group.
A much more precise method than *Bone Envelopes*, but also generally longer to set up.
**Bone Envelopes**
When enabled, bones will deform points or control points near them,
defined by each bone's envelope radius and distance.
Enable/Disable bone [envelopes](../../../animation/armatures/bones/properties/deform.md#^rst-3fc9ff6d00e7412d) defining the deformation
(i.e. bones deform points in their neighborhood).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/deform/armature.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modifiers/deform/armature.html)
