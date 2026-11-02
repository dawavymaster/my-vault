---
title: "SDF Grid Median Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/operations/sdf_grid_median.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/sdf_grid_median.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/sdf_grid_median.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; SDF Grid Median
Reference anchor: `bpy.types.GeometryNodeSDFGridMedian`. ^rst-ad95e7eb287e67a7

# SDF Grid Median Node

Section anchor. ^rst-9e63514a17238783

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSDFGridMedian.webp).
> Figure option: :align: right
> Figure option: :alt: SDF Grid Median node.
The *SDF Grid Median* node applies a median filter to a Signed Distance Field (SDF) grid.
This operation smooths the field by replacing each voxel value with the
median of its neighboring values, effectively removing noise and small
artifacts while preserving sharp features and edges.

Unlike [mean](sdf_grid_mean.md)
or [Laplacian](sdf_grid_laplacian.md)
smoothing, the median filter is non-linear and
better suited for cleaning up impulsive noise (isolated spikes or dips) in
the grid. It maintains the overall structure and boundaries of the surface,
making it useful for refining SDFs generated from noisy or voxelized meshes.

## Inputs

Section anchor. ^rst-e74ada6439f09ea8

**Grid**
The input signed distance field to be filtered.

**Width**
The radius of the median filter kernel, measured in voxels.
Larger widths produce stronger smoothing by considering a wider
neighborhood around each voxel.

**Iterations**
The number of times the median filter is applied.
Multiple iterations increase smoothing and noise reduction while
maintaining edge sharpness.

## Outputs

Section anchor. ^rst-2bbeec486521dcca

**Grid**
The resulting SDF grid after median filtering.
The output has reduced high-frequency noise and artifacts while
retaining sharp edges and important structural details of the surface.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/sdf_grid_median.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/operations/sdf_grid_median.html)
