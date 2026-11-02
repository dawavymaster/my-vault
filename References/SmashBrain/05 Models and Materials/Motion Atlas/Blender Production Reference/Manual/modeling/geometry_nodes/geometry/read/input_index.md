---
title: "Index Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/read/input_index.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/read/input_index.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/read/input_index.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Index
Reference anchor: `bpy.types.GeometryNodeInputIndex`. ^rst-6002ac9beae8dbe4

# Index Node

Section anchor. ^rst-3ab1869a6d06db54

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeInputIndex.webp).
> Figure option: :align: right
> Figure option: :alt: Index node.
The *Index* node gives an integer value indicating the position of each element in the list,
starting at zero. This depends on the internal order of the data in the geometry, which is not
necessarily visible in the 3D Viewport. However, the index value is visible in the left-most column
in the [Spreadsheet Editor](../../../../editors/spreadsheet.md).

**Note**
Indices in geometry data are often defined by the internals of complex algorithms that create it.
If no inputs change, indices will be the same when the same node tree is executed multiple times.
However, they may not be predictable when inputs to nodes that generate geometry or change its
topology are adjusted. Additionally, updates to algorithms in newer versions of Blender may
change the order of generated elements.

To avoid relying on consistent indices, it is recommended to calculate them locally,
or to avoid operations that change topology when they must be consistent over time.

## Inputs

Section anchor. ^rst-35f89338c25ee025

This node has no inputs.

## Outputs

Section anchor. ^rst-dd786ff9a6986d41

**Index**
Integer value which enumerates each point on the geometry.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/read/input_index.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/read/input_index.html)
