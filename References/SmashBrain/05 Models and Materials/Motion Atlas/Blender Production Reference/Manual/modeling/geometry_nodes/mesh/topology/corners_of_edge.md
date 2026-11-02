---
title: "Corners of Edge Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/topology/corners_of_edge.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/topology/corners_of_edge.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/topology/corners_of_edge.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Corners of Edge
Reference anchor: `bpy.types.GeometryNodeCornersOfEdge`. ^rst-77216c6b0981d902

# Corners of Edge Node

Section anchor. ^rst-a91c82f82a735ec2

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeCornersOfEdge.webp).
> Figure option: :align: right
> Figure option: :alt: Corners of Edge node.
Selects a neighboring face corner of an edge and outputs its index.

This node is a bit special because it operates in two different domains.
First, it evaluates a *Weight* for each corner in the geometry.
Then, for each item in the context domain, it will:

- Pick an edge from the geometry based on the *Edge Index*.
- Find *some* (not all) face corners connected to this edge -- see below.
- Sort these corners by their associated weight.
- Pick a corner from the above sorted list based on the *Sort Index*,
where 0 means the corner with the lowest weight,
1 means the corner with the second-lowest weight and so on.
- Output the geometry-wide index of this corner.

**Warning**
As illustrated below, the node only looks at one corner per connected face.
Even though the edge has four neighboring corners, *Corner Index* can only return the
indexes of two of them, and *Total* will similarly return 2.

You can use the [Offset Corner in Face Node](offset_corner_in_face.md)
to retrieve the indexes of the other corners.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_corners-of-edge_explanation.png).
> Figure option: :align: center
> Figure option: :width: 400px
A graphic for which corners are returned for a given edge

- Red: selected edge.
- Blue: the corners whose index can be retrieved using this node.
- Purple: the corners that can be retrieved by offsetting the blue corner indices using
the [Offset Corner in Face Node](offset_corner_in_face.md).

## Inputs

Section anchor. ^rst-9cf40d417c7f7322

**Edge Index**
The index of the edge for which to find connected corners.

**Note**
If this input is not connected, it uses the
[index](../../geometry/read/input_index.md)
of the context item, which means it's important that the node is evaluated
in the Edge domain.

**Weights**
The weights of the corners in the geometry. Unlike the other inputs which follow
the context domain, this one is always evaluated in the Face Corner domain.

The corners are sorted by their associated weight in ascending order.
Corners with the same weight are sorted by their index.

**Sort Index**
The 0-based index of the corner to select from the edge's sorted corners.
If this value is outside the range of valid indices, it wraps around.

## Outputs

Section anchor. ^rst-df9742ad447e772f

**Corner Index**
The geometry-wide index of the selected corner. You can pass this to the
[Evaluate at Index Node](../../utilities/field/evaluate_at_index.md) or the
[Sample Index Node](../../geometry/sample/sample_index.md) (with the domain set to Face Corner)
to retrieve details about the corner.

If the edge has no connected corners, *Corner Index* will be zero.

**Total**
The number of faces (not face corners!) connected to the edge.

**See also**
The page for the [Edges of Vertex Node](edges_of_vertex.md) has an example
of how to work with the different domains.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/topology/corners_of_edge.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/topology/corners_of_edge.html)
