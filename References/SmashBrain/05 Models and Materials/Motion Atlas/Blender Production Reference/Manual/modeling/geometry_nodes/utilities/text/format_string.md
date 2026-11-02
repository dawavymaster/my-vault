---
title: "Format String Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/text/format_string.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/format_string.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/format_string.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Format String
Reference anchor: `bpy.types.FunctionNodeFormatString`. ^rst-f36b0d4f091f21ce

Reference anchor: `bpy.types.NodeFunctionFormatStringItem`. ^rst-2d0c4877fe6cc9f1

Reference anchor: `bpy.ops.node.format_string_item_add`. ^rst-493c0bc85cdc4844

Reference anchor: `bpy.ops.node.format_string_item_remove`. ^rst-cfc99a7d38393d12

Reference anchor: `bpy.ops.node.format_string_item_move`. ^rst-70e913db2cacf1c1

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/format_string.rst#L7).

# Format String Node

Section anchor. ^rst-27524431b31a1ef9

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_FunctionNodeFormatString.webp).
> Figure option: :align: center
> Figure option: :alt: Format String node.
The *Format String* node inserts values into a string using either a Python compatible
string format syntax or [Blender's format specifier](../../../../files/file_paths.md#^rst-b18a7829b2c73377) syntax.

This node simplifies string construction, allowing values to be combined
and formatted without converting numbers to strings or using multiple concatenate nodes.

**See also**
Python Syntax references:
- [Python Format String Syntax ](https://docs.python.org/3/library/string.html#format-string-syntax)
- [{fmt} Format String Syntax ](https://fmt.dev/latest/syntax/)

## Inputs

Section anchor. ^rst-84f809ce266185ae

**Format**
A string using either python format style or Blender's format specifier.
For example, [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/format_string.rst) inserts the first input value in place of the `{}`.

Additional input values (Float, Integer, or String) can be managed in the Format Items list in the sidebar.

## Properties

Section anchor. ^rst-c3923c1d988caced

### Format Items

Section anchor. ^rst-5b30e8f0c5b06074

A [list view](../../../../interface/controls/templates/list_view.md#^rst-30b0b2b861105e66). to manage the dynamic list of inputs used in the format string.
Each entry corresponds to a value that can be inserted into the format using a placeholder.
See [Input Naming Behavior](format_string.md#^rst-b828e6b12622aa79) to understand how inputs must be named.

**Socket Type**
The type of value for this input:

- :Float: A floating-point number (e.g. `3.14`).
- :Integer: An integer number (e.g. `42`).
- :String: A text string.

## Outputs

Section anchor. ^rst-1fbbc8b2726be195

**String**
The formatted string.

## Notes

Section anchor. ^rst-cc92ddb5ff68e359

- Supports both unnamed ([inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/format_string.rst)) and named ([inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/format_string.rst)) placeholders.
However, all unnamed placeholders must appear before any named ones.
- Only float, integer, and string inputs are supported.
- Python-style conversions such as `!r` are not supported.
- Sub-attribute access (e.g. [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/format_string.rst)) is not supported.
- Percent-based formatting (e.g. `%d`, `%s`) is not supported.
- Alternate form specifiers using `#` (e.g. [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/format_string.rst)) are not supported.
- Locale-based formatting using `L` (as in the `fmt` library) is not supported.
- Grouping options like thousands separators (e.g. [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/format_string.rst) or [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/format_string.rst)) are not supported.

### Input Naming Behavior

Section anchor. ^rst-b828e6b12622aa79

Each input must have a unique, valid identifier name used in placeholders (e.g. [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/format_string.rst)).
This node uses special logic to automatically assign names to new inputs:

- If connected, the first character of the linked socket's name is used.
- Otherwise, names default to letters `a` through `z`.
- If needed, the original socket name is converted to a valid identifier.
- If all else fails, a unique suffix is appended (e.g. `_001`, `_002`).

**Important**
Input names must be valid identifiers and must be unique.
If a name is invalid, the format operation may fail or produce incorrect output.

## Examples

Section anchor. ^rst-ffe558598372645b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/importing_csv.jpeg).
> Figure option: :align: center
> Figure option: :alt: Format String node example with CSV data import.
### Basic

Section anchor. ^rst-8930f217e64ab3e9

- **Format:** [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/format_string.rst)
- **Inputs:** Integer with value `5`
- **Result:** `Count: 5`

### Multiple Values

Section anchor. ^rst-665dbe082cb6da27

- **Format:** [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/format_string.rst)
- **Inputs:** Float `1.5`, Float `2.0`
- **Result:** `X: 1.5, Y: 2.0`

### Named Inputs

Section anchor. ^rst-47b0b644099c7389

- **Format:** [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/format_string.rst)
- **Inputs:** `width=1920`, `height=1080`
- **Result:** `Size: 1920 x 1080`

### Padded Numbers

Section anchor. ^rst-6feac54267c7214d

- **Format:** [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/format_string.rst)
- **Inputs:** Integer `12`
- **Result:** `Frame_0012`

### Number Format (Template Style)

Section anchor. ^rst-18b4597557978cbd

- **Format:** `##.00`
- **Input:** Float `3.1415`
- **Result:** `03.14`

### Path with Frame Number

Section anchor. ^rst-2c0464c57523fd50

- **Format:** [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/format_string.rst)
- **Input:** Integer `42`
- **Result:** [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/format_string.rst)

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/format_string.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/text/format_string.html)
