---
title: "Field Variance Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/field/field_variance.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/field/field_variance.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/field/field_variance.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Field Variance
Reference anchor: `bpy.types.GeometryNodeFieldVariance`. ^rst-8dcf505273423a2e

# Field Variance Node

Section anchor. ^rst-3e8ff73e26a7f1d9

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeFieldVariance.webp).
> Figure option: :align: right
> Figure option: :alt: Field Variance Node.
The *Field Variance* node computes the variance and standard deviation of a field over a given domain.
This is useful for measuring how much a value varies across geometry or within specific groups.

For example, it can be used to analyze the spread of values like weights, positions, or custom attributes
within each group defined by the *Group ID*.

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

**Value**
The field to evaluate. Can be a float or a vector depending on the *Data Type*.
For vector values, variance is computed separately per component (X, Y, Z).

**Group ID**
An index used to group values together for multiple separate variances.
This can be thought of as a choice of the "bin" in which to place each value.
This input has no effect when it is only a single value.

## Properties

Section anchor. ^rst-53407c235084421a

**Data Type**
- :Float: The node will average a *Float* field.
- :Vector: The node will average a *Vector* field.

**Domain**
The [attribute domain](../../attributes_reference.md#^rst-61216617675fb2cb) used for evaluate the *Value* input.

## Output

Section anchor. ^rst-d5b137b0b5719344

**Standard Deviation**
The square root of the variance, describing the spread of values.

**Variance**
A measure of the average squared deviation from the mean.
Higher values indicate more variation in the input field.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/field/field_variance.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/field/field_variance.html)
