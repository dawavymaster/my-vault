---
title: "Find in String Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/text/find_in_string.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/find_in_string.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/find_in_string.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Find In String
Reference anchor: `bpy.types.FunctionNodeFindInString`. ^rst-dccd5718c6f4f657

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/find_in_string.rst#L3).

# Find in String Node

Section anchor. ^rst-acb3d2b0e100eab1

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_FunctionNodeFindInString.webp).
> Figure option: :align: center
> Figure option: :alt: Find In String node.
The *Find in String* node searches for a substring within a string and outputs
the position of the first match as well as the total number of matches.

If the substring is not found, the Count output will be zero.

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

**String**
The input string in which the search will be conducted.

**Search**
The substring that will be searched for within the input string.

**Mode**
Determines how the first match is found.

**:From Start:**
Finds the first occurrence of the substring starting from the beginning of the string.
**:From End:**
Finds the last occurrence of the substring by searching from the end of the string.

## Outputs

Section anchor. ^rst-cbd295bca3cd25dc

**First Found**
The start index of the first matching occurrence of the substring.

When *Mode* is set to *From End*, this corresponds to the start position
of the last occurrence.

**Count**
The total number of occurrences of the substring within the input string.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/find_in_string.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/text/find_in_string.html)
