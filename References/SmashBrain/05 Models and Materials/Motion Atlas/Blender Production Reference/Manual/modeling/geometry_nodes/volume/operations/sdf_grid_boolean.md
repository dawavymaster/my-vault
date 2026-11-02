---
title: "SDF Grid Boolean Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/operations/sdf_grid_boolean.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/sdf_grid_boolean.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/sdf_grid_boolean.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; SDF Grid Boolean
Reference anchor: `bpy.types.GeometryNodeSDFGridBoolean`. ^rst-e878e3358e89fdb6

# SDF Grid Boolean Node

Section anchor. ^rst-043d98ae1c9853c7

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSDFGridBoolean.webp).
> Figure option: :align: right
> Figure option: :alt: SDF Grid Boolean node.
The *SDF Grid Boolean* node performs boolean operations between two or more
**Signed Distance Field (SDF)** grids.
This allows combining, subtracting, or intersecting volumetric shapes directly
in grid space, similar to mesh boolean operations but with smooth and continuous results.

The node computes the resulting signed distance field by applying mathematical
operations to the input grids, preserving the SDF property where each voxel
stores the shortest distance to the nearest surface.
This makes it useful for blending or sculpting complex volumes procedurally.

## Inputs

Section anchor. ^rst-d289e2f817e758e0

**Grid **Intersect****
The input grids used for intersection operations.
Only the regions common to all intersecting grids will remain active.

**Grid **Union****
The input grids used for union operations.
All grid interior regions are added.

**Grid 1 **Difference****
The first input grid for boolean combination.
Acts as the base grid from which the secondary grids are subtracted.

**Grid 2 **Difference****
The secondary input grids subtracted from *Grid 1*.

## Properties

Section anchor. ^rst-2dfeacc64da3dc7f

**Operation**
The boolean operation to perform between the input SDF grids:

**:Intersect:**
Keeps only the overlapping region of the two grids where both contain
interior (negative) values.
**:Union:**
Combines both grids by taking the minimum distance at each voxel.
The resulting grid contains the merged shape of both inputs.
**:Difference:**
Subtracts the second grid from the first by inverting its sign and then
taking the maximum distance.
Useful for cutting holes or carving one SDF out of another.

## Outputs

Section anchor. ^rst-0a6eec4d4c5a56f0

**Grid**
The resulting SDF grid after the boolean operation is applied.
The output maintains valid signed distance values and can be converted
to a mesh using the [Grid to Mesh](grid_to_mesh.md)
node or used in further volumetric operations.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/sdf_grid_boolean.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/operations/sdf_grid_boolean.html)
