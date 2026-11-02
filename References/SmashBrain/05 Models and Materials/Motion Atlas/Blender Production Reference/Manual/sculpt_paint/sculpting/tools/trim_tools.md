---
title: "Trim Gesture Tools"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/tools/trim_tools.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/tools/trim_tools.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/tools/trim_tools.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Trim Gesture Tools

Section anchor. ^rst-5d582755a41ce840

**UI reference**
:Mode:      Sculpt Mode
Trim gesture tools add or remove geometry based on a selection area.
This tool is especially useful for sketching an early base mesh for further
sculpting with the [voxel remesher](../tool_settings/remesh.md).

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpt_trim_lasso_visual_example_a.png).
Using Lasso Trim set to *Join*

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpt_trim_lasso_visual_example_b.png).
The symmetrized mesh.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpt_trim_lasso_visual_example_c.png).
Sculpting with voxel remeshing.

New geometry is assigned to a new [Face Set](../editing/face_sets.md#^rst-576df2af6857dab4).
When removing geometry, the new interior geometry along the selection will be assigned
a new face set instead.

**Note**
It is not recommended to use this tool on a mesh above 100k
vertices when using *Difference* or *Union* as the Trim Mode
with the *Exact* Solver.
This tool is using a Boolean operation so it might take a long time to process.
For higher resolution meshes it is recommended to instead use the
[Line Project](line_project.md) tool or the *Fair Positions*
mode of the [Edit Face Set](edit_face_set.md) tool to trim geometry.

Reference anchor: `tool-box-trim`. ^rst-1e40a9da2a2c3aa6

## Box Trim

Section anchor. ^rst-26dd9382b26c93de

**UI reference**
:Mode:      Sculpt Mode
:Tool:      **Toolbar → Box Trim**
Performs a Boolean operation based on the area defined by a
[box gesture](../introduction/gesture_tools.md#^rst-6cc32754e5a6837d).

Reference anchor: `tool-lasso-trim`. ^rst-fef23f2a2942fe25

## Lasso Trim

Section anchor. ^rst-7db09c7b02b07437

**UI reference**
:Mode:      Sculpt Mode
:Tool:      **Toolbar → Lasso Trim**
Performs a Boolean operation based on the area defined by a
[lasso gesture](../introduction/gesture_tools.md#^rst-37b4bdc4d24a6844).

Reference anchor: `tool-line-trim`. ^rst-725306fd555dad98

## Line Trim

Section anchor. ^rst-d9a2930d18d92bf8

**UI reference**
:Mode:      Sculpt Mode
:Tool:      **Toolbar → Line Trim**
Performs a Boolean operation based on the area defined by a
[line gesture](../introduction/gesture_tools.md#^rst-4559df84ae8ee654).

**Note**
The Line Trim tool does not support adding geometry. Only *Difference* mode is supported.

Reference anchor: `tool-polyline-trim`. ^rst-f5b1930ad80883e1

## Polyline Trim

Section anchor. ^rst-d194141db46992db

**UI reference**
:Mode:      Sculpt Mode
:Tool:      **Toolbar → Polyline Trim**
Performs a Boolean operation based on the area defined by a
[polyline gesture](../introduction/gesture_tools.md#^rst-4599857eed675784).

## Tool Settings

Section anchor. ^rst-5fb90be87ec16d93

**Solver**
Algorithm used to calculate the Boolean intersections.

**:Exact:**
Uses a complex solver which offers the best results and has full
support for overlapping geometry; however, this solver is much slower.
**:Float:**
Uses a simple solver which offers the good performance;
however, this solver lacks support for overlapping geometry.
**:Manifold:**
Uses a solver that is usually fastest but only works on [Manifold](../../../glossary/index.md#^rst-5d2b8ff9ecb7bb92) meshes,
(plus the special case of Difference with a plane).

**Trim Mode**
Geometry can be either added or removed by choosing one of these modes.

**:Difference:**
Removes geometry, filling any holes that are created.
**:Union:**
Creates a geometry and joins any intersections with existing geometry.
**:Join:**
Similar to *Union* but joins the mesh as separate geometry,
without performing any Boolean operations with existing geometry.

**Shape Orientation**
The method used to orientate the trimming shape.

**:View:**
Use the view to orientate the trimming shape.
**:Surface:**
Use the surface normal to orientate the trimming shape.

**Extrude Mode**
**:Fixed:**
Aligns new geometry orthogonally for 90 degree angles in depth.
**:Project:**
Aligns new geometry with the perspective of the current view for a tapered result.

**Use Cursor for Depth**
Use cursor location and radius for the dimensions and position of the trimming shape.
If not set, the tool uses the full depth of the object from the camera view.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/tools/trim_tools.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/tools/trim_tools.html)
