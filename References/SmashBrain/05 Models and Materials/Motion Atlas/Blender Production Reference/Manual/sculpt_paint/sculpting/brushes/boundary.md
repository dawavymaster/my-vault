---
title: "Boundary"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/brushes/boundary.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/boundary.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/boundary.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Boundary

Section anchor. ^rst-9778af37b0feb8fe

**UI reference**
:Mode:      Sculpt Mode
:Brush:     **Sidebar → Tool → Brush Settings → Advanced → Brush Type**
Similar to the [Pose](pose.md) brush
but deforms the open boundaries of a mesh.
The tool detects the mesh boundary closest to the active vertex and
propagates the deformation using the brush [Falloff](../../brush/falloff.md) into the mesh.

The main use cases of this brush are the *Bend* and *Expand* geometry,
which leads to the best results on evenly distributed quad based topology.
Use the *Inflate*, *Grab*, *Twist*, and *Smooth* deformation modes,
to further adjustments and tweaks to the result
(which do not depend that much on a clean topology).

**Tip**
Boundaries to hidden geometry will also be counted as an open boundary.

The boundary origin is displayed via a white line, which indicates the reach of the deformation.
The targeted boundary that will be deformed is highlighted in the brush cursor color.

If the [Deformation Target](../../brush/brush_settings.md#^rst-5d8e9a693a7efe11)
is changed, the brush can also be used for cloth sculpting.

**Note**
Evenly distributed and quad based topology will lead to much better results.
Triangles and N-gons are also supported but may lead to unpredictable outcomes.

## Brush Settings

Section anchor. ^rst-dca776f0d8073bd3

### General

Section anchor. ^rst-c67d9fe768e1513f

**Note**
More info at [sculpt-tool-settings-brush-settings-general](../../brush/brush_settings.md#^rst-f0f8d6600579aa33) brush settings
and on [sculpt-tool-settings-brush-settings-advanced](../../brush/brush_settings.md#^rst-31bebe4473bf7f9f) brush settings.

### Unique

Section anchor. ^rst-4f27929f41b61e46

Reference anchor: `bpy.types.Brush.boundary_deform_type`. ^rst-7609cba03b15e730

**Deformation**
Deformation type that is used by the brush.

**:Bend:**
Rotates the boundary around the local Y axis.
Useful for creating folding shapes, like sleeves.
**:Expand:**
Moves/extends the mesh boundary in the local X direction.
Useful for extending the boundaries along the surface.
**:Inflate:**
Works similar to the [Inflate](inflate.md) tool but,
the vertices that are inflated are constrained to the mesh boundary.
**:Grab:**
Works similar to the [Grab](grab.md) tool but,
the vertices that are grabbed are constrained to the mesh boundary.
**:Twist:**
Rotates the active boundary around the local Z axis.
Useful for creating folds like on a skirt.
**:Smooth:**
Works similar to the [Grab](smooth.md) tool but,
the vertices that are smoothed are constrained to the mesh boundary.

Reference anchor: `bpy.types.Brush.boundary_falloff_type`. ^rst-8d662f1495cdcbcc

**Boundary Falloff**
How the brush [Falloff](../../brush/falloff.md) is applied across the boundary.

**:Constant:**
Applies the same deformation in the entire boundary.
**:Brush Radius:**
Applies the deformation only within the brush radius.
**:Loop:**
Applies the brush falloff in a loop pattern along the boundary.
**:Loop and Invert:**
Applies the falloff radius in a loop pattern,
inverting the direction back & forth.

Reference anchor: `bpy.types.Brush.boundary_offset`. ^rst-5134aa26a5550591

**Boundary Origin Offset**
Offset of the boundary origin in relation to the brush radius.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/boundary.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/brushes/boundary.html)
