---
title: "Index of Nearest"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/sample/index_of_nearest.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/sample/index_of_nearest.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/sample/index_of_nearest.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Index of Nearest
Reference anchor: `bpy.types.GeometryNodeIndexOfNearest`. ^rst-8190ccaceb5e8b92

# Index of Nearest

Section anchor. ^rst-750afe68568ddb86

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeIndexOfNearest.webp).
> Figure option: :align: right
> Figure option: :alt: Index of Nearest node.
> Figure option: :width: 300px
The **Index of Nearest** node is a way to find other close elements in the same geometry.
If needed you can use Group ID to determine the group of neighbors to be analyzed together.

This is an alternative to the [Sample Nearest Node](sample_nearest.md) node.
The main difference is that this node does not require a geometry input, because the geometry
from the [field context](../../fields.md#^rst-8964fda5f16e3bd1) is used.

**Tip**
This is often combined with the [Evaluate at Index Node](../../utilities/field/evaluate_at_index.md) or
the [Sample Index Node](sample_index.md) node.

## Inputs

Section anchor. ^rst-fdc0005dfe786d91

**Position**
The position for each element to search.
By default, this is the same as if the [Position Node](../read/position.md) was connected.

**Group ID**
ID to group elements together.

## Outputs

Section anchor. ^rst-150843fd17d35476

**Index**
The [index](../read/input_index.md)
of the closest element in the same geometry component.

**Has Neighbor**
This is true when the group of the element has at least two elements.
This is only relevant when using *Group ID*.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/sample/index_of_nearest.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/sample/index_of_nearest.html)
