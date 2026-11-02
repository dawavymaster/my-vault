---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modifiers/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

**Source index terms:** Grease Pencil Modifiers
**Source index terms:** Modifiers; Grease Pencil Modifiers
# Introduction

Section anchor. ^rst-47ce73d5d77298bc

**UI reference**
:Panel:     **Properties → Modifiers**
Grease Pencil has their own set of modifiers.
Modifiers are automatic operations that affect an object in a non-destructive way.
With modifiers, you can perform many effects automatically that would otherwise be
too tedious to do manually and without affecting the base geometry of your object.

With [Geometry Nodes](../../modeling/geometry_nodes/index.md), it is possible to create custom Grease Pencil modifiers.

They work by changing how an object is displayed and rendered, but not the geometry which you can edit directly.
You can add several modifiers to a single object forming the modifier stack
and [Apply](introduction.md#^rst-13a68bd302636a69) a modifier if you wish to make its changes permanent.

There are four types of modifiers for Grease Pencil:

**Edit**
These are tools similar to the Deform ones (see below), however, they usually do not directly
affect the geometry of the object, but some other data, such as vertex groups.
**Generate**
The *Generate* group of modifiers includes constructive tools that either change
the general appearance of or automatically add new geometry to an object.
**Deform**
The *Deform* group of modifiers only changes the shape of an object without adding new geometry,
**Color**
The *Color* group of modifiers change the object color output.

## Interface

Section anchor. ^rst-c853fdad3abbc95a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_introduction_interface.png).
Panel layout (Thickness modifier as an example).

Each modifier's interface shares the same basic components like modifiers for meshes.

See [Modifiers Interface](../../modeling/modifiers/introduction.md#^rst-7dd947c1c6956085) for more information.

Reference anchor: `grease-pencil_modifiers_apply`. ^rst-13a68bd302636a69

### Applying Modifiers

Section anchor. ^rst-3a1b158ae46d14ff

Applying a modifier makes the effects of the modifier "real";
converts the strokes to match the applied modifier's results, and deletes the modifier.

When applying a modifier to an object that shares Object Data between multiple objects,
the object must first be made a [Single User](../../files/data_blocks.md#^rst-7432b099247326f6)
which can be performed by confirming the pop-up message.

**Warning**
Applying a modifier that is not first in the stack will ignore the stack order
(it will be applied as if it was the first one), and may produce undesired results.

**UI reference**
:Panel:     **Properties → Modifiers → Modifier Header → Specials**
**Apply (Active Keyframe) **Ctrl-A****
Applies the modifier for the current keyframe.
**Apply (All Keyframes)**
Applies the modifier for all keyframes.

**Note**
With [Geometry Nodes](../../modeling/index.md) it is possible to add new layers to the geometry.
When applying, this will create a single keyframe on the first frame of evaluation.
Layers with duplicated names in evaluated geometry will be deduplicated.

It is also possible to have layers with empty names.
When applying these get renamed to `Layer` (and `Layer.001` etc.
when such a layer already exists in the original geometry).

Reference anchor: `grease-pencil-modifier-influence-filters`. ^rst-97a8e21366dc8e0b

### Influence Filters

Section anchor. ^rst-1e46c6bb1f40fb38

Most Grease Pencil modifiers share a set of options that control where the modifier is applied.
These filters restrict the modifier's effect to specific layers, materials, or geometry components.

For each filter, you can invert the selection by clicking
the [icon omitted: arrow_leftright] (Invert) icon next to the control.

**Layer / Group**
Restricts the effect to points or strokes of the specified [layer](../properties/layers.md).
Alternatively, to filter by layer groups, click the [icon omitted: greasepencil_layer_group] icon.

**Layer Pass**
Restricts the effect to points or strokes in layers with a matching
[Pass Index](../properties/layers.md#^rst-775953f4d045dc08).

**Material**
Restricts the effect to points or strokes using the specified material.

**Material Pass**
Restricts the effect to points or strokes whose material has a matching
[Pass Index](../materials/properties.md#^rst-dcae39143a242971).

**Vertex Group**
Restricts the effect to points or strokes assigned to a specific vertex group.

**Custom Curve**
When enabled, applies a custom falloff curve to control how the modifier's influence varies
along each stroke from start to end.

**Note**
The availability of each filter depends on the specific modifier.
Not all modifiers support all filters.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modifiers/introduction.html)
