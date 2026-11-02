---
title: "Grid Median Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/operations/grid_median.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/grid_median.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/grid_median.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Grid Median
Reference anchor: `bpy.types.GeometryNodeGridMedian`. ^rst-3f04ea564ba12612

# Grid Median Node

Section anchor. ^rst-58e0d5ea98e06c6e

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeGridMedian.webp).
> Figure option: :align: right
> Figure option: :alt: Grid Median node.
The *Grid Median* node applies a median (box) filter to a volume grid.
For each active voxel, the value is replaced with the median value of
neighboring voxels within a box-shaped region defined by the filter width.

Unlike the [mean filter](grid_mean.md),
the median filter is more effective at preserving
sharp features and removing isolated noise or outliers.
It is commonly used to clean up sparse artifacts while maintaining edges
in density or level set volumes.

## Properties

Section anchor. ^rst-1dd00a087c43e303

**Data Type**
The type of data stored in the grid (for example *Float*, *Integer*,
or *Vector*). Must match the data type of the input grid.

## Inputs

Section anchor. ^rst-033d7eab8909de58

**Grid**
The input volume grid to smooth.

**Width**
The filter kernel radius in voxels.
Larger values increase the size of the neighborhood considered,
resulting in stronger smoothing.

**Iterations**
Number of times the median filter is applied.
Repeated iterations progressively increase the smoothing effect.

## Outputs

Section anchor. ^rst-b1d4c860aaae23f9

**Grid**
The filtered grid with updated voxel values.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/grid_median.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/operations/grid_median.html)
