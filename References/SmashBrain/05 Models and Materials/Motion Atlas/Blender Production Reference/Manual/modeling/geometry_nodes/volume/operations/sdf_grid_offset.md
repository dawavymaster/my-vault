---
title: "SDF Grid Offset Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/operations/sdf_grid_offset.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/sdf_grid_offset.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/sdf_grid_offset.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; SDF Grid Offset
Reference anchor: `bpy.types.GeometryNodeSDFGridOffset`. ^rst-f8b30ea68fde0f18

# SDF Grid Offset Node

Section anchor. ^rst-b6fda82dbc91a7ad

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSDFGridOffset.webp).
> Figure option: :align: right
> Figure option: :alt: SDF Grid Offset node.
The *SDF Grid Offset* node offsets the surface of a Signed Distance Field (SDF)
by a specified world-space distance.
This operation effectively dilates (expands) or erodes (contracts) the
surface while maintaining the correct signed distance values across the field.

A positive offset increases the surface thickness by pushing it outward,
while a negative offset shrinks it inward. This is a fundamental operation in
volumetric modeling, useful for adjusting wall thickness, creating shells,
expanding collision volumes, or controlling blend margins between shapes.

## Inputs

Section anchor. ^rst-d289e2f817e758e0

**Grid**
The input signed distance field to offset.

**Distance**
The offset distance applied to the surface, in world units.
Positive values expand the surface (dilation), and negative values contract it (erosion).
The offset is applied uniformly in all directions, preserving smoothness and the signed distance property.

## Outputs

Section anchor. ^rst-dd786ff9a6986d41

**Grid**
The resulting SDF grid with the surface offset by the specified distance.
The output preserves the SDF property, ensuring that distances remain
accurate for subsequent operations such as booleans or conversion to a mesh.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/sdf_grid_offset.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/operations/sdf_grid_offset.html)
