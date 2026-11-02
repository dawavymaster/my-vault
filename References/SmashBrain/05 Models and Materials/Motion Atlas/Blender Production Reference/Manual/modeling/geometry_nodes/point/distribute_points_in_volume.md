---
title: "Distribute Points in Volume"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/point/distribute_points_in_volume.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/point/distribute_points_in_volume.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/point/distribute_points_in_volume.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Distribute Points in Volume
Reference anchor: `bpy.types.GeometryNodeDistributePointsInVolume`. ^rst-618c5dae124a4a80

# Distribute Points in Volume

Section anchor. ^rst-521a0b4243a40555

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeDistributePointsInVolume.webp).
> Figure option: :align: center
> Figure option: :alt: Distribute Points in Volume node.
The *Distribute Points in Volume* node creates points inside of volume grids.
The node has two basic modes of operation: distributing points randomly, or in
a regular grid. Both methods operate on all of the float grids in the volume.

## Inputs

Section anchor. ^rst-91a080332db7fa43

**Volume**
Standard volume geometry input.

**Mode**
**:Random:**
Distribute points randomly inside of the volume. The local point count is implicitly
defined as a product of the global from the *Density* input and the local voxel value.
This method creates a distribution that is not stable as the input volume deforms.
**:Grid:**
Distribute the points in a grid pattern inside of the volume. At each grid point, the voxel
value is used to determine whether to add a point.

**Density **Random****
Number of points to sample per unit volume.

**Seed **Random****
Seed used by the random number generator to generate random points

**Spacing **Grid****
Spacing between grid points.

**Threshold **Grid****
Minimum value of a volume cell to contain a grid point.

## Outputs

Section anchor. ^rst-bf8c7535ad208cb9

**Points**
Standard point cloud geometry output.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/point/distribute_points_in_volume.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/point/distribute_points_in_volume.html)
