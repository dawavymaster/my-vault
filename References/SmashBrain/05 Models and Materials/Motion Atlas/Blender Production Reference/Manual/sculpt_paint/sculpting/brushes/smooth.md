---
title: "Smooth"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/brushes/smooth.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/smooth.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/smooth.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Smooth

Section anchor. ^rst-cffcde462df6dd99

**UI reference**
:Mode:      Sculpt Mode
:Brush:     **Sidebar → Tool → Brush Settings → Advanced → Brush Type**
Smooths the positions of the vertices to either polish surfaces or remove volume from larger shapes.
Because this brush is so essential, it's always accessible by holding **Shift** and sculpting.

Also available as a [Mesh Filter](../tools/mesh_filter.md)
to smooth all unmasked areas at once.

**Note**
The brush called *Smooth* will be used whenever holding **Shift** and sculpting.
If the smoothing strength or behavior needs to be changed, switch to the *Smooth*
brush and adjust the settings there.

## Brush Settings

Section anchor. ^rst-42cbe176f739c761

### General

Section anchor. ^rst-5911f51cf67a2e4f

**Strength**
The strength of the smoothing is relative to the density of the mesh.
If the resolution is increased on the sculpted mesh,
the strength of the smooth brush will be weaker than before and needs to be increased.

**Direction **Ctrl****
**Smooth**
Smooths the surface of the mesh.
**Enhance Details**
Enhances details on the surface of the mesh by applying a smoothing operation in the opposite direction.

Reference anchor: `bpy.types.Brush.smooth_deform_type`. ^rst-d8841abcecd9773a

**Note**
More info at [sculpt-tool-settings-brush-settings-general](../../brush/brush_settings.md#^rst-f0f8d6600579aa33) brush settings
and on [sculpt-tool-settings-brush-settings-advanced](../../brush/brush_settings.md#^rst-31bebe4473bf7f9f) brush settings.

### Unique

Section anchor. ^rst-4f27929f41b61e46

**Deformation**
There are two deformation types.

**:Laplacian:**
Smooths the surface and volumes. This is the default behavior.
**:Surface:**
Smooths only the surface of the mesh, while preserving the volume.

Reference anchor: `bpy.types.Brush.surface_smooth_shape_preservation`. ^rst-3362eb715776ee54

**Shape Preservation**
How much of the original shape is preserved while smoothing. Increasing the value
reduces the effect of having multiple iterations on the strength of smoothing.

Reference anchor: `bpy.types.Brush.surface_smooth_current_vertex`. ^rst-642c50fdd520f65b

**Per-Vertex Displacement**
How much the position of each individual vertex influences the final result.
Increasing the value reduces the overall strength of smoothing.

Reference anchor: `bpy.types.Brush.surface_smooth_iterations`. ^rst-7a60c91fb686973a

**Iterations**
Number of smoothing iterations per brush step.

**Note**
This method works by applying regular smoothing, computing the difference between
the original (blended between start of iteration and fully original based on *Shape Preservation*)
and the smoothed mesh, smoothing these offsets, pushing vertices back using the smoothed offsets,
and finally blending in the original mesh based on *Per-Vertex Displacement*.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/smooth.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/brushes/smooth.html)
