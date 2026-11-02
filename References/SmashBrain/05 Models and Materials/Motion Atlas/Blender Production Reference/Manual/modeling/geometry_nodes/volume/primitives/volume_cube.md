---
title: "Volume Cube Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/primitives/volume_cube.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/primitives/volume_cube.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/primitives/volume_cube.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Volume Cube
Reference anchor: `bpy.types.GeometryNodeVolumeCube`. ^rst-57411e5068d2efc6

# Volume Cube Node

Section anchor. ^rst-9387b2781b0e3f58

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeVolumeCube.webp).
> Figure option: :align: right
> Figure option: :alt: The Volume Cube node.
The *Volume Cube* generates a volume by evaluating a density field on a 3D grid.
The *Density* field can only depend on the [Position Node](../../geometry/read/position.md).
The grid points are equally spaced between the *Min* and *Max* bounds of the grid.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Density**
The value for the new grid at each voxel.

**Background**
The value of the grid outside the *Min*..*Max* grid bounds.
Voxels with a density equal to the background are pruned, which can lead to more memory-efficient volumes.

**Min**
Location of the left-most grid point and lower bound of the voxel volume.

**Max**
Location of the right-most grid point and upper bound of the voxel volume.

**Resolution X,Y,Z**
The number of grid points on each axis.
The grid contains one less full voxel on each axis than there are grid points.
For example a *Volume Cube* with resolution 10 has 9 voxels between the left and right grid points.

**Note**
Changing these values can have a significant impact on performance. For example, the default values
of 32 mean the input field will be evaluated about 33 thousand times. Increasing the values to 100
will give 1 million evaluations, and 1000 would give 1 billion.

## Outputs

Section anchor. ^rst-1883225af93a1162

**Volume**
Geometry containing the generated volume.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/primitives/volume_cube.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/primitives/volume_cube.html)
