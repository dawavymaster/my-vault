---
title: "Distribute Points in Grid"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/point/distribute_points_in_grid.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/point/distribute_points_in_grid.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/point/distribute_points_in_grid.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Distribute Points in Grid
Reference anchor: `bpy.types.GeometryNodeDistributePointsInGrid`. ^rst-59f1ab701f489b3d

# Distribute Points in Grid

Section anchor. ^rst-aae920cbbdf8dbd2

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeDistributePointsInGrid.webp).
> Figure option: :align: right
> Figure option: :alt: Distribute Points in Grid node.
The *Distribute Points in Grid* node generates points within the active region
of a voxel grid. The number and placement of points can be controlled using
the grid's density values and various distribution parameters.

This node is useful for scattering geometry procedurally inside a volumetric
region, such as distributing particles in a fog volume, populating points in
a simulation domain, or sampling areas defined by a signed distance field (SDF)
or density grid.

## Inputs

Section anchor. ^rst-45e3479462aab11c

**Grid**
The input grid that defines the volume within which points are distributed.
The grid's values determine where points can be placed—typically based on
density or occupancy.

**Density **Random****
A scaling factor applied to the voxel values that determines the expected
number of points to generate per unit volume.
Higher values produce denser distributions of points.

**Seed **Random****
The seed value used by the random number generator for reproducible results.
Changing this value alters the random point distribution without affecting
other parameters.

**Spacing **Grid****
The distance between points when using the *Grid* distribution method.
Controls how tightly points are packed inside the volume.

**Threshold **Grid****
The minimum voxel density value required for a point to be generated.
Voxels below this threshold are ignored, which can be used to restrict
point placement to denser or more meaningful regions.

## Properties

Section anchor. ^rst-58b9894b10877842

**Distribution Method**
The method used to scatter points inside the grid volume:

**:Random:**
Distribute points randomly inside the grid, weighted by voxel density.
Produces a natural, stochastic scattering pattern.
**:Grid:**
Distribute points evenly in a regular grid pattern inside the volume.
The spacing between points is controlled by the *Spacing* input.

## Outputs

Section anchor. ^rst-a76df83f5e9e73f0

**Points**
A set of generated points positioned inside the grid's active volume,
distributed according to the chosen *Distribution Method* and input parameters.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/point/distribute_points_in_grid.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/point/distribute_points_in_grid.html)
