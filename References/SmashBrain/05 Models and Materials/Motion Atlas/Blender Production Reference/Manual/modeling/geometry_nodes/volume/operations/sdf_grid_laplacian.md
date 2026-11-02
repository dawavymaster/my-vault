---
title: "SDF Grid Laplacian Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/operations/sdf_grid_laplacian.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/sdf_grid_laplacian.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/sdf_grid_laplacian.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; SDF Grid Laplacian
Reference anchor: `bpy.types.GeometryNodeSDFGridLaplacian`. ^rst-ae2a984e4dad2498

# SDF Grid Laplacian Node

Section anchor. ^rst-81c8701f3cad1d62

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSDFGridLaplacian.webp).
> Figure option: :align: right
> Figure option: :alt: SDF Grid Laplacian node.
The *SDF Grid Laplacian* node applies Laplacian flow smoothing to a Signed Distance Field (SDF) grid.
This process gradually smooths the surface of the SDF by diffusing fine
details and noise across neighboring voxels, resulting in a cleaner, more uniform field.

Laplacian flow is a computationally efficient alternative to
[mean curvature flow](sdf_grid_mean_curvature.md)
smoothing. It is particularly useful for refining SDFs generated from
meshes or boolean operations, where sharp transitions or voxel artifacts may occur.
The operation helps improve the quality of surfaces before converting the SDF back into a mesh.

## Inputs

Section anchor. ^rst-d289e2f817e758e0

**Grid**
The input signed distance field to be smoothed.

**Iterations**
The number of Laplacian smoothing iterations to apply.
Each iteration progressively diffuses high-frequency surface variations,
reducing surface noise.
Higher values increase smoothness but may cause slight surface shrinkage.

## Outputs

Section anchor. ^rst-20bbde20235969a4

**Grid**
The resulting SDF grid after Laplacian flow smoothing.
The output surface is smoother and more continuous, while preserving
the main shape features of the original field.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/sdf_grid_laplacian.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/operations/sdf_grid_laplacian.html)
