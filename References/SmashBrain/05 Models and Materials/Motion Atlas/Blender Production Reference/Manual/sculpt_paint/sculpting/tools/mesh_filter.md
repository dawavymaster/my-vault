---
title: "Mesh Filter"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/tools/mesh_filter.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/tools/mesh_filter.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/tools/mesh_filter.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Mesh Filter

Section anchor. ^rst-2a196351dcc4718c

**UI reference**
:Mode:      Sculpt Mode
:Tool:      **Toolbar → Mesh Filter**
Applies a deformation to all vertices in the mesh at the same time.
Masking, auto-masking and visibility will be taken into account.

To use this tool, click and drag away from left to right
or from right to left for a negative effect.

## Tool Settings

Section anchor. ^rst-43feb1087c09a116

**Filter Type**
These are all of the available filter deformations.

**:Smooth:**
Smooths the positions of the vertices to either polish surfaces or remove volume from larger shapes.
Especially useful to fix most of the artifacts of the voxel remesher.
This filter works similar to the [Smooth](../brushes/smooth.md) brush.
**:Scale:**
Increases the size of the mesh.
This filter works similar to the [Scale Transform](../../../scene_layout/object/editing/transform/scale.md#^rst-1512eeeb1a28158c).
**:Inflate:**
Displaces vertices uniformly along their normal.
This filter works similar to the [Inflate](../brushes/inflate.md) brush.
**:Sphere:**
Morphs the mesh progressively into a sphere.
This filter works similar to the [To Sphere Transform](../../../modeling/meshes/editing/mesh/transform/to_sphere.md#^rst-d81cd91099d24431).
**:Random:**
Randomly moves vertices along the vertex normal.
This filter works similar to the [Randomize Transform](../../../scene_layout/object/editing/transform/randomize.md#^rst-7f821b9cb76b919f).
**:Relax:**
Tries to create an even distribution of quads without deforming the volume of the mesh.
This filter works the same as holding **Shift** with the
[Slide Relax](../brushes/slide_relax.md) brush.
**:Relax Face Sets:**
This will remove the jagged lines visible after drawing or creating a face set.
This filter works the same as holding **Shift** with the
[Draw Face Set](../brushes/draw_facesets.md) brush.
**:Surface Smooth:**
Eliminates irregularities of the mesh by making the positions
of the vertices more uniform while preserving the volume of the object.
This filter works similar to the *Surface* deformation type of the
[Smooth](../brushes/smooth.md) brush.

**Shape Preservation**
How much of the original shape is preserved when smoothing.
**Per-Vertex Displacement**
How much the position of each individual vertex influences the final result.
**:Sharpen:**
Sharpens and smooths the mesh based on its curvature,
resulting in pinching hard edges and polishing flat surfaces.
Especially useful when sculpting hard surfaces and stylized models
with creasing and flattening brushes.

**Smooth Ratio**
How much smoothing is applied to polished surfaces.
**Intensify Details**
Increases the high frequency surface details of the mesh
by intensifying the difference between creases and valleys.
**Curvature Smooth Iterations**
The number of times the smoothing operation is applied per brush step.
Controls how much smooth the resulting shape is, ignoring high-frequency details.
**:Enhance Details:**
Increases the high frequency surface details of the mesh
by intensifying the difference between creases and valleys.
This filter works similar to the inverted direction of the
[Smooth](../brushes/smooth.md) brush.
**:Erase Displacement:**
Deletes displacement information of
the [Multires Modifier](../../../modeling/modifiers/generate/multiresolution.md),
resetting the mesh to a regular subdivision surface result.
This can be used to reset parts of the sculpt or to fix reprojection artifacts
after applying a [Shrinkwrap Modifier](../../../modeling/modifiers/deform/shrinkwrap.md).

Negative strokes will intensify the displacement details,
this method works similar to *Enhance Details* and can give better results in some circumstances.

**Strength**
The amount of effect the filter has on the mesh.
At certain object scales it can be useful to change this value.

**Deformation Axis**
Apply the deformation only on the selected axis.

**Orientation**
[Orientation](../../../editors/3dview/controls/orientation.md) of the axis to limit the filter displacement.

- :Local: Use the local axis to limit the displacement.
- :World: Use the global axis to limit the displacement.
- :View: Use the view axis to limit the displacement.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/tools/mesh_filter.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/tools/mesh_filter.html)
