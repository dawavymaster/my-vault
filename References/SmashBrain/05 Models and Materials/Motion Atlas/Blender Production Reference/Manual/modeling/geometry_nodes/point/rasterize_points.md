---
title: "Rasterize Points Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/point/rasterize_points.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/point/rasterize_points.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/point/rasterize_points.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Rasterize Points
Reference anchor: `bpy.types.GeometryNodeRasterizePoints`. ^rst-c0654519132aac85

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/point/rasterize_points.rst#L3).

# Rasterize Points Node

Section anchor. ^rst-2f1b848ec3a6c281

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeRasterizePoints.webp).
> Figure option: :align: right
> Figure option: :alt: Rasterize Points node.
The *Rasterize Points* node converts point data into volume grids by accumulating
point values in nearby voxels using a weighted sum.

Each point contributes to surrounding voxels according to a weighting function,
also called a *kernel*. The kernel determines how far each point's influence
extends and how its value is distributed across the grid.

This is the inverse operation of the [Sample Grid](../volume/sample/sample_grid.md)
node, which samples values from a grid at specified positions.

The node can generate multiple grids from different input fields,
allowing several attributes to be transferred to a volume simultaneously.

## Inputs

Section anchor. ^rst-fdc0005dfe786d91

**Points**
The geometry containing the points to rasterize.

**Grid Transform Mode**
Determines how the voxel grid is positioned and scaled.

**:Voxel Size:**
Defines the grid resolution using a uniform voxel size.

**:Matrix:**
Uses a transformation matrix to define the position, orientation, and scale
of the voxel grid.

**Voxel Size**
Size of each voxel in the generated grids.
Smaller values provide higher resolution but require more memory and processing.

Only available when the *Grid Transform Mode* is set to *Voxel Size*.

**Matrix**
Transformation matrix defining the position, orientation, and scale of the voxel grid.

Only available when the *Grid Transform Mode* is set to *Matrix*.

**Kernel Type**
The weighting function used to distribute each point's value across nearby voxels.

**:Constant:**
Assigns each point's full value to its nearest voxel.
**:Linear:**
Distributes values using linear weights across two voxels along each axis.
**:Quadratic B-Spline:**
Distributes values across three voxels along each axis using a quadratic
weighting function.
**:Cubic B-Spline:**
Distributes values across four voxels along each axis using a cubic
weighting function.

**Position**
The position of each point used to calculate its influence on the grid.
This input can be used to rasterize points at positions other than their
original coordinates.

Grid items can be added by dragging a scalar or vector socket onto the empty
socket below the *Position* input.

## Properties

Section anchor. ^rst-813a2d0d9feaf13d

Reference anchor: `bpy.types.NodeGeometryRasterizePointsItem`. ^rst-410116df9b005137

### Grid Items

Section anchor. ^rst-936d6e0a18abd36b

The node supports multiple grid items, each with a corresponding input field.
This allows different values to be rasterized using the same points,
grid transform, and weighting function.

**Type**
The data type of the values to rasterize.

**:Scalar:**
Rasterizes floating-point values into a scalar grid.
**:Vector:**
Rasterizes three-dimensional vector values into a vector grid.

## Outputs

Section anchor. ^rst-98cc896b0c3bf03c

Each grid item creates a corresponding output socket containing a volume grid
generated from its input field.

The output grid uses the data type specified by the grid item and stores the
weighted sum of values contributed by nearby points.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/point/rasterize_points.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/point/rasterize_points.html)
