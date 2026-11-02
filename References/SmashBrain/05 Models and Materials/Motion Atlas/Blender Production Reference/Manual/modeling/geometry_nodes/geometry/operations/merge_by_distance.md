---
title: "Merge by Distance Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/operations/merge_by_distance.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/merge_by_distance.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/merge_by_distance.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Merge by Distance
Reference anchor: `bpy.types.GeometryNodeMergeByDistance`. ^rst-c8fad5e33bd03b8f

# Merge by Distance Node

Section anchor. ^rst-df3aaa7b6a483338

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeMergeByDistance.webp).
> Figure option: :align: right
> Figure option: :alt: Merge by Distance node.
The *Merge by Distance* node merges selected mesh vertices or point cloud points within a given distance,
merging surrounding geometry where necessary. This operation is similar to the [bpy.ops.mesh.remove_doubles](../../../meshes/editing/mesh/merge.md#^rst-3e97c2a5265ec739)
operator or the [Weld Modifier](../../../modifiers/generate/weld.md).

**Tip**
For more control over which elements are merged, the
[Cluster by Distance](../../utilities/field/cluster_by_distance.md),
[Cluster by Connected](../../mesh/read/cluster_by_connected.md),
and [Merge Points](merge_points.md)
nodes can be combined to build custom merge workflows.

This makes it possible to merge elements based on arbitrary selections,
groups, or connectivity without relying solely on distance-based merging.

## Inputs

Section anchor. ^rst-d333af2103d4d175

**Geometry**
Standard geometry input.

**Selection**
Boolean field that is true for parts of the geometry to be deleted.
Unselected points will be completely unused for the operation--
they will not be merged into other points, and no points will merge into them either.

**Tip**
When possible, using the selection input can be a simple way to speed up the node,
since searching for nearby points is a relatively expensive operation that gets even
more expensive when more points are involved.

**Mode**
Method for choosing which vertices are merged.

- :All: Merge includes all geometry including loose parts.
- :Connected: Merge only includes attached geometry i.e. the modifier will not merge loose parts together.

**Distance**
The distance to use for searching for nearby points.

## Output

Section anchor. ^rst-7247d41600989604

**Geometry**
Standard geometry output.

## Examples

Section anchor. ^rst-c763606dba5b0c7f

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_geometry_merge-by-distance_points.png).
> Figure option: :align: center
Using the selection input to only merge some of the points in a point cloud.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/merge_by_distance.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/operations/merge_by_distance.html)
