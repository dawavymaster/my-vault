---
title: "Voxelize Grid Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/operations/voxelize_grid.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/voxelize_grid.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/voxelize_grid.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Voxelize Grid
Reference anchor: `bpy.types.GeometryNodeGridVoxelize`. ^rst-edb6d9a9b025f712

# Voxelize Grid Node

Section anchor. ^rst-da1a88c9d4bf8f47

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeGridVoxelize.webp).
> Figure option: :align: right
> Figure option: :alt: SDF Grid Voxelize node.
The *Voxelize Grid* node converts all active tiles in a sparse voxel grid
into fully populated voxel regions, removing sparseness.

In voxel-based grids such as signed distance fields (SDF) or fog volumes,
inactive areas are often stored as *tiles*—compact representations that save
memory by not allocating individual voxel values. This node expands those tiles
into explicit voxels, making every voxel within an active tile directly
accessible and editable.

This can be useful before performing operations that require dense voxel data,
such as sampling, filtering, or arithmetic operations that depend on
neighboring voxel values.

## Inputs

Section anchor. ^rst-3c913407e636edd1

**Grid**
The input grid to voxelize.
Typically a sparse SDF or fog volume grid whose active tiles should be
expanded into dense voxels.

## Properties

Section anchor. ^rst-62515b96f5614a0d

**Data Type**
The type of data stored in the grid (e.g. *Float*, *Integer*, *Boolean*, *Vector*).

## Outputs

Section anchor. ^rst-2bbeec486521dcca

**Grid**
The resulting grid with all active tiles converted into individual voxels.

For fog volumes, this means that interior sparse tiles are expanded into
voxels with individually adjustable values. For SDF grids, this produces a
fully dense voxel representation suitable for precise sampling and editing.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/voxelize_grid.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/operations/voxelize_grid.html)
