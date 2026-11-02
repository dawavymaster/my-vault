---
title: "Switch Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/switch.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/switch.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/switch.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Switch
Reference anchor: `bpy.types.GeometryNodeSwitch`. ^rst-b739f6428b1226ce

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/switch.rst#L3).

# Switch Node

Section anchor. ^rst-66d47936b2c8578f

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSwitch.webp).
> Figure option: :align: right
> Figure option: :alt: Switch Node.
The *Switch* node outputs one of two inputs depending on a condition.

When the inputs are regular values, only the input that is passed through
the node is evaluated. This means the unused input is not computed.

**Note**
For Geometry Nodes:

When the inputs are [Fields](../fields.md), both inputs may be evaluated
before the switch is applied. The switch then selects which result is used
for each element. Because of this, the node should not be relied on to avoid
evaluating expensive field inputs.

**See also**
The [Menu Switch Node](menu_switch.md) and [Index Switch Node](index_switch.md)
can be used to switch between an arbitrary amount of inputs.

## Inputs

Section anchor. ^rst-ebb1e8a2fd9c394e

**Switch**
Determines which of the two inputs below will be passed through.

**False**
Is passed through when the switch is set to false.

**True**
Is passed through when the switch is set to true.

## Properties

Section anchor. ^rst-92d55eba732acce3

**Type**
Determines the type of the data that is handled by the node.

## Outputs

Section anchor. ^rst-4f41163255e554de

**Output**
One of the two inputs without any modifications.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/switch.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/switch.html)
