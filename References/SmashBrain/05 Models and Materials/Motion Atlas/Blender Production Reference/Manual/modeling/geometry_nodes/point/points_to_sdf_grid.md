---
title: "Points to SDF Grid"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/point/points_to_sdf_grid.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/point/points_to_sdf_grid.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/point/points_to_sdf_grid.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Points to SDF Grid
Reference anchor: `bpy.types.GeometryNodePointsToSDFGrid`. ^rst-808cb485d9aaf45b

# Points to SDF Grid

Section anchor. ^rst-0101f56c0ed4355c

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodePointsToSDFGrid.webp).
> Figure option: :align: center
> Figure option: :alt: Points to SDF Grid node.
The *Points to SDF Grid* node generates a Signed Distance Field (SDF)*grid
from a set of input points. Each voxel in the resulting grid stores the
shortest signed distance to the nearest point, allowing points to be
represented as smooth, volumetric shapes.

Positive values represent distances outside the influence of the points,
negative values represent distances inside, and zero corresponds to the surface
of the generated implicit sphere around each point.

This node is useful for constructing volumetric fields or collision volumes
from particles, instances, or procedurally generated point clouds.

## Inputs

Section anchor. ^rst-e74ada6439f09ea8

**Points**
The input points that define the centers of the generated SDF regions.

**Radius**
The radius of influence for each point, defining how far the signed
distance extends from the point center. Each point is treated as a sphere
with this radius.

**Voxel Size**
The size of each voxel in object space units.
Smaller voxel sizes yield higher-resolution fields that better capture
fine detail, at the cost of increased memory and processing time.

## Outputs

Section anchor. ^rst-2bbeec486521dcca

**SDF Grid**
A scalar (float) grid representing the signed distance field of the input points.
Each voxel stores the shortest signed distance to any point's surface,
with negative values inside the combined spheres and positive values outside.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/point/points_to_sdf_grid.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/point/points_to_sdf_grid.html)
