---
title: "Shortest Edge Paths Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/read/shortest_edge_paths.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/shortest_edge_paths.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/shortest_edge_paths.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Shortest Edge Paths
Reference anchor: `bpy.types.GeometryNodeInputShortestEdgePaths`. ^rst-d766315d8796a4d4

# Shortest Edge Paths Node

Section anchor. ^rst-d281db58e4b7daba

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeInputShortestEdgePaths.webp).
> Figure option: :align: right
> Figure option: :alt: Shortest Edge Paths Node.
The *Shortest Edge Paths* node finds paths along mesh edges to a selection of end vertices.
The cost used to define "shortest" can be set to anything. By default there is a constant cost
for every edge, but a typical input would be the length of each edge.

The output is encoded with vertex indices, and is meant to be used on the vertex domain.
For each vertex, the *Next Vertex Index* output gives the index of the following vertex
in the path to the "closest" endpoint.

The node is implemented with [Dijkstra's algorithm ](https://en.wikipedia.org/wiki/Dijkstra%27s_algorithm).

**Tip**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_mesh_shortest-edge-paths_distance.png).
> Figure option: :align: center
The edge length is a natural input to the *Edge Cost*. It can be implemented with the
[Edge Vertices Node](edge_vertices.md) and the
[Vector Math](../../utilities/vector/vector_math.md) set to the *Distance* operation.

**See also**
This node can be used with the [Edge Paths to Selection Node](../operations/edge_paths_to_selection.md)
or the [Edge Paths to Curves Node](../operations/edge_paths_to_curves.md) to generate new geometry
based on the paths.

## Inputs

Section anchor. ^rst-81a7e4d6e7e076dc

**End Vertex**
A selection of the goal vertices that terminate the edge paths.

**Edge Cost**
The weight for each edge, used to determine the meaning of "shortest."

## Outputs

Section anchor. ^rst-dd8fb767d710e375

**Next Vertex Index**
The following vertex on the shortest path from every vertex to the closest endpoint
(as defined by the cost input).

**Total Cost**
The remaining cost before an end vertex is reached.

## Examples

Section anchor. ^rst-ae10e35595ef3fc4

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_shortest_edge_paths_example-1.jpg).
> Figure option: :align: center
Shortest Edge Paths on a deformed Ico Sphere.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_shortest_edge_paths_example-2.jpg).
> Figure option: :width: 320px
Gradient-colored maze showing shortest paths to a target sphere.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_shortest_edge_paths_example-3.png).
> Figure option: :width: 320px
Organic branching structure on Suzanne.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/shortest_edge_paths.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/read/shortest_edge_paths.html)
