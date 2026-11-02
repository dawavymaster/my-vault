---
title: "Match String Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/text/match_string.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/match_string.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/match_string.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Match String
Reference anchor: `bpy.types.FunctionNodeMatchString`. ^rst-afc5bda34e91066e

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/match_string.rst#L3).

# Match String Node

Section anchor. ^rst-9bdd5fae2cc5d9fe

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_FunctionNodeMatchString.webp).
> Figure option: :align: center
> Figure option: :alt: Match String node.
The *Match String* node compares two string values and outputs a Boolean result based on the selected operation.
It is useful for conditional logic involving string comparisons, such as matching object names or attribute values.

## Inputs

Section anchor. ^rst-b5966dcc54711a53

**String**
The input string to be evaluated.

**Operation**
Determines how the input string is compared to the key:

**:Starts With:**
True if the input string begins with the key.
**:Ends With:**
True if the input string ends with the key.
**:Contains:**
True if the input string contains the key anywhere within it.

**Key**
The target string to compare against.

## Outputs

Section anchor. ^rst-cbd295bca3cd25dc

**Result**
A Boolean value indicating whether the input string matches the key according to the selected operation.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/match_string.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/text/match_string.html)
