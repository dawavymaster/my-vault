---
title: "Set Grid Transform Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/write/set_grid_transform.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/write/set_grid_transform.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/write/set_grid_transform.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Set Grid Transform
Reference anchor: `bpy.types.GeometryNodeSetGridTransform`. ^rst-00d41820e37c164e

# Set Grid Transform Node

Section anchor. ^rst-1cfffc186e9e1fea

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSetGridTransform.webp).
> Figure option: :align: right
> Figure option: :alt: Set Grid Transform node.
The *Set Grid Transform* node defines the spatial transform of a voxel grid,
converting its index space (voxel coordinates) into object space.

By default, voxel grids use a transform that maps integer voxel indices
directly to object space coordinates. This node allows specifying a custom
transform, enabling operations such as repositioning, rotating, or scaling
a grid relative to an object or scene.

## Inputs

Section anchor. ^rst-4625dd8b214bedbb

**Grid**
The input grid whose transform will be changed.

**Transform**
The new transform from grid index space to object space.
This determines how the voxel grid is positioned and oriented in 3D space.
Typically this input comes from a [Transformation Matrix](../../../../glossary/index.md#^rst-003544ab48d7fa44)/

## Properties

Section anchor. ^rst-5507724d085b0e7d

**Data Type**
The data type of the grid to which the transform is applied.
Determines the kind of values stored in the grid
(e.g. *Float*, *Integer*, *Boolean*, *Vector*), and must match the input grid's data type.

## Outputs

Section anchor. ^rst-e4268064b94d3d13

**Is Valid**
Outputs `true` if the provided transform was valid and successfully
applied to the grid.

The new transform can fail to be applied if the input transform isn't
invertible or for some extremes of scaling (0 or combinations of negative and positive).

**Grid**
The resulting grid with the updated transform applied.
The new transform affects how the grid's voxel indices are interpreted
in object space, which in turn changes how the grid interacts with other
geometry and sampling operations.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/write/set_grid_transform.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/write/set_grid_transform.html)
