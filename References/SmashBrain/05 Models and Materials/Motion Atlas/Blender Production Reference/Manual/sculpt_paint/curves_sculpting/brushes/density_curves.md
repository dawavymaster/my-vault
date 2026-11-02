---
title: "Density Brush"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/curves_sculpting/brushes/density_curves.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/curves_sculpting/brushes/density_curves.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/curves_sculpting/brushes/density_curves.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Density Brush

Section anchor. ^rst-3e0d88435387dba2

Create (or remove) curves based on a target distance.
It generates a high number of points and then rejects the
ones that are too close to existing points.

## Brush Settings

Section anchor. ^rst-aba1ff917289b947

Reference anchor: `bpy.types.BrushCurvesSculptSettings.density_mode`. ^rst-0646898df9cd3a00

**Density Mode**
Determines whether the brush adds or removes curves.

**:Auto:**
Either add or remove curves depending on the distance between existing curve roots under the cursor.
**:Add:**
Add new curves between existing curves, taking the minimum distance into account.
**:Remove:**
Remove curves whose root points are too close.

Reference anchor: `bpy.types.BrushCurvesSculptSettings.minimum_distance`. ^rst-73a9e12a1d011de2

**Distance Min**
Goal distance between the curve roots.

Reference anchor: `bpy.ops.sculpt_curves.min_distance_edit`. ^rst-ad3e90c1bdc65f38

**Edit Minimum Distance **R****
Interactively sets the *Distance Min* value by displaying
a graphic inside the brush cursor, giving a representation of the density.

The density can be adjusted by moving the mouse cursor closer or farther from the paint cursor.
The *Distance Min* will be changed once the operator is confirmed.

Reference anchor: `bpy.types.BrushCurvesSculptSettings.density_add_attempts`. ^rst-ece94d492d95f824

**Count Max**
The maximum amount of points that the brush tries to sample in the surface.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/curves_sculpting/brushes/density_curves.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/curves_sculpting/brushes/density_curves.html)
