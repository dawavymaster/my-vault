---
title: "Grid to Points Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/operations/grid_to_points.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/grid_to_points.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/grid_to_points.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Grid to Points
Reference anchor: `bpy.types.GeometryNodeGridToPoints`. ^rst-59ecd0797256beec

# Grid to Points Node

Section anchor. ^rst-9380e8b4d2889018

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeGridToPoints.webp).
> Figure option: :align: right
> Figure option: :alt: Grid to Points node.
The *Grid to Points* node converts a voxel grid into a point cloud.
Each active voxel or tile in the grid becomes a point.

The voxel value is stored as an anonymous attribute on the generated
points and is available as a field output. Additional information about
the voxel or tile is provided in index space.

This node is useful for creating custom visualizations of volume grids
or for further processing voxel data as points.

## Inputs

Section anchor. ^rst-d289e2f817e758e0

**Grid**
The input voxel grid to convert into points.

## Properties

Section anchor. ^rst-cc94cb0e8a22d7be

**Data Type**
The data type stored in the grid (e.g. *Float*, *Integer*, *Boolean*, *Vector*).
This determines the type of the *Value* output.

## Outputs

Section anchor. ^rst-150843fd17d35476

**Points**
A point cloud containing one point for each active voxel or tile.

**Value**
The value stored in the grid at each voxel.
For tiles, this represents the shared value for all voxels in that tile.

### Voxel Index

Section anchor. ^rst-8a7cce63b0e920d7

**X**
The X coordinate of the voxel in index space,
or the minimum X coordinate of a tile.

**Y**
The Y coordinate of the voxel in index space,
or the minimum Y coordinate of a tile.

**Z**
The Z coordinate of the voxel in index space,
or the minimum Z coordinate of a tile.

**Is Tile**
True when the point represents a tile (multiple voxels)
rather than a single voxel.

**Extent**
The size of the voxel or tile.
For individual voxels this is `1`.
For tiles this represents the cubic dimension of the tile in voxels.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/grid_to_points.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/operations/grid_to_points.html)
