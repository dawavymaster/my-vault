---
title: "SDF Grid Mean Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/operations/sdf_grid_mean.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/sdf_grid_mean.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/sdf_grid_mean.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; SDF Grid Mean
Reference anchor: `bpy.types.GeometryNodeSDFGridMean`. ^rst-ddcbc8b2424787d0

# SDF Grid Mean Node

Section anchor. ^rst-652a12842978445c

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSDFGridMean.webp).
> Figure option: :align: right
> Figure option: :alt: SDF Grid Mean node.
The *SDF Grid Mean* node applies mean (box) filter smoothing to a Signed Distance Field (SDF) grid.
This operation averages voxel values within a local neighborhood to smooth
out small variations and noise while preserving the overall shape of the field.

The filter works as a fast, separable averaging operation—sometimes called a
*box filter*—and is well suited for general-purpose smoothing or softening of
SDF data after boolean, voxelization, or other volumetric operations.

## Inputs

Section anchor. ^rst-4625dd8b214bedbb

**Grid**
The input signed distance field to be smoothed.

**Width**
The radius of the smoothing kernel in voxels.
Larger values result in a broader smoothing effect, producing softer,
less detailed surfaces. Smaller values restrict smoothing to immediate
neighbors, retaining more fine detail.

**Iterations**
The number of times the mean filter is applied.
Each iteration increases the smoothness of the surface.
Multiple passes can approximate a Gaussian-like blur effect.

## Outputs

Section anchor. ^rst-0a9edfd3162e9a80

**Grid**
The resulting SDF grid after mean filtering.
The surface becomes smoother and more uniform, making it useful for
refining noisy or rough SDFs before further operations such as
[Grid to Mesh](grid_to_mesh.md).

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/sdf_grid_mean.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/operations/sdf_grid_mean.html)
