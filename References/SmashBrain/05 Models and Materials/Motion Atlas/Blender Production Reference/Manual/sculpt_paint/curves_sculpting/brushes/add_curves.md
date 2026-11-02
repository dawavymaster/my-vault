---
title: "Add Curves"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/curves_sculpting/brushes/add_curves.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/curves_sculpting/brushes/add_curves.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/curves_sculpting/brushes/add_curves.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Add Curves

Section anchor. ^rst-2fe3550053be611f

Used to distribute new curves on the surface mesh.
This tool requires the curve to have a [surface](../introduction.md) object set.

The curves follow the surface normals. Using the interpolation options allows the brush to take the characteristics
of existing curves.

## Brush Settings

Section anchor. ^rst-d7fe7fe89f67ab3c

Reference anchor: `bpy.types.BrushCurvesSculptSettings.add_amount`. ^rst-dee43768bcc0a8fb

**Count**
Number of curves added.

**Note**
Interpolation allows to add hair which are already combed. The new curves are created
following the previously created curves which are in the vicinity.

Reference anchor: `bpy.types.BrushCurvesSculptSettings.use_length_interpolate`. ^rst-9fbd4713b6e6f034

**Interpolate -- Length**
Use the average length of the curves in close proximity.

Reference anchor: `bpy.types.BrushCurvesSculptSettings.use_radius_interpolate`. ^rst-3e3aaadbd8a08880

**Interpolate -- Radius**
Use the average radius of the curves in close proximity.
If there is no radius attribute, then the interpolation will skip.

Reference anchor: `bpy.types.BrushCurvesSculptSettings.use_shape_interpolate`. ^rst-5b2c9a3647667cbc

**Interpolate -- Shape**
Use the average shape of the curves in close proximity.

Reference anchor: `bpy.types.BrushCurvesSculptSettings.use_point_count_interpolate`. ^rst-6a9da44026050d72

**Interpolate -- Point Count**
Use the average amount of control points of the curves in close proximity.

Reference anchor: `bpy.types.BrushCurvesSculptSettings.curve_length`. ^rst-75d4b092d6684fda

**Curve Length**
Length of newly added curves when not interpolated.

Reference anchor: `bpy.types.BrushCurvesSculptSettings.curve_radius`. ^rst-7ff8e621d821b753

**Curve Radius**
Radius of newly added curves when not interpolated.

Reference anchor: `bpy.types.BrushCurvesSculptSettings.points_per_curve`. ^rst-724bfd883f4b3fdd

**Points per Curve**
Number of Control Points for the new created curves when the point count is not interpolated.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/curves_sculpting/brushes/add_curves.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/curves_sculpting/brushes/add_curves.html)
