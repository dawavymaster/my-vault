---
title: "Cube Grid Topology Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/primitives/cube_grid_topology.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/primitives/cube_grid_topology.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/primitives/cube_grid_topology.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Cube Grid Topology
Reference anchor: `bpy.types.GeometryNodeCubeGridTopology`. ^rst-a9d961a325bf1c4a

# Cube Grid Topology Node

Section anchor. ^rst-58b0276ac42dfa15

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeCubeGridTopology.webp).
> Figure option: :align: right
> Figure option: :alt: The Cube Grid Topology node.
The *Cube Grid Topology* node generates a boolean grid topology
with the specified bounds and resolution.
This topology defines the voxel layout and active region and can be used with nodes such as
[Field to Grid Node](../operations/field_to_grid.md) to construct volume grids.

The output topology contains active voxels within a regular, axis-aligned cube region.

## Inputs

Section anchor. ^rst-5a5f0c955a473853

**Bounds Min**
The minimum world-space boundary of the grid.
Defines the lower corner of the cube.

**Bounds Max**
The maximum world-space boundary of the grid.
Defines the upper corner of the cube.

**Resolution X / Y / Z**
Number of voxels along the X, Y, and Z axes.
Higher values increase detail and memory usage.

### Min

Section anchor. ^rst-bbbec300490ca2b1

**X, Y, Z**
Minimum coordinate in grid index space.
This defines the starting voxel index for each axis.

## Outputs

Section anchor. ^rst-1883225af93a1162

**Topology**
A boolean grid defining the grid topology and active region.
Active voxels correspond to the cube defined by the bounds
and resolution inputs.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/primitives/cube_grid_topology.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/primitives/cube_grid_topology.html)
