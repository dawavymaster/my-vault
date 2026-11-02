---
title: "Grid Dilate & Erode Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/operations/grid_dilate_erode.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/grid_dilate_erode.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/grid_dilate_erode.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Grid Dilate & Erode
Reference anchor: `bpy.types.GeometryNodeGridDilateAndErode`. ^rst-89c1be22eb57410d

# Grid Dilate & Erode Node

Section anchor. ^rst-0ec8902147229417

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeGridDilateAndErode.webp).
> Figure option: :align: right
> Figure option: :alt: Grid Dilate & Erode node.
The *Grid Dilate & Erode* node expands or contracts the active regions of a volume grid.
It modifies which voxels are considered active, without changing the stored voxel values.

This operation is commonly used to grow or shrink volume regions, fill small gaps,
remove noise, or adjust boundaries in volumetric data.

## Properties

Section anchor. ^rst-f369eb3ae85ebe12

**Data Type**
The type of data stored in the grid (e.g. *Float*, *Integer*, *Boolean*,
*Vector*).
Must match the type of the input grid.

## Inputs

Section anchor. ^rst-d333af2103d4d175

**Grid**
The input volume grid whose active voxels are modified.

**Connectivity**
Defines which neighboring voxels are considered connected during the operation.

**:Face:**
Use 6-connectivity, affecting only voxels connected by faces.
**:Edge:**
Use 18-connectivity, affecting voxels connected by faces or edges.
**:Vertex:**
Use 26-connectivity, affecting voxels connected by faces, edges, or vertices.

**Tiles**
Controls how active tiles are handled during dilation or erosion.

**:Ignore:**
Ignore active tiles entirely.
Tiles are neither modified nor contribute to the operation.
**:Expand:**
Convert active tiles to individual voxels, apply the operation,
and leave the result fully voxelized.
**:Preserve:**
Keep tiles unchanged when possible, only performing voxelization when necessary.
This option is more memory efficient.

**Steps**
Number of times to apply the dilation or erosion operation.
Higher values increase the distance the active region is expanded or contracted.

## Outputs

Section anchor. ^rst-57cd825442e82772

**Grid**
The resulting grid with updated active voxel regions.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/grid_dilate_erode.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/operations/grid_dilate_erode.html)
