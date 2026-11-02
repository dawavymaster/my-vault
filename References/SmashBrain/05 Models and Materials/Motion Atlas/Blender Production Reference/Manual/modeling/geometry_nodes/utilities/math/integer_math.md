---
title: "Integer Math Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/math/integer_math.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/math/integer_math.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/math/integer_math.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Integer Math
Reference anchor: `bpy.types.FunctionNodeIntegerMath`. ^rst-5f3cedf5acf7b51e

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/math/integer_math.rst#L3).

# Integer Math Node

Section anchor. ^rst-7b932bdfe6e76b69

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_FunctionNodeIntegerMath.webp).
> Figure option: :align: right
> Figure option: :alt: Integer Math Node.
The *Integer Math* node performs math operations.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Value**
Standard integer value input. Depending on the operation
there will be more than one input.

## Properties

Section anchor. ^rst-709d0741c5c86e1e

**Operation**
The mathematical operator to be applied to the input values:

**Functions**
- :Add: The sum of the two values.
- :Subtract: The difference between the two values.
- :Multiply: The product of the two values.
- :Divide: The division of the first value by the second value.
- :Multiply Add: The sum of the product of the two values with *Addend*.
**:Absolute:**
The input value is read without regard to its sign.
This turns negative values into positive values.
- :Negate: Changes the sign of the input value.
- :Power: The *Base* raised to the power of *Exponent*.

**Comparison**
- :Minimum: Outputs the smallest of the input values.
- :Maximum: Outputs the largest of two input values.
**:Sign:**
Extracts the sign of the input value. All positive numbers
will output 1. All negative numbers will output -1. And 0 will output 0.

**Rounding**
- :Divide Round: Divide the values and round the result toward zero.
- :Divide Floor: Divide the values and floor the result down to the nearest integer.
- :Divide Ceiling: Divide the values and ceil the result up to the nearest integer	.
- :Floored Modulo: Returns the positive remainder of a division operation.
- :Modulo: Outputs the remainder once the first value is divided by the second value.
- :Greatest Common Divisor: The largest positive integer that divides into each of the values.
- :Least Common Multiple: The smallest positive integer that is divisible by both values.

## Output

Section anchor. ^rst-60b7e8e8c3db0b38

**Value**
Standard integer output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/math/integer_math.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/math/integer_math.html)
