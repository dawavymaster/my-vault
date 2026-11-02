---
title: "Sort List Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/list/sort_list.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/list/sort_list.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/list/sort_list.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Sort List
Reference anchor: `bpy.types.GeometryNodeSortList`. ^rst-995ef1ea65ad8350

# Sort List Node

Section anchor. ^rst-75039d9111e0c397

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSortList.webp).
> Figure option: :align: center
> Figure option: :alt: Sort List node.
The *Sort List* node sorts the elements of a list according to a weight value.

The sort order is ascending, with elements having lower weights placed
before elements with higher weights.

## Inputs

Section anchor. ^rst-91a080332db7fa43

**List**
The input list to sort.

**Selection**
Controls which list elements are sorted.

Deselected elements remain in their original positions.

**Group ID**
Separates the list into independent groups.

Elements with the same group ID are sorted together, while elements in
different groups are sorted independently.

**Sort Weight**
Value used to determine the order of the list elements.

Lower values are placed before higher values.

## Properties

Section anchor. ^rst-8e55d1832ac1644c

**Data Type**
The data type of the input list.

## Outputs

Section anchor. ^rst-dd8fb767d710e375

**List**
The sorted list.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/list/sort_list.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/list/sort_list.html)
