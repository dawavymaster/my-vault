---
title: "Split Edges Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/operations/split_edges.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/split_edges.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/split_edges.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Edge Split
Reference anchor: `bpy.types.GeometryNodeSplitEdges`. ^rst-b08b36bab406e60d

# Split Edges Node

Section anchor. ^rst-525470f063d53895

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSplitEdges.webp).
> Figure option: :align: right
> Figure option: :alt: Split Edges node.
Like the [Edge Split Modifier](../../../modifiers/generate/edge_split.md), the *Split Edges* node splits and duplicates edges
within a mesh, breaking 'links' between faces around those split edges.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Mesh**
Standard geometry input.

**Selection**
A standard Boolean selection input to determine which edges will be split.

**Note**
Because of mesh topology requirements, sometimes more or fewer edges than are selected will be split.

## Outputs

Section anchor. ^rst-ca25c01d63546b2d

**Mesh**
Standard geometry output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/split_edges.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/operations/split_edges.html)
