---
title: "Corners of Vertex Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/topology/corners_of_vertex.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/topology/corners_of_vertex.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/topology/corners_of_vertex.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Corners of Vertex
Reference anchor: `bpy.types.GeometryNodeCornersOfVertex`. ^rst-cf326397f9454011

# Corners of Vertex Node

Section anchor. ^rst-3697ad76aaa03aee

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeCornersOfVertex.webp).
> Figure option: :align: right
> Figure option: :alt: Corners of Vertex node.
Selects a neighboring face corner of a vertex and outputs its index.

This node is a bit special because it operates in two different domains.
First, it evaluates a *Weight* for each corner in the geometry.
Then, for each item in the context domain, it will:

- Pick a vertex from the geometry based on the *Vertex Index*.
- Find the face corners adjacent to this vertex.
- Sort these corners by their associated weight.
- Pick a corner from the above sorted list based on the *Sort Index*,
where 0 means the corner with the lowest weight,
1 means the corner with the second-lowest weight and so on.
- Output the geometry-wide index of this corner.

## Inputs

Section anchor. ^rst-fdc0005dfe786d91

**Vertex Index**
The index of the vertex for which to find the corners.

**Note**
If this input is not connected, it uses the
[index](../../geometry/read/input_index.md)
of the context item, which means it's important that the node is evaluated
in the Point domain.

**Weights**
The weights of the corners in the geometry. Unlike the other inputs which follow
the context domain, this one is always evaluated in the Face Corner domain.

The corners are sorted by their associated weight in ascending order.
Corners with the same weight are sorted by their index.

**Sort Index**
The 0-based index of the corner to select from the vertex's sorted corners.
If this value is outside the range of valid indices, it wraps around.

## Outputs

Section anchor. ^rst-2a97b16e1a7dd610

**Corner Index**
The geometry-wide index of the selected corner. You can pass this to the
[Evaluate at Index Node](../../utilities/field/evaluate_at_index.md) or the
[Sample Index Node](../../geometry/sample/sample_index.md) (with the domain set to Face Corner)
to retrieve details about the corner.

**Total**
The number of adjacent corners, which is also the number of faces.

**See also**
The page for the [Edges of Vertex Node](edges_of_vertex.md) has an example
of how to work with the different domains.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/topology/corners_of_vertex.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/topology/corners_of_vertex.html)
