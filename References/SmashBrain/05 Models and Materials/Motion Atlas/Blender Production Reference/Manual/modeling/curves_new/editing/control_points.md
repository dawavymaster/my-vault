---
title: "Control Points"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/curves_new/editing/control_points.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves_new/editing/control_points.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves_new/editing/control_points.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Control Points

Section anchor. ^rst-05616003116652fe

## Extrude Curve and Move

Section anchor. ^rst-fcc652cd09c89fab

**UI reference**
:Mode:      Edit Mode
:Menu:      **Control Points → Extrude Curve and Move**
:Shortcut:  **E**
Extrudes points by duplicating the selected points, which then can be moved,
and connecting those points back to the original curve creating a continuous curve.

Reference anchor: `bpy.ops.curves.handle_type_set`. ^rst-4ab196fd8ca7afa0

## Set Handle Type

Section anchor. ^rst-349b361924326b1f

**UI reference**
:Mode:      Edit Mode
:Menu:      **Control Points → Set Handle Type**
:Shortcut:  **V**
Handle types are a property of [Bézier curves](../../curves/structure.md#^rst-6955c452cce8f305) and
can be used to alter features of the curve.
For example, switching to *Vector handles* can be used to create curves with sharp corners.
Read the [Bézier curves](../../curves/structure.md#^rst-30ae0bc003289a6b) page for more details.

**Type**
The handle type to switch to.

**:Auto:**
This handle has a completely automatic length and direction
which is set by Blender to ensure the smoothest result.
These handles convert to *Align* handles when moved.
**:Vector:**
Both parts of a handle always point to the previous handle or the next handle which allows
you to create curves or sections thereof made of straight lines or with sharp corners.
Vector handles convert to *Free* handles when moved.
**:Align:**
These handles always lie in a straight line,
and give a continuous curve without sharp angles.
**:Free:**
The handles are independent of each other.
**:Toggle Free/Align:**
Replaces Free handles with Align, and all Align with Free handles.

Reference anchor: `modeling-curves-tilt`. ^rst-058502001ee6c91a

## Tilt

Section anchor. ^rst-46825492a8086657

**UI reference**
:Mode:      Edit Mode
:Tool:      **Toolbar → Tilt**
:Shortcut:  **Ctrl-T**
This setting controls how the normals twist around each control point.
The tilt will be interpolated from point to point (you can check it with the normals).

Reference anchor: `bpy.ops.curves.tilt_clear`. ^rst-6fe8d5c2686fbce8

## Clear Tilt

Section anchor. ^rst-6eae6a30b098f013

**UI reference**
:Mode:      Edit Mode
:Shortcut:  **Alt-T**
You can also reset the tilt to its default value (i.e. perpendicular to the original curve plane).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves_new/editing/control_points.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/curves_new/editing/control_points.html)
