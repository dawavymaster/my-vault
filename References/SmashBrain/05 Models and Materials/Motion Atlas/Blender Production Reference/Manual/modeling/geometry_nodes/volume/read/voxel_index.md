---
title: "Voxel Index Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/read/voxel_index.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/read/voxel_index.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/read/voxel_index.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Voxel Index
Reference anchor: `bpy.types.GeometryNodeInputVoxelIndex`. ^rst-d61224e4d9c23422

# Voxel Index Node

Section anchor. ^rst-2ee1d64350cec5ff

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeInputVoxelIndex.webp).
> Figure option: :align: right
> Figure option: :alt: Voxel Index node.
The *Voxel Index* node outputs the integer index of the voxel that the field
is currently being evaluated on.

Unlike a position in object space, the voxel index refers to the discrete
cell coordinates inside a voxel grid. This makes it possible to reason
about neighboring voxels directly in index space, without converting
through world or object space.

This node can be combined with nodes such as
[Integer Math](../../utilities/math/integer_math.md)
and [Sample Grid Index](../sample/sample_grid_index.md)
to sample values from nearby voxels by offsetting the indices.

## Inputs

Section anchor. ^rst-3c913407e636edd1

This node has no inputs.

## Outputs

Section anchor. ^rst-9327edf4fa2dc434

**X, Y, Z**
The integer indices of the current voxel in the grid along each axis.

These values identify which voxel is being sampled by the field at this
evaluation point. They can be offset (for example, add or subtract 1 on X)
and then passed to [Sample Grid Index](../sample/sample_grid_index.md)
to read values from neighboring voxels.

### Tile

Section anchor. ^rst-2044885770ab3291

**Is Tile**
Whether the current evaluation is happening on a *tile* rather than on a
single voxel.

Some operations evaluate fields on tiles that cover multiple voxels at
once for performance reasons. In those cases the coordinates given by
*X*, *Y*, and *Z* alone are not enough to describe the full covered region.

If this is false, the extent is always 1.

**Extent X, Extent Y, Extent Z**
The number of voxels along each axis of the tile.

For a normal voxel, the extent on each axis is `1`.
For a tile that covers multiple voxels, the extents describe how many
voxels are grouped together in X, Y, and Z.

These outputs can be used to detect and handle cases where an evaluation
represents an aggregated region (a tile) instead of an individual voxel,
so that the result is not misinterpreted as referring to just one voxel.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/read/voxel_index.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/read/voxel_index.html)
