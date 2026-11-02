---
title: "Vertex Weight Proximity Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modifiers/edit/weight_proximity.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/edit/weight_proximity.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/edit/weight_proximity.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Grease Pencil Modifiers; Vertex Weight Proximity Modifier
Reference anchor: `bpy.types.GreasePencilWeightProximityModifier`. ^rst-34ba77328313b4b4

# Vertex Weight Proximity Modifier

Section anchor. ^rst-8bf87be632ac5769

This modifier sets the weights of the given vertex group,
based on the distance between the object (or its vertices),
and another target object (or its geometry).

**Warning**
This modifier does implicit clamping of weight values in the standard (0.0 to 1.0) range.
All values below 0.0 will be set to 0.0, and all values above 1.0 will be set to 1.0.

**See also**
This documentation refers to the Vertex Weight Proximity Modifier specific to the Grease Pencil object.
For uses with other object types refer to the general [Vertex Weight Proximity Modifier](../../../modeling/modifiers/modify/weight_proximity.md).

## Options

Section anchor. ^rst-413baf9edf874905

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_modify_weight-proximity_panel.png).
> Figure option: :align: right
> Figure option: :width: 300px
The Vertex Weight Proximity modifier panel.

**Vertex Group**
The vertex group to affect.

**[icon omitted: arrow_leftright] Invert**
Inverts the influence of the selected vertex group. The setting reverses the weight values of the group.

**Target Object**
The object from which to compute distances.

**Lowest**
Distance mapping to 0.0 weight.
**Highest**
Distance mapping to 1.0 weight.

**Minimum**
Minimum value for vertex weight.

**Multiply Weights**
Multiply the calculated weights with the existing values in the vertex group.

### Influence

Section anchor. ^rst-87769d147f9d7221

See [grease-pencil-modifier-influence-filters](../introduction.md#^rst-97a8e21366dc8e0b).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/edit/weight_proximity.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modifiers/edit/weight_proximity.html)
