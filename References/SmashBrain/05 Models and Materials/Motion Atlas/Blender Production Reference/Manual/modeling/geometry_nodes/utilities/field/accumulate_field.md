---
title: "Accumulate Field Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/field/accumulate_field.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/field/accumulate_field.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/field/accumulate_field.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Accumulate Field
Reference anchor: `bpy.types.GeometryNodeAccumulateField`. ^rst-30cb7a9acdb2c4c4

# Accumulate Field Node

Section anchor. ^rst-491f52e73f958613

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeAccumulateField.webp).
> Figure option: :align: right
> Figure option: :alt: Accumulate Field Node.
The *Accumulate Field* node counts a running total of its input values, in the order defined
by the geometry's [indices](../../geometry/read/input_index.md). The node's essential
operation is just addition, but instead of only outputting the final total, it outputs the current
value at every element.

## Inputs

Section anchor. ^rst-91a080332db7fa43

**Value**
The values to be accumulated.

**Warning**
When accumulating integer values, be careful to make sure that there are not
too many large values. The maximum integer that Blender stores internally is
around 2 billion. After that, values may wrap around and become negative.
See [Wikipedia ](https://en.wikipedia.org/wiki/Integer_%28computer_science%29)
for more information.

**Group Index**
An index used to group values together for multiple separate accumulations.
This can be thought of as a choice of the "bin" in which to place each value.
This input has no effect when it is only a single value.

## Properties

Section anchor. ^rst-4f8c51e4ce379cd4

**Data Type**
- :Float: The node will accumulate a *Float* field.
- :Integer: The node will accumulate an *Integer* field.
- :Vector: The node will accumulate a *Vector* field.
- :Transform: The node will accumulate a *Matrix* field.

**Domain**
The [attribute domain](../../attributes_reference.md#^rst-61216617675fb2cb) used for accumulation
and for evaluation of the *Value* input.

## Output

Section anchor. ^rst-ec75810c755dcec6

**Leading**
The running total of values in the corresponding group, starting at the first value.

**Trailing**
The running total of values in the corresponding group, starting at zero.

**Total**
The total of all the values in the corresponding group.

## Examples

Section anchor. ^rst-ec1e3ef72bbd84bf

### Table

Section anchor. ^rst-40bd9d003a2d6fa2

> Grid table converted to Markdown; row and column order retained.

| Value | Group Index | Leading | Trailing | Total |
| --- | --- | --- | --- | --- |
| 1 | 7 | 1 | 0 | 6 |
| 3 | 7 | 4 | 1 | 6 |
| 2 | 7 | 6 | 4 | 6 |
| 1 | 3 | 1 | 0 | 3 |
| 0 | 3 | 1 | 1 | 3 |
| 2 | 3 | 3 | 1 | 3 |

A few examples of input values and the node's results. One important take-away from this table
is that the specific values for the *Group Input* do not matter; it only matters that the
values are shared between elements.

### Stacking Boxes

Section anchor. ^rst-226e74191c93638b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_utilities_accumulate-field_box-stack.png).
> Figure option: :align: center
Here, the node is used in combination with the [Random Value Node](../random_value.md)
to create a stack of randomly scaled boxes. The *Group Index* input is not used, because all boxes
are meant to be in the same stack.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_utilities_accumulate-field_box-stack-2.png).
> Figure option: :align: center
A slightly more complicated version of the previous example,
using the *Group Index* input to create three separate stacks.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/field/accumulate_field.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/field/accumulate_field.html)
