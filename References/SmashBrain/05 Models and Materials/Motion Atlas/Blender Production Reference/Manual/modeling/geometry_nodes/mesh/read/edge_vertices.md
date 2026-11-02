---
title: "Edge Vertices Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/read/edge_vertices.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/edge_vertices.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/edge_vertices.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Edge Vertices
Reference anchor: `bpy.types.GeometryNodeInputMeshEdgeVertices`. ^rst-4e6c7cfb0bdbd981

# Edge Vertices Node

Section anchor. ^rst-61fa2e176a31111d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeInputMeshEdgeVertices.webp).
> Figure option: :align: right
> Figure option: :alt: Edge Vertices Node.
The *Edge Vertices* node outputs the position and index of the two vertices of each of a mesh's edges.

**Note**
The order of the two vertices of an edge is arbitrary. In some cases it may be predictable
based on the internals of the algorithm that created the mesh, but in general the order should
not be relied upon.

## Inputs

Section anchor. ^rst-4625dd8b214bedbb

This node has no inputs.

## Outputs

Section anchor. ^rst-e697f29e7a1775d0

**Vertex Index 1/2**
The [index](../../geometry/read/input_index.md) of the two vertices of the edge.

**Position 1/2**
The [position](../../geometry/read/position.md) of each of the edge's vertices.
This output is for convenience, it is the same as using index output to retrieve the position from the
[Evaluate at Index Node](../../utilities/field/evaluate_at_index.md).

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/edge_vertices.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/read/edge_vertices.html)
