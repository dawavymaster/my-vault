---
title: "Grow / Shrink Curves"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/curves_sculpting/brushes/grow_shrink_curves.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/curves_sculpting/brushes/grow_shrink_curves.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/curves_sculpting/brushes/grow_shrink_curves.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Grow / Shrink Curves

Section anchor. ^rst-47eaf66bb83b3c67

Change the length of existing curves preserving the amount of control points
and resampling the curve to preserve the original shape.

## Brush Settings

Section anchor. ^rst-51f121315815089f

**Direction**
Determines whether to grow or shrink the curves. It can be toggled holding **Ctrl** while sculpting.

Reference anchor: `bpy.types.BrushCurvesSculptSettings.use_uniform_scale`. ^rst-362dcf48085f1d43

**Scale Uniform**
Grow or shrink curves by changing their size uniformly instead of using trimming or extrapolation.

Reference anchor: `bpy.types.BrushCurvesSculptSettings.minimum_length`. ^rst-ef752273d959f39f

**Minimum Length**
Avoid shrinking curves shorter than this length.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/curves_sculpting/brushes/grow_shrink_curves.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/curves_sculpting/brushes/grow_shrink_curves.html)
