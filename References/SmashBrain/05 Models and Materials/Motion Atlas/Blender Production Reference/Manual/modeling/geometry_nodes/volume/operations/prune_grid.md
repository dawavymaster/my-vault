---
title: "Prune Grid Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/operations/prune_grid.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/prune_grid.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/prune_grid.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Prune Grid
Reference anchor: `bpy.types.GeometryNodeGridPrune`. ^rst-285cd9e9fa829886

# Prune Grid Node

Section anchor. ^rst-177ccd4204bea91d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeGridPrune.webp).
> Figure option: :align: right
> Figure option: :alt: Prune Grid node.
The *Prune Grid* node optimizes the storage of a voxel grid by collapsing
uniform regions into coarser tiles or inner nodes, reducing memory usage and
improving performance.

This node performs the inverse operation of the
[Voxelize Grid](voxelize_grid.md) node.
While voxelization expands sparse tiles into dense voxels, pruning
detects large uniform areas and replaces them with more compact representations.
This is especially useful after operations that create large
regions of constant values, such as filling, clipping, or thresholding.

## Inputs

Section anchor. ^rst-da0f922a9edd5595

**Grid**
The input grid to optimize.

**Mode**
The pruning method used to simplify the grid structure:

**:Inactive:**
Turns inactive voxels and tiles into inactive background tiles.
This is the simplest mode and provides basic cleanup for grids with
empty or unused regions.

**:Threshold:**
Collapses regions where all voxels have approximately the same value and
active state (within a given tolerance threshold) into background tiles.
This is useful for fog or scalar grids where smooth variations may leave
near-uniform areas that can be simplified.

**:SDF:**
Specialized mode for signed distance field (SDF) grids.
Replaces inactive tiles with inactive nodes, providing faster and more
targeted pruning without the need for threshold comparison.
This mode is efficient for narrow-band SDFs that contain large interior
or exterior regions of constant sign.

**Threshold **Threshold****
Voxels within a region are considered uniform if the difference between
their values is less than this amount. Higher thresholds allow more
aggressive simplification, while smaller values preserve finer details.

## Properties

Section anchor. ^rst-8e4be3021437ed6f

**Data Type**
The type of data stored in the grid (e.g. *Float*, *Integer*, *Boolean*,
*Vector*).
Must match the type of the input grid.

## Outputs

Section anchor. ^rst-d01e6d22f2c32488

**Grid**
The resulting grid with optimized storage. Uniform regions are collapsed
into larger tiles or nodes, resulting in a more compact and efficient
representation.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/prune_grid.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/operations/prune_grid.html)
