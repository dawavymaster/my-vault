---
title: "Field Average Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/field/field_average.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/field/field_average.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/field/field_average.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Field Average
Reference anchor: `bpy.types.GeometryNodeFieldAverage`. ^rst-8a8cee20e25856ff

# Field Average Node

Section anchor. ^rst-12f31af7b4fbd409

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeFieldAverage.webp).
> Figure option: :align: right
> Figure option: :alt: Field Average Node.
The *Field Average* calculates the mean and median of a given field.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Value**
The values the mean and median will be calculated from.

**Group ID**
An index used to group values together for multiple separate averages.
This can be thought of as a choice of the "bin" in which to place each value.
This input has no effect when it is only a single value.

## Properties

Section anchor. ^rst-a02d65067e7aa069

**Data Type**
- :Float: The node will average a *Float* field.
- :Vector: The node will average a *Vector* field.

**Domain**
The [attribute domain](../../attributes_reference.md#^rst-61216617675fb2cb) used for evaluate the *Value* input.

## Output

Section anchor. ^rst-e4ee42a1e4b4e27e

**Mean**
The sum of all values in each group divided by the size of said group.

**Median**
The middle value in each group when all values are sorted from lowest to highest.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/field/field_average.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/field/field_average.html)
