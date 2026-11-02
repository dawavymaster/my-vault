---
title: "Set Grid Background Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/write/set_grid_background.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/write/set_grid_background.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/write/set_grid_background.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Set Grid Background
Reference anchor: `bpy.types.GeometryNodeSetGridBackground`. ^rst-ded4ad3e90b20f3f

# Set Grid Background Node

Section anchor. ^rst-3be7afb540c55133

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSetGridBackground.webp).
> Figure option: :align: right
> Figure option: :alt: Set Grid Background node.
The *Set Grid Background* node defines the background value for a voxel grid.
This value is used when sampling regions of the grid that do not contain any
explicitly stored voxels, such as inactive areas or tiles that have not been
initialized.

By default, empty voxels in a grid evaluate to zero or another implicit value.
This node allows customizing that behavior, which can be useful when
constructing grids procedurally or when combining multiple grids.

## Inputs

Section anchor. ^rst-45e3479462aab11c

**Grid**
The input grid whose background value will be modified.

**Background**
The value to assign to inactive or uninitialized voxels and tiles.

When sampling outside the defined region of the grid, this value will be
returned instead of zero.

**Update Inactive**
Override all values stored for inactive voxels as well.

## Properties

Section anchor. ^rst-4f8c51e4ce379cd4

**Data Type**
The type of data stored in the grid.
Determines the expected type of the *Background* input and the values the
grid can hold (e.g. *Float*, *Integer*, *Boolean*, Vector).

## Outputs

Section anchor. ^rst-b1d4c860aaae23f9

**Grid**
The resulting grid with the updated background value applied.

This grid can be passed to other nodes such as
[Sample Grid Index](../sample/sample_grid_index.md)
or [Sample Grid](../sample/sample_grid.md)
to ensure consistent results in areas where the grid has no stored voxels.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/write/set_grid_background.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/write/set_grid_background.html)
