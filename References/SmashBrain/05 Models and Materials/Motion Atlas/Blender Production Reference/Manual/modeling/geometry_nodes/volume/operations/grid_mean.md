---
title: "Grid Mean Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/operations/grid_mean.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/grid_mean.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/grid_mean.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Grid Mean
Reference anchor: `bpy.types.GeometryNodeGridMean`. ^rst-49e0126f832063bc

# Grid Mean Node

Section anchor. ^rst-c6d3d62a01d7edd3

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeGridMean.webp).
> Figure option: :align: right
> Figure option: :alt: Grid Mean node.
The *Grid Mean* node applies a mean (box) filter to a volume grid.
For each active voxel, the value is replaced with the average of neighboring
voxels within a box-shaped region defined by the filter width.

This operation smooths voxel data and reduces high-frequency variations.
It is commonly used to soften density fields, smooth noise,
or prepare volume data for further processing.

## Properties

Section anchor. ^rst-45bd17590ac71e61

**Data Type**
The type of data stored in the grid (for example *Float*, *Integer*,
or *Vector*). Must match the data type of the input grid.

## Inputs

Section anchor. ^rst-35f89338c25ee025

**Grid**
The input volume grid to smooth.

**Width**
The filter kernel radius in voxels.
Larger values increase the size of the neighborhood used for averaging,
resulting in stronger smoothing.

**Iterations**
Number of times the mean filter is applied.
Higher values produce progressively smoother results.

## Outputs

Section anchor. ^rst-6d41f437e423d226

**Grid**
The filtered grid with smoothed voxel values.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/grid_mean.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/operations/grid_mean.html)
