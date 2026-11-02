---
title: "SDF Grid Mean Curvature Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/operations/sdf_grid_mean_curvature.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/sdf_grid_mean_curvature.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/sdf_grid_mean_curvature.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; SDF Grid Mean Curvature
Reference anchor: `bpy.types.GeometryNodeSDFGridMeanCurvature`. ^rst-bcf753787bb61f33

# SDF Grid Mean Curvature Node

Section anchor. ^rst-d3895aafca4ab851

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSDFGridMeanCurvature.webp).
> Figure option: :align: right
> Figure option: :alt: SDF Grid Mean Curvature node.
The *SDF Grid Mean Curvature* node applies mean curvature flow smoothing to a Signed Distance Field (SDF) grid.
This operation evolves the surface of the field over time based on its mean curvature,
causing high-curvature (sharp or noisy) regions to smooth out more rapidly than flatter areas.

Unlike simple averaging or Laplacian smoothing, mean curvature flow adapts to
the geometric features of the surface, providing a more natural, shape-preserving
smoothing process. It can be used to refine complex SDF surfaces, remove small
artifacts, and create organically blended transitions between features.

This node is particularly effective after boolean operations or mesh-to-SDF
conversion, where the resulting fields may contain high-frequency noise.

## Inputs

Section anchor. ^rst-e74ada6439f09ea8

**Grid**
The input signed distance field to smooth.
Typically, the grid represents a surface or volume generated from a mesh or procedural operation.

**Iterations**
The number of mean curvature flow iterations to apply.
Each iteration progressively smooths the surface, with higher values
resulting in a more pronounced smoothing effect.
A small number of iterations will gently polish the surface, while
larger values can significantly alter its shape.

## Outputs

Section anchor. ^rst-e1c65d5e7fad5950

**Grid**
The resulting SDF grid after mean curvature flow smoothing.
The output surface has reduced high-curvature noise and smoother transitions,
while retaining major structural features of the original shape.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/sdf_grid_mean_curvature.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/operations/sdf_grid_mean_curvature.html)
