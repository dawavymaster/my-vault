---
title: "Falloff"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/brush/falloff.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/brush/falloff.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/brush/falloff.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Falloff

Section anchor. ^rst-4749bcbd1254cb15

The *Falloff* is a curve that determines how the strength of the brush decreases
with increasing distance from the center. You can set up a custom curve or choose
a predefined one.

See also: [Shape](shape.md) for mesh sculpting and painting

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_brush_falloff_brush-curve.png).
Brush falloff example.

Reference anchor: `bpy.ops.brush.curve_distance_falloff_preset`. ^rst-04acde4bad42bfc5

Reference anchor: `bpy.types.Brush.curve`. ^rst-10a0ffcd1bb98213

**Curve Preset**
**Custom**
Shows a [Curve Widget](../../interface/controls/templates/curve.md) for configuring a custom falloff.
The left side of the curve corresponds to the center of the brush while the right side
corresponds to the edge.

**Predefined**
The predefined falloff curves look as follows:

**Table: Built-in falloff curves — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_brush_falloff_smooth.png).
Smooth

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_brush_falloff_smoother.png).
Smoother

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_brush_falloff_sphere.png).
Sphere

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_brush_falloff_root.png).
Root

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_brush_falloff_sharp.png).
Sharp

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_brush_falloff_linear.png).
Linear

**Row 3**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_brush_falloff_sharper.png).
Sharper

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_brush_falloff_invsquare.png).
Inverse Square

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_brush_falloff_constant.png).
Constant

Reference anchor: `bpy.types.Brush.falloff_shape`. ^rst-3eb1034fc149e23b

**Falloff Shape**
Determines how the falloff distance is calculated.

**:Sphere:**
The falloff is calculated using a sphere in three-dimensional world space.
If two points on the mesh appear near each other in the 3D Viewport but are
far away in the world, painting one will not affect the other.
**:Projected:**
The falloff is calculated using a circle in two-dimensional screen space.
If two points on the mesh appear near each other in the 3D Viewport, painting
one will also affect the other, no matter their distance in the world.

Texture Paint Mode does not have this option -- it always uses *Projected*.

Reference anchor: `bpy.types.ImagePaint.use_normal_falloff`. ^rst-6803d9445db434a0

**Normal Falloff**
Weakens the brush strength for faces whose normal points towards the screen edges
instead of the camera.

This feature is not available in Texture Paint Mode.

Reference anchor: `bpy.types.ImagePaint.normal_angle`. ^rst-3dd77828f9d73dd0

**Angle**
The minimum angle between the face normal and the viewing direction for the
falloff to start.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/brush/falloff.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/brush/falloff.html)
