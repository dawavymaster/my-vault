---
title: "Grid Topology Boolean Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/operations/grid_topology_boolean.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/grid_topology_boolean.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/grid_topology_boolean.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Grid Topology Boolean
Reference anchor: `bpy.types.GeometryNodeGridTopologyBoolean`. ^rst-5281552dd3c1d1a7

# Grid Topology Boolean Node

Section anchor. ^rst-8dae9d9084f42bf0

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeGridTopologyBoolean.webp).
> Figure option: :align: right
> Figure option: :alt: Grid Topology Boolean node.
The *Grid Topology Boolean* node combines the topology of active voxels and tiles of two or more
grids. The result is a grid with active voxels where at least one input grid has an active voxel,
depending on the *operation*.

The boolean combination happens in index space. All input grids should have the same grid transform,
otherwise the node will show a warning.

Conceptually this node is similar to the
[SDF Grid Boolean node](sdf_grid_boolean.md). Unlike
the SDF node it only takes active voxel state into account instead of signed distance values.

## Inputs

Section anchor. ^rst-da0f922a9edd5595

**Grid 1**
The first input grid for boolean combination.
The output grid uses voxel values of this grid, or its background value.

**Grid 2**
The secondary input grids that are combined with *Grid 1*.

## Properties

Section anchor. ^rst-62515b96f5614a0d

**Data Type**
The data type stored in the grid (e.g. *Float*, *Integer*, *Boolean*, *Vector*).
This determines the type of the *Grid* output.

**Operation**
The boolean operation to perform between the input grids:

**:Intersection:**
Creates active voxels where all input grids have active voxels.
The voxel value is the value of the first input grid.
**:Union:**
Creates active voxels where any input grid has an active voxel.
The voxel value is the value of the first input grid, or its background value if the voxel is
inactive in the first input grid.
**:Difference:**
Creates active voxel where the first input grid is active but none of the secondary input
grids are active.
The voxel value is the value of the first input grid.

## Outputs

Section anchor. ^rst-1fbbc8b2726be195

**Grid**
The resulting grid after the boolean operation is applied.
The grid values are the same as in the first input grid, using the background value for any
newly added voxels in *Union* mode.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/grid_topology_boolean.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/operations/grid_topology_boolean.html)
