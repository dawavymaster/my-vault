---
title: "Cluster by Connected Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/read/cluster_by_connected.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/cluster_by_connected.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/cluster_by_connected.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Cluster by Connected
Reference anchor: `bpy.types.GeometryNodeClusterByConnected`. ^rst-13831657bb87b234

# Cluster by Connected Node

Section anchor. ^rst-3641e06191141f0a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeClusterByConnected.webp).
> Figure option: :align: right
> Figure option: :alt: Cluster by Connected node.
The *Cluster by Connected* node assigns a cluster ID to connected regions of a mesh.

Vertices are considered part of the same cluster when they are connected by
edges and the distance between connected vertices does not exceed the specified threshold.

For clustering based solely on spatial proximity, regardless of mesh topology,
see the [Cluster by Distance](../../utilities/field/cluster_by_distance.md) node.

## Inputs

Section anchor. ^rst-4625dd8b214bedbb

**Selection**
Boolean field indicating which vertices participate in the clustering.

Unselected vertices are ignored and do not connect neighboring vertices into the same cluster.

**Position**
Position of each vertex used when measuring the distance between connected vertices.

**Distance**
Maximum allowed distance between connected vertices for them to belong to the same cluster.

## Outputs

Section anchor. ^rst-20bbde20235969a4

**Cluster ID**
Integer field identifying the connected cluster for each selected vertex.

Vertices with the same cluster ID belong to the same connected region.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/cluster_by_connected.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/read/cluster_by_connected.html)
