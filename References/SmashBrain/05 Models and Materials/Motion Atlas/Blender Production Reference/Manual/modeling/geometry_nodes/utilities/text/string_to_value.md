---
title: "String to Value Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/text/string_to_value.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/string_to_value.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/string_to_value.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; String to Value
Reference anchor: `bpy.types.FunctionNodeStringToValue`. ^rst-a600ec3777bdf426

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/string_to_value.rst#L3).

# String to Value Node

Section anchor. ^rst-503438e6c3620ccc

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_FunctionNodeStringToValue.webp).
> Figure option: :align: center
> Figure option: :alt: String to Value Node
The *String to Value* node converts a text string into a numerical value.
This is useful for parsing numbers from text input, file data, or dynamically generated strings.

The node reads characters from the beginning of the string until a valid number is parsed.
If parsing is unsuccessful, the node outputs a floating-point value of 0.

## Inputs

Section anchor. ^rst-5a5f0c955a473853

**String**
The input text string to be converted into a numerical value.

**Base **Integer Data Type****
Numeric base used when parsing integers.

For example, use `2` for binary, `8` for octal, `10` for decimal,
or `16` for hexadecimal.

## Properties

Section anchor. ^rst-fe07e2dbda87b713

**Data Type**
The type of numerical value to convert to:

- :Float: Converts the text to a floating-point number.
- :Integer: Converts the text to a 32-bit integer.

## Outputs

Section anchor. ^rst-e4268064b94d3d13

**Value**
The resulting numerical value after conversion.

**Length**
The number of characters successfully parsed as part of the number.
This indicates where the numeric portion of the string ends, allowing further substring operations.

## Examples

Section anchor. ^rst-256c770cfa59f84a

- Converting the string `"3.1415"` with *Float* selected outputs a value of `3.1415` and a length of `6`.
- Converting `"42abc"` with *Integer* selected outputs `42` and a length of `2`.
- Converting an invalid string such as `"hello"` outputs `0` and a length of `0`.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/string_to_value.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/text/string_to_value.html)
