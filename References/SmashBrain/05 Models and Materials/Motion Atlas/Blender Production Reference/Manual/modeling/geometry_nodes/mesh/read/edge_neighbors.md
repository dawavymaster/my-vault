---
title: "Edge Neighbors Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/read/edge_neighbors.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/edge_neighbors.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/edge_neighbors.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Edge Neighbors
Reference anchor: `bpy.types.GeometryNodeInputMeshEdgeNeighbors`. ^rst-874c4e2a1867e95a

# Edge Neighbors Node

Section anchor. ^rst-73e7769e9e20a765

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeInputMeshEdgeNeighbors.webp).
> Figure option: :align: right
> Figure option: :alt: Edge Neighbors Node.
The *Edge Neighbors* node outputs topology information relating to each edge of a mesh.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

This node has no inputs.

## Outputs

Section anchor. ^rst-8b4bc1719661caac

**Face Count**
The number of faces that use the edge as one of their sides.
When the value is one, the edge is a [non-manifold](../../../../glossary/index.md#^rst-7e4ad345ea173bd9) boundary edge.
Alternatively, when the value is zero, the edge is a loose edge, not used by any faces.

## Examples

Section anchor. ^rst-a25585f7fa6955fd

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_input_edge-vertices_boundary.png).
> Figure option: :align: center
Using the *Face Count* output to create a curve on a mesh's boundary edges.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/edge_neighbors.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/read/edge_neighbors.html)
