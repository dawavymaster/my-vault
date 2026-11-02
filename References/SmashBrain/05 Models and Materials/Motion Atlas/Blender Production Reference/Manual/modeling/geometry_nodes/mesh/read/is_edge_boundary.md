---
title: "Is Edge Boundary Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/read/is_edge_boundary.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/is_edge_boundary.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/is_edge_boundary.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Is Edge Boundary
# Is Edge Boundary Node

Section anchor. ^rst-f32252f5ba390fd0

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeIsEdgeBoundary.webp).
> Figure option: :align: right
> Figure option: :alt: Is Edge Boundary Node.
The *Is Edge Boundary* node outputs a boolean value indicating
whether each edge lies on the boundary of a mesh.
Boundary edges are edges connected to only one face,
typically located at the open borders of a mesh.

This node is useful for identifying open edges, detecting holes,
or creating effects that depend on mesh boundaries.

## Inputs

Section anchor. ^rst-5a5f0c955a473853

This node has no inputs.

## Outputs

Section anchor. ^rst-32b9987fab84dd56

**Is Edge Boundary**
Boolean value that indicates whether each edge is on the mesh boundary.
True if the edge belongs to only one face; false otherwise.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/is_edge_boundary.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/read/is_edge_boundary.html)
