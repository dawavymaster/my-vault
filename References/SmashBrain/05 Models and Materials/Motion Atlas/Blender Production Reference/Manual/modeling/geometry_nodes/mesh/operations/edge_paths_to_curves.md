---
title: "Edge Paths to Curves Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/operations/edge_paths_to_curves.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/edge_paths_to_curves.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/edge_paths_to_curves.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Edge Paths to Curves
Reference anchor: `bpy.types.GeometryNodeEdgePathsToCurves`. ^rst-644063f279c370f8

# Edge Paths to Curves Node

Section anchor. ^rst-a1c78eb6bd7eb24d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeEdgePathsToCurves.webp).
> Figure option: :align: right
> Figure option: :alt: Edge Paths to Curves Node.
The *Edge Paths to Curves* node output curves that follow paths across mesh edges.

**See also**
This node is meant to use the output of the [Shortest Edge Paths Node](../read/shortest_edge_paths.md).
It is similar to the [Edge Paths to Selection Node](edge_paths_to_selection.md), but it creates
a curve that follow each path, rather than a selection of every visited edge.

## Inputs

Section anchor. ^rst-4625dd8b214bedbb

**Mesh**
Standard mesh input.

**Start Vertices**
A selection of the vertices to start at when traveling along the next vertex indices.

**Next Vertex Index**
Describes the path to follow at every vertex.

## Outputs

Section anchor. ^rst-617e68818cd89d9e

**Mesh**
Standard curves output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/edge_paths_to_curves.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/operations/edge_paths_to_curves.html)
