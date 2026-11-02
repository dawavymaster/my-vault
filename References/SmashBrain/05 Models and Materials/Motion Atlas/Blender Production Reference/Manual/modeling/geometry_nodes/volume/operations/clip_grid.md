---
title: "Clip Grid Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/operations/clip_grid.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/clip_grid.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/clip_grid.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Clip Grid
Reference anchor: `bpy.types.GeometryNodeGridClip`. ^rst-d5a0133a28e58ad6

# Clip Grid Node

Section anchor. ^rst-df557049e480e771

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeGridClip.webp).
> Figure option: :align: right
> Figure option: :alt: Clip Grid node.
The *Clip Grid* node restricts a voxel grid to a bounding box defined in
index space.

Voxels outside the specified minimum and maximum indices are deactivated
and their values are set to the grid's background value.

If a tile is partially inside the clipping bounds, it is fully voxelized
so that individual voxels can be clipped correctly.

## Inputs

Section anchor. ^rst-45e3479462aab11c

**Grid**
The input voxel grid to clip.

**Min X**
Minimum X index of the clipping bounding box.

**Min Y**
Minimum Y index of the clipping bounding box.

**Min Z**
Minimum Z index of the clipping bounding box.

**Max X**
Maximum X index of the clipping bounding box.

**Max Y**
Maximum Y index of the clipping bounding box.

**Max Z**
Maximum Z index of the clipping bounding box.

## Properties

Section anchor. ^rst-bb8bddb70783a01d

**Data Type**
The type of data stored in the grid (for example *Float*, *Integer*,
*Boolean*, or *Vector*).
Must match the data type of the input grid.

## Outputs

Section anchor. ^rst-e6899a0e2436ac9b

**Grid**
The clipped voxel grid with voxels outside the specified bounds
deactivated and reset to the background value.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/clip_grid.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/operations/clip_grid.html)
