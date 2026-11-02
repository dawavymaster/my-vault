---
title: "Edges of Corner Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/topology/edges_of_corner.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/topology/edges_of_corner.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/topology/edges_of_corner.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Edges of Corner
Reference anchor: `bpy.types.GeometryNodeEdgesOfCorner`. ^rst-a2567be614c9ab20

# Edges of Corner Node

Section anchor. ^rst-47ba37d9ff8a0dea

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeEdgesOfCorner.webp).
> Figure option: :align: right
> Figure option: :alt: Edges of Corner node.
The *Edges of Corner* node retrieves the edges on both sides of a face corner.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Corner Index**
The index of the input face corner.

**Note**
By default this uses the [index](../../geometry/read/input_index.md)
from the field context, which makes it important that the node is evaluated on
the face corner domain.

## Outputs

Section anchor. ^rst-0bd61353978ea2af

**Next Edge Index**
The index of the neighboring edge in the face, in the direction of increasing face corner indices.

**Previous Edge Index**
The index of the neighboring edge in the face, in the direction of decreasing face corner indices.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/topology/edges_of_corner.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/topology/edges_of_corner.html)
