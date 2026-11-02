---
title: "Grid Info Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/read/grid_info.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/read/grid_info.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/read/grid_info.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Grid Info
Reference anchor: `bpy.types.GeometryNodeGridInfo`. ^rst-0d9b7251b6016062

# Grid Info Node

Section anchor. ^rst-3ce0c060a923f4f9

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeGridInfo.webp).
> Figure option: :align: right
> Figure option: :alt: Grid Info node.
The *Grid Info* node retrieves structural and metadata information about a voxel grid.
It provides details such as the grid's spatial transform and background value,
which describe how the grid is positioned in space and what value is stored in
inactive (empty) voxels.

This node is useful for inspecting or reusing grid parameters in other grid
operations, such as aligning transforms, matching resolutions, or reconstructing
fields with consistent background values.

## Inputs

Section anchor. ^rst-45e3479462aab11c

**Grid**
The input voxel grid to query information from.

## Properties

Section anchor. ^rst-9a876201842db5dd

**Data Type**
The type of data stored in the grid (e.g. *Float*, *Integer*, *Boolean*, or *Vector*).
Determines both the expected data type of the *Grid* input and the type of
the *Background Value* output.

## Outputs

Section anchor. ^rst-150843fd17d35476

**Transform**
The transform matrix that converts from grid index space to object space.
Defines how the grid's voxels are positioned, scaled, and oriented in 3D space.
This can be passed to nodes such as
[Set Grid Transform](../write/set_grid_transform.md)
or used to align other grids or geometry.

**Background Value**
The value assigned to inactive voxels in the grid.
This represents the default or “empty” value used when sampling outside of active regions, as set by the
[Set Grid Background](../write/set_grid_background.md)
node or similar operations.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/read/grid_info.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/read/grid_info.html)
