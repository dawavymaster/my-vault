---
title: "Value to String Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/text/value_to_string.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/value_to_string.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/value_to_string.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Value to String
Reference anchor: `bpy.types.FunctionNodeValueToString`. ^rst-1bc746c335ad4411

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/value_to_string.rst#L3).

# Value to String Node

Section anchor. ^rst-c2a30afa0892e111

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_FunctionNodeValueToString.webp).
> Figure option: :align: center
> Figure option: :alt: Value to String node.
The *Value to String* node generates string representation of the input value.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Value**
Floating-point value to be converted.

**Decimals **Float Data Type****
Integer value used to determine the precision of the output value.

**Base **Integer Data Type****
Numeric base used to represent integer values.

For example, use `2` for binary, `8` for octal, `10` for decimal,
or `16` for hexadecimal.

**Padding **Integer Data Type****
Minimum width of the output string.

If the converted value contains fewer characters than the specified
width, leading zeros are added until the minimum width is reached.

## Properties

Section anchor. ^rst-4f8c51e4ce379cd4

**Data Type**
The type of numerical value to convert to a string.

- :Float: Convert a floating-point value to a string.
- :Integer: Convert a 32-bit integer to a string.

## Outputs

Section anchor. ^rst-dd8fb767d710e375

**String**
String value representation of the input.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/value_to_string.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/text/value_to_string.html)
