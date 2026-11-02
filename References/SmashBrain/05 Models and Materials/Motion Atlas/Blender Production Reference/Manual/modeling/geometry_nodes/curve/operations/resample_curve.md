---
title: "Resample Curve Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/operations/resample_curve.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/resample_curve.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/resample_curve.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Resample Curve
Reference anchor: `bpy.types.GeometryNodeResampleCurve`. ^rst-b7115181f3d0ae53

# Resample Curve Node

Section anchor. ^rst-89feca687c21dd35

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeResampleCurve.webp).
> Figure option: :align: center
> Figure option: :alt: Resample Curve node.
The Resample Curve node creates a poly spline for each input spline.
In the *Count* and *Length* modes, the control points of the new poly
splines will have uniform spacing.

**Tip**
Use a field as an input to have a different count/length for each spline.

## Inputs

Section anchor. ^rst-4625dd8b214bedbb

**Curve**
Standard geometry input.

**Selection**
Whether or not to resample each spline. True values mean spline will be resampled to a poly spline,
false values mean the spline will be unaffected.

**Mode**
How to specify the amount of samples.

**:Count:**
Sample the specified number of points along each spline.
**:Length:**
Calculate the number of samples by splitting each spline into segments with the specified length.
The length will be rounded down so that a whole number of samples will fit in each input spline.
**:Evaluated:**
Evaluate the spline's points based on the resolution attribute for NURBS and Bézier splines.
Changes nothing for poly splines.

**Count **Count****
The number of control points on the new splines.

**Length **Length****
The approximate length between the control points of the new splines.

**Tip**
A [Trim Curve Node](trim_curve.md) can be used with
a multiple of the input length to make the distance between each sampled point exact,
even when the length of the spline changes.

## Outputs

Section anchor. ^rst-e6899a0e2436ac9b

**Curve**
Standard geometry output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/resample_curve.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/operations/resample_curve.html)
