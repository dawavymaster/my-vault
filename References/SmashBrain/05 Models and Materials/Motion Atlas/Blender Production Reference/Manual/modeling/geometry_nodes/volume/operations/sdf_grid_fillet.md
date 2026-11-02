---
title: "SDF Fillet Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/operations/sdf_grid_fillet.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/sdf_grid_fillet.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/sdf_grid_fillet.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; SDF Fillet
Reference anchor: `bpy.types.GeometryNodeSDFGridFillet`. ^rst-c5c16fbb9b28e848

# SDF Fillet Node

Section anchor. ^rst-f8edaa65eb97385d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSDFGridFillet.webp).
> Figure option: :align: right
> Figure option: :alt: SDF Fillet node.
The *SDF Fillet* node smooths or rounds off concave internal corners in a Signed Distance Field (SDF) grid.
It modifies the field to produce softer transitions between surfaces that meet
at sharp inward angles, similar to adding a *fillet* or *bevel* in mesh modeling.

This operation only affects regions with **negative principal curvature**
(concave corners) and preserves overall volume. The result is a more organic
and continuous surface, useful for soft blending of intersecting shapes or
removing hard transitions after boolean operations.

## Inputs

Section anchor. ^rst-45e3479462aab11c

**Grid**
The input SDF grid to be smoothed.
Typically generated from another SDF operation such as a boolean or mesh conversion.

**Iterations**
The number of smoothing iterations to apply.
Higher values produce a larger, smoother fillet radius but also increase computation time.
A single iteration results in a subtle rounding, while multiple iterations
create progressively softer surfaces.

## Outputs

Section anchor. ^rst-20bbde20235969a4

**Grid**
The resulting SDF grid with concave corners rounded off.
The output can be visualized by converting it to a mesh with
[Grid to Mesh](grid_to_mesh.md) or
used in further volumetric operations.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/sdf_grid_fillet.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/operations/sdf_grid_fillet.html)
