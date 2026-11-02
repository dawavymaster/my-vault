---
title: "Sample Grid Index Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/sample/sample_grid_index.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/sample/sample_grid_index.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/sample/sample_grid_index.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Sample Grid Index
Reference anchor: `bpy.types.GeometryNodeSampleGridIndex`. ^rst-344e1c8fde349b47

# Sample Grid Index Node

Section anchor. ^rst-94e5912fd87a0b72

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSampleGridIndex.webp).
> Figure option: :align: right
> Figure option: :alt: Sample Grid Index node.
The *Sample Grid Index* node retrieves values directly from a voxel grid at
specific voxel indices rather than at arbitrary spatial positions.
Unlike the [Sample Grid](sample_grid.md)
node, which interpolates between voxels in object space, this node reads the
exact stored value of the voxel located at the specified integer coordinates.

This makes it useful for working in *index space*, for example when performing
voxel neighborhood lookups, procedural filtering, or sampling based on values
from the [Voxel Index](../read/voxel_index.md) node.

## Inputs

Section anchor. ^rst-d289e2f817e758e0

**Grid**
The input voxel grid to sample values from. The grid may store scalar,
vector, color, or boolean data depending on its data type.

**X, Y, Z**
The integer voxel coordinates in grid index space to sample from.
Each coordinate specifies which voxel to retrieve the value from along its respective axis.

## Properties

Section anchor. ^rst-62515b96f5614a0d

**Data Type**
The type of data stored in the grid (e.g. *Float*, *Integer*, *Boolean*, or *Vector*).
Determines both the expected data type of the *Grid* input and the type of the *Value* output.

## Outputs

Section anchor. ^rst-e4268064b94d3d13

**Value**
The voxel value retrieved at the specified grid indices.
The output type matches the grid's *Data Type*. No interpolation is
performed—values are sampled exactly as stored in the grid.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/sample/sample_grid_index.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/sample/sample_grid_index.html)
