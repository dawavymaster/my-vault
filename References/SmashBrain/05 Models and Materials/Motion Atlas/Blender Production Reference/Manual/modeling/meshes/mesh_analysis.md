---
title: "Mesh Analysis"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/mesh_analysis.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/mesh_analysis.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/mesh_analysis.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.MeshStatVis`. ^rst-fa9b0921e71d9180

Reference anchor: `modeling-mesh-analysis`. ^rst-63ce06fd3316f71f

# Mesh Analysis

Section anchor. ^rst-a5773e9c8a0f62e7

**UI reference**
:Mode:      Edit Mode
:Panel:     **Header → Overlays → Mesh Analysis**
Mesh analysis is useful for displaying attributes of the mesh,
that may impact certain use cases.

The mesh analysis works in *Edit Mode* and *Solid* Viewport shading.
It shows areas with a high value in red, and areas with a low value in blue.
Geometry outside the range is displayed gray.

Currently the different modes target 3D printing as their primary use.

## Overhang

Section anchor. ^rst-0b7c56be256f63d4

Extrusion 3D printers have a physical limit to the overhang that can be printed,
this display mode shows the overhang with angle range and axis selection.

**Minimum/Maximum**
Minimum/Maximum angle to display.
**Axis**
Axis and direction to use as the bases to calculate the angle to visualize.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_mesh-analysis_overhang.png).
> Figure option: :width: 350px
> Figure option: :align: center
Overhang.

## Thickness

Section anchor. ^rst-670fa23179792106

Printers have a limited *wall-thickness* where very thin areas cannot be printed,
this test uses ray casting and a distance range to the thickness of the geometry.

**Minimum/Maximum**
Minimum/Maximum thickness to display.
**Samples**
Number of samples to use to calculate the thickness.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_mesh-analysis_thickness.png).
> Figure option: :width: 400px
> Figure option: :align: center
Thickness.

## Intersections

Section anchor. ^rst-173715358cbe3dc7

Another common cause of problems for printing are intersections between surfaces,
where the inside/outside of a model cannot be reliably detected.

Unlike other display modes, intersections have no variance and are either on or off.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_mesh-analysis_intersections.png).
> Figure option: :width: 400px
> Figure option: :align: center
Intersecting faces.

## Distortion

Section anchor. ^rst-ec333a631909edac

Distorted geometry can cause problems since the triangulation of a distorted n-gon is undefined.

Distortion is measured by faces which are not flat,
with parts of the face pointing in different directions.

**Minimum/Maximum**
Minimum/Maximum distortion to display.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_mesh-analysis_distortion.png).
> Figure option: :width: 300px
> Figure option: :align: center
Distorted Faces.

## Sharp Edges

Section anchor. ^rst-ea6b8151d6aef546

Similar to wall-thickness, sharp edges can form shapes that are too thin to be able to print.

**Minimum/Maximum**
Minimum/Maximum angle to display.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_mesh-analysis_sharp-edges.png).
> Figure option: :width: 350px
> Figure option: :align: center
Sharp edges.

## Known Limitations

Section anchor. ^rst-2347e7b0a83cf987

There are some known limitations with mesh analysis:

- Currently only displayed with Deform Modifiers.
- For high-poly meshes the performance is low while editing.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/mesh_analysis.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/mesh_analysis.html)
