---
title: "Trim String Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/text/trim_string.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/trim_string.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/trim_string.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Trim String
Reference anchor: `bpy.types.FunctionNodeTrimString`. ^rst-9809081ce56ae1fc

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/trim_string.rst#L3).

# Trim String Node

Section anchor. ^rst-a2438c7ce6b36118

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_FunctionNodeTrimString.webp).
> Figure option: :align: center
> Figure option: :alt: Trim String node.
The *Trim String* node removes specified characters from the beginning and/or end
of a string. It does not affect characters in the middle of the string.

This node is useful for cleaning up input data, such as removing unwanted prefixes,
suffixes, or extra whitespace.

## Inputs

Section anchor. ^rst-5a5f0c955a473853

**String**
The input string to trim.

**Characters**
A set of characters to remove from the start and/or end of the string.

Each character is treated individually, and the order does not matter.
Any matching characters found at the boundaries of the string are removed
repeatedly until a non-matching character is encountered.

**Whitespace**
Removes whitespace characters (such as spaces, tabs, and line breaks)
in addition to the characters specified in *Characters*.

### Limit

Section anchor. ^rst-90668878f2dcaa1b

**Start**
Enables trimming from the beginning of the string.

**End**
Enables trimming from the end of the string.

## Outputs

Section anchor. ^rst-dd8fb767d710e375

**String**
The resulting string after trimming.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/trim_string.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/text/trim_string.html)
