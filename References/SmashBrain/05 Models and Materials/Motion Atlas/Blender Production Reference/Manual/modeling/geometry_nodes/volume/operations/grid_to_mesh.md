---
title: "Grid to Mesh Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/operations/grid_to_mesh.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/grid_to_mesh.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/grid_to_mesh.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Grid to Mesh
Reference anchor: `bpy.types.GeometryNodeGridToMesh`. ^rst-df640fe8f8d5a1e3

# Grid to Mesh Node

Section anchor. ^rst-d985f00830336909

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeGridToMesh.webp).
> Figure option: :align: right
> Figure option: :alt: Grid to Mesh node.
The *Grid to Mesh* node converts a voxel grid into a polygonal mesh by
extracting an isosurface at a specified threshold value.
This process is similar to the *Marching Cubes* algorithm used in many
volumetric modeling systems.

The resulting mesh represents the boundary where the grid's values cross the
given threshold—typically the surface of a signed distance field (SDF) or density grid.
This makes it possible to convert procedural volumetric data into geometry for
rendering, simulation, or further modeling operations.

## Inputs

Section anchor. ^rst-d289e2f817e758e0

**Grid**
The input voxel grid to convert into a mesh.
The grid must store float values such as those from a signed distance or density field.

**Threshold**
The value that defines the surface of the generated mesh.
Voxels with values larger than this threshold are considered *inside* the
mesh, while smaller values are considered *outside*.
For SDF grids, a threshold of `0.0` typically corresponds to the surface.

**Adaptivity**
Controls the simplification of the generated mesh based on curvature.
Higher values reduce polygon count by merging nearly flat areas, while
smaller values preserve more detail.
A value of `0.0` disables adaptivity and produces a uniform mesh density.

## Outputs

Section anchor. ^rst-e4268064b94d3d13

**Mesh**
The resulting mesh extracted from the grid's isosurface.
The mesh follows the region where the grid's scalar values equal the
specified *Threshold*, and can be used for further geometry processing or rendering.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/grid_to_mesh.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/operations/grid_to_mesh.html)
