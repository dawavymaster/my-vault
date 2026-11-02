---
title: "Get List Item Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/list/get_list_item.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/list/get_list_item.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/list/get_list_item.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Get List Item
Reference anchor: `bpy.types.GeometryNodeListGetItem`. ^rst-20ad856cc8a53d3d

# Get List Item Node

Section anchor. ^rst-07d6835d2ae43e0b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeListGetItem.webp).
> Figure option: :align: center
> Figure option: :alt: Get List Item node.
The *Get List Item* node returns the value stored at a specific index in a list.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**List**
The input list.

**Index**
The index of the item to retrieve.

Indices are zero-based, meaning the first item in the list has an index of `0`.

## Properties

Section anchor. ^rst-a02d65067e7aa069

**Data Type**
The data type of the input list and output value.

## Outputs

Section anchor. ^rst-617e68818cd89d9e

**Value**
The value stored at the specified index in the input list.

If the index is outside the bounds of the list,
the default value for the selected data type is returned.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/list/get_list_item.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/list/get_list_item.html)
