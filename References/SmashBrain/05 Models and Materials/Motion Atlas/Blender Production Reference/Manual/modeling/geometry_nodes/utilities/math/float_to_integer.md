---
title: "Float To Integer Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/math/float_to_integer.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/math/float_to_integer.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/math/float_to_integer.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Float To Integer
Reference anchor: `bpy.types.FunctionNodeFloatToInt`. ^rst-d68a4169564fd2b2

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/math/float_to_integer.rst#L3).

# Float To Integer Node

Section anchor. ^rst-4998e077cc675044

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_FunctionNodeFloatToInt.webp).
> Figure option: :align: right
> Figure option: :alt: Float To Integer Node.
The *Float To Integer* node takes a single floating point number input and converts it to
an integer with a choice of methods.

## Inputs

Section anchor. ^rst-b5966dcc54711a53

**Float**
Standard float value input.

## Properties

Section anchor. ^rst-709d0741c5c86e1e

**Rounding Mode**
- :Round: Outputs the closest integer to Float, rounding either up or down based on the value.
- :Floor: Outputs the closest integer less than Float, always rounding down.
- :Ceiling: Outputs the closest integer greater than Float, always rounding up.
- :Truncate: Outputs the closest integer between Float and zero. For positive numbers, acts like Floor.
For negative numbers, acts as Ceiling.

## Output

Section anchor. ^rst-261c69edc4a9e355

**Result**
Standard integer output.

## Examples

Section anchor. ^rst-eb49089f4ea6b157

> Grid table converted to Markdown; row and column order retained.

| Input Value | Round | Floor | Ceiling | Truncate |
| --- | --- | --- | --- | --- |
| -69.6574 | -70 | -70 | -69 | -69 |
| -3.14159 | -3 | -4 | -3 | -3 |
| -1.5 | -2 | -2 | -1 | -1 |
| 1.5 | 2 | 1 | 2 | 1 |
| 3.14159 | 3 | 3 | 4 | 3 |
| 69.6574 | 70 | 69 | 70 | 69 |

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/math/float_to_integer.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/math/float_to_integer.html)
