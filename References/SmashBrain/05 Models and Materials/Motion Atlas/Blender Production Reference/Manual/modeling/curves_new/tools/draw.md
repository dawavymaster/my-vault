---
title: "Draw"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/curves_new/tools/draw.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves_new/tools/draw.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves_new/tools/draw.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `modeling-curves-draw`. ^rst-30d19728b6d761f0

# Draw

Section anchor. ^rst-cd31ba1050c5de95

**UI reference**
:Mode:      Edit Mode
:Tool:      **Toolbar → Draw**
The Curve draw tool allows you to free-hand draw curves.

Reference anchor: `bpy.types.CurvePaintSettings`. ^rst-0c0dc6dd36d55f6b

## Tool Settings

Section anchor. ^rst-360ffa5fd5d027df

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_tools_draw_curve-stroke-panel.png).
> Figure option: :align: right
Curve Stroke panel.

**Type**
Type of curve to use for drawing.

**:Poly:**
Bézier Curve with straight line segments (auto handles).
**:Bézier:**
**Tolerance**
Lower values give a result that is closer to the drawing stroke,
while higher values give more smoothed results.

**Method**
- :Refit: Incrementally refits the curve (gives best results).
- :Split: Splits the curve until the tolerance is met (gives a better drawing performance).

**Detect Corners**
Detects corners while drawing based on a specified angle;
Any angles above the specified value are considered corners.
If a corner is detected, the curve uses non-aligned handles
for the corner resulting in a more crisp corner.

**Taper Start, End**
Taper factor for the radius of the start and end points along the curve.

**Radius Min**
Minimum radius when the minimum pressure is applied (also the minimum when tapering).
**Max**
Radius to use when the maximum pressure is applied (or when a tablet is not used).

**Use Pressure**
Uses stylus pressure to control the radius of the curve.

**Depth**
Controls where and how the curves are drawn.

**:Cursor:**
Uses the depth under the cursor to draw curves.
**:Surface:**
Used to draw on top of other objects.

**Project Onto Selected**
Only project the strokes onto selected objects.
**Offset**
Distance to offset the curve from the surface.
**Absolute Offset**
Applies a fixed offset (does not scale by the curve radius).
**Only First**
Only uses the start of the stroke for the depth.
**Plane**
The orientation plane to draw on, available when *Only First* is enabled.

- :Normal to Surface: Draws aligned to the surface.
- :Tangent to Surface: Draws perpendicular to the surface.
- :View: Draws aligned to the viewport.

**Curve 2D**
Project the curve on the Z axis.

**As NURBS**
Draw curves as a NURBS curve with Bézier knot mode, instead of a Bézier curve.

## Options

Section anchor. ^rst-046830f88d1e3dbd

After the tool is run, these options are available in the [bpy.ops.screen.redo_last](../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel.

**Error**
Error distance in object units. This can be seen similar to a subdivision rate for the curve.
Lower values give a result that is closer to the drawing stroke while higher values give more smoothed results.
**Fit Method**
- :Refit: Incrementally refits the curve (gives best results).
- :Split: Splits the curve until the tolerance is met (gives a better drawing performance).
**Corner Angle**
Any angles above this are considered corners.
**Cyclic**
Toggles whether or not the curve is [Cyclic](../../../glossary/index.md#^rst-f37cddd4ad70bbaf).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves_new/tools/draw.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/curves_new/tools/draw.html)
