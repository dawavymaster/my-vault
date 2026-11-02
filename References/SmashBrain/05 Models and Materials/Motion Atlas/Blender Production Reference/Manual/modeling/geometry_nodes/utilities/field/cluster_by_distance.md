---
title: "Cluster by Distance Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/field/cluster_by_distance.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/field/cluster_by_distance.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/field/cluster_by_distance.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Cluster by Distance
Reference anchor: `bpy.types.GeometryNodeClusterByDistance`. ^rst-f73c7038977f0f80

# Cluster by Distance Node

Section anchor. ^rst-8b73c6565f09ab52

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeClusterByDistance.webp).
> Figure option: :align: right
> Figure option: :alt: Cluster by Distance node.
The *Cluster by Distance* node assigns cluster IDs to elements based on the
proximity of their positions.

Elements within the specified distance of one another are assigned the same
cluster ID. Separate *Group ID* values define independent sets of clusters.

For clustering based on mesh connectivity instead of spatial proximity, see
the [Cluster by Connected](../../mesh/read/cluster_by_connected.md) node.

## Inputs

Section anchor. ^rst-45e3479462aab11c

**Selection**
Boolean field indicating which elements participate in the clustering.

Unselected elements are ignored and do not contribute to any cluster.

**Group ID**
Integer field defining independent clustering groups.

Elements with different group IDs are clustered separately, even if they
are within the specified distance.

**Position**
Position of each element used to measure distances.

**Distance**
Maximum distance between elements for them to belong to the same cluster.

## Outputs

Section anchor. ^rst-e4268064b94d3d13

**Cluster ID**
Integer field identifying the cluster assigned to each selected element.

Elements with the same cluster ID belong to the same proximity-based cluster.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/field/cluster_by_distance.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/field/cluster_by_distance.html)
