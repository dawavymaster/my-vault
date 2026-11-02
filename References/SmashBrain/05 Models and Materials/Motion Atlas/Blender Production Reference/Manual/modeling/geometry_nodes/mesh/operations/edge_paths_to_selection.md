---
title: "Edge Paths to Selection Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/operations/edge_paths_to_selection.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/edge_paths_to_selection.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/edge_paths_to_selection.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Edge Paths to Selection
Reference anchor: `bpy.types.GeometryNodeEdgePathsToSelection`. ^rst-16262becf79eeddc

# Edge Paths to Selection Node

Section anchor. ^rst-9601edcbe1cfd9aa

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeEdgePathsToSelection.webp).
> Figure option: :align: right
> Figure option: :alt: Edge Paths to Selection Node.
The *Edge Paths to Selection* node follows paths across mesh edges and outputs a selection
of every visited edge.

**See also**
This node is meant to use the output of the [Shortest Edge Paths Node](../read/shortest_edge_paths.md).
It can be combined with the [Separate Geometry Node](../../geometry/operations/separate_geometry.md) to remove
any unused edges.

## Inputs

Section anchor. ^rst-45e3479462aab11c

**Start Vertices**
A selection of the vertices to start at when traveling along the next vertex indices.

**Next Vertex Index**
Describes the path to follow at every vertex.

## Outputs

Section anchor. ^rst-9327edf4fa2dc434

**Selection**
A boolean field indicating all edges visited when traversing the mesh.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/edge_paths_to_selection.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/operations/edge_paths_to_selection.html)
