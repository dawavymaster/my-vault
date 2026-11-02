---
title: "Filter List Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/list/filter_list.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/list/filter_list.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/list/filter_list.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Filter List
Reference anchor: `bpy.types.GeometryNodeFilterList`. ^rst-fadfa97e48ad32b2

# Filter List Node

Section anchor. ^rst-c7af526398556df0

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeFilterList.webp).
> Figure option: :align: center
> Figure option: :alt: Filter List node.
The *Filter List* node splits a list into two lists based on a boolean selection.

Items with a corresponding selection value of `true` are placed in the
*Selection* output, while items with a selection value of `false` are placed
in the *Inverted* output.

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

**List**
The input list to filter.

**Selection**
A boolean list used to determine which items are included in each output.

The selection list is matched to the input list by index.

## Properties

Section anchor. ^rst-37ac7d40257a701c

**Data Type**
The data type of the input and output lists.

## Outputs

Section anchor. ^rst-150843fd17d35476

**Selection**
A list containing all items whose corresponding selection value is `true`.

**Inverted**
A list containing all items whose corresponding selection value is `false`.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/list/filter_list.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/list/filter_list.html)
