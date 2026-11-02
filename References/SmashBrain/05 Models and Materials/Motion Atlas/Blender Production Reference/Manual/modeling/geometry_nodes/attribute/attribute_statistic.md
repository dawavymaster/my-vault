---
title: "Attribute Statistic Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/attribute/attribute_statistic.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attribute/attribute_statistic.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attribute/attribute_statistic.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Attribute Statistic
Reference anchor: `bpy.types.GeometryNodeAttributeStatistic`. ^rst-cd6a9eaf1af786b4

# Attribute Statistic Node

Section anchor. ^rst-b930e436e0660615

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeAttributeStatistic.webp).
> Figure option: :align: right
> Figure option: :alt: Attribute Statistic node.
The *Attribute Statistic* node evaluates a field on a geometry and outputs a statistic about the entire data set.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Geometry**
Standard geometry input.

**Selection**
A boolean field input for each element indicating whether to include its value in the statistics result
If the boolean is false, the corresponding value from the *Attribute* input will be ignored.

**Attribute**
The attribute field to query a statistic from.

## Properties

Section anchor. ^rst-9a876201842db5dd

**Data Type**
**:Float:**
The output will be a single floating-point value.
**:Vector:**
The output will be a vector of three floating-point values.
All calculations are elementwise.

**Domain**
The [attribute domain](../attributes_reference.md#^rst-61216617675fb2cb) used for the statistics
and to evaluate the input *Attribute* field on.

## Outputs

Section anchor. ^rst-1883225af93a1162

**Mean**
The average value of all data.

**Median**
The median value of all data.

**Sum**
The sum value of all data.

**Min**
The min value of all data.

**Max**
The max value of all data.

**Range**
The difference between the max and min value.

**Standard Deviation**
How much values differ from the mean.
A low standard deviation indicates that the values are grouped tightly together at the mean.
A high standard deviation indicates that the values are spread out over a large range.

**Variance**
The variance of all data, defined as the square of the standard deviation.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attribute/attribute_statistic.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/attribute/attribute_statistic.html)
