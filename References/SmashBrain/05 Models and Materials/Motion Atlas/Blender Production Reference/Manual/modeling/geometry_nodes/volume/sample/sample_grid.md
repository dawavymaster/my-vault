---
title: "Sample Grid Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/sample/sample_grid.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/sample/sample_grid.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/sample/sample_grid.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Sample Grid
Reference anchor: `bpy.types.GeometryNodeSampleGrid`. ^rst-1d4630558c91c173

# Sample Grid Node

Section anchor. ^rst-11fc95deb5583b43

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSampleGrid.webp).
> Figure option: :align: right
> Figure option: :alt: Sample Grid node.
The *Sample Grid* node retrieves values from a voxel grid at given positions in space.
It evaluates the grid's stored data (such as float, integer, boolean, or vector values)
and returns the interpolated result for each queried position.

This node is useful for reading data from grids created by other nodes
(e.g. *Mesh to SDF Grid*, *Field to Grid*, or *Points to SDF Grid*) and using
those values to drive procedural effects, geometry deformation, or shading.

## Inputs

Section anchor. ^rst-4625dd8b214bedbb

**Grid**
The input grid to sample from. The grid can store scalar, vector, or
color data depending on its data type.

**Position**
The spatial positions (in object space) where the grid values are
evaluated. Each position is interpolated based on nearby voxel values.

**Interpolation**
The interpolation method used to compute the sampled value between
neighboring voxels:

**:Nearest Neighbor:**
Returns the value from the closest voxel without interpolation.
Fastest method but can appear blocky or discrete.
**:Trilinear:**
Performs linear interpolation across the eight nearest voxels.
Produces smooth transitions between samples and is suitable for most general uses.
**:Triquadratic:**
Uses a higher-order (quadratic) interpolation for even smoother
gradients and more continuous results, at the cost of additional computation.

## Properties

Section anchor. ^rst-bb8bddb70783a01d

**Data Type**
The type of data stored in the grid (e.g. *Float*, *Integer*, *Boolean*, or *Vector*).
Determines the output socket type of the node.

## Outputs

Section anchor. ^rst-b3ebc2cd1c4bb34a

**Value**
The interpolated value sampled from the grid at the given positions.
The output type matches the *Data Type* of the input grid.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/sample/sample_grid.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/sample/sample_grid.html)
