---
title: "Is Edge Manifold Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/read/is_edge_manifold.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/is_edge_manifold.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/is_edge_manifold.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Is Edge Manifold
# Is Edge Manifold Node

Section anchor. ^rst-df87bce44162e61a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeIsEdgeManifold.webp).
> Figure option: :align: right
> Figure option: :alt: Is Edge Manifold Node.
The *Is Edge Manifold* node outputs a boolean value indicating whether each edge in a mesh
is *manifold*. A manifold edge is shared by exactly two faces and has consistent face normals,
meaning it is part of a continuous surface without gaps or branching edges.

This node is useful for detecting mesh topology issues or isolating boundary or non-manifold edges.

## Inputs

Section anchor. ^rst-91a080332db7fa43

This node has no inputs.

## Outputs

Section anchor. ^rst-eb06e8903d264566

**Manifold**
Boolean value that indicates whether each edge is manifold.
True if the edge is shared by exactly two faces; false otherwise
(for example, if the edge belongs to one face, more than two faces, or no faces at all).

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/is_edge_manifold.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/read/is_edge_manifold.html)
