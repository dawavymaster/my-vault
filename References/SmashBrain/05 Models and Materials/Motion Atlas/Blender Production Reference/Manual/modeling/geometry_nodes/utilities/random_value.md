---
title: "Random Value Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/random_value.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/random_value.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/random_value.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Random Value
Reference anchor: `bpy.types.FunctionNodeRandomValue`. ^rst-095d581398102632

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/random_value.rst#L3).

# Random Value Node

Section anchor. ^rst-3c8a632567873289

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_FunctionNodeRandomValue.webp).
> Figure option: :align: right
> Figure option: :alt: Random Value node.
The *Random Value* node outputs a white noise like value as a *Float*, *Integer*, *Vector*, or *Boolean* field.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Min**
The minimum value of the range where random values are sampled from.
This input is only available for *Float*, *Integer*, and *Vector* types.

**Max**
The maximum value of the range where random values are sampled from.
This input is only available for *Float*, *Integer*, and *Vector* types.

**Probability**
The probability ratio for the random *Boolean* output to be *True*.
This input is only available for *Boolean* types.

**ID**
An ID to drive the random number generator seed.

**Note**
For geometry nodes, by default, this input uses the same value
as of the [ID Node](../geometry/read/id.md), which is the `id` attribute of the context
geometry if it exists, and otherwise the [index](../geometry/read/input_index.md).

**Tip: Single Random Value**
By default, the random value node generates a value for each unique index.
If a single random value is desired, connect a single value
(such as an [Integer Node](../input/constant/integer.md) ) to the ID input.

**Seed**
A field to [Seed](../../../glossary/index.md#^rst-02891a3c4b9eeaf5) the random number generator. This can be used to generate
a different set of random values, even for two nodes with the same *ID* input.

## Properties

Section anchor. ^rst-aeeda93eecf3a99b

**Data Type**
- :Float: The output will be a *Float* field.
- :Integer: The output will be an *Integer* field.
- :Vector: The output will be a *Vector* field.
- :Boolean: The output will be a *Boolean* field.

## Outputs

Section anchor. ^rst-c47945b425b90fb2

**Value**
Random values as a field.

**Note**
The random values of the Value output are not guaranteed to be unique. This means that two different
ID and/or Seed input values may result in the same random value being generated.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/random_value.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/random_value.html)
