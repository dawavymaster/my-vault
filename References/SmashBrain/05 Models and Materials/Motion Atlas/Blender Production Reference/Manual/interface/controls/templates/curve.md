---
title: "Curve Widget"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/controls/templates/curve.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/templates/curve.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/templates/curve.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `ui-curve-widget`. ^rst-ead66f21540f0584

# Curve Widget

Section anchor. ^rst-fae75583240efb8c

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_templates_curve_ui.png).
> Figure option: :align: right
Curve widget.

This widget is used to edit two types of curves:

- *Profile* curves that simply describe a two-dimensional shape.
- *Mapping* curves that map an input value on the X axis to an output value on the Y axis.

The available options are slightly different depending on this type. Also, unlike profile curves,
mapping curves can't have overhang: each X value must correspond to exactly one Y value.

## Control Points

Section anchor. ^rst-589ec74b29ae9e30

Like all curves in Blender, the curve in this widget is defined using *control points*.

**Add**
Click **LMB** anywhere on the curve where there is not already a control point.
**Move**
Drag the point with **LMB**.
**Remove**
Select the point and click the [icon omitted: x] button at the bottom right.
Alternatively, press **X**.

## Controls

Section anchor. ^rst-847655f11f38beb1

**[icon omitted: zoom_in] Zoom In**
Zoom in to show more details and provide more accurate control.
To navigate around the curve while zoomed in, click and drag with **LMB** in an empty area.

**[icon omitted: zoom_out] Zoom Out**
Zoom out to show fewer details and view the curve as a whole.
You cannot zoom out further than the clipping region (see *Clipping* below).

**[icon omitted: arrow_leftright] Reverse Path **Profile Curves****
Mirror the curve around the diagonal.

**[icon omitted: clipuv_hlt] Clipping Options **Mapping Curves****
**Use Clipping**
Force curve points to stay between the specified values.
**Min X/Y and Max X/Y**
Set the minimum and maximum bounds of the curve points.

**[icon omitted: downarrow_hlt] Specials**
**Reset View**
Zoom the view all the way out.

**Extend Options **Mapping Curves****
Controls how the curve is extended before the first point and after the last point.

**Extend Horizontal**
Causes the curve to "go flat."

**Extend Extrapolated**
Causes the curve to maintain its direction.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_templates_curve_extend-horizontal.png).
Extend Horizontal.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_templates_curve_extend-extrapolate.png).
Extend Extrapolated.

**Reset Curve**
Resets the curve to the default (removes all added points).

Reference anchor: `ui-curve-widget-handle-type`. ^rst-5dcd57f6d6f5d843

**Handle Type**
The handle type of the selected control point.
This determines the shape of the curve segments around it.

**[icon omitted: handle_auto] Auto Handle**
Results in a smooth curve without the need to manually set up handles.
**[icon omitted: handle_vector] Vector Handle**
Results in straight lines and a sharp corner.
**[icon omitted: handle_free] Free Handle **Profile Curves****
Shows freely movable Bézier handles that are independent of each other.
This can result in a sharp corner at the control point.
**[icon omitted: handle_aligned] Aligned Free Handles **Profile Curves****
Shows freely movable Bézier handles that are locked together to always point in opposite directions.
This ensures the curve is always smooth at the control point.
**[icon omitted: handle_autoclamped] Auto Clamped Handle **Mapping Curves****
Like *Auto Handle*, but also prevents overshoot.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_templates_curve_handle-vector.png).
Vector Handles.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_templates_curve_handle-auto.png).
Auto Handles.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_templates_curve_handle-auto-clamped.png).
Auto Clamped Handles.

**X, Y**
The coordinates of the selected control point.
**[icon omitted: x] Delete **X****
Remove the selected control point. The first and last points cannot be deleted.
**Copy/Paste **Ctrl-C**, **Ctrl-V****
The whole curve can be copied from one Curve Widget to another by hovering over
it and pressing **Ctrl-C**, **Ctrl-V**.

**Presets **Brush Curve Widgets Only****
A number of preset curves that the curve can be set to.
The exact shape depends on whether the default curve for the property has a positive
or negative slope.

**Table: Custom Preset Types with Positive Slope. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/curve_smooth_positive_preset.png).
Smooth

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/curve_round_positive_preset.png).
Round

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/curve_root_positive_preset.png).
Root

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/curve_sharp_positive_preset.png).
Sharp

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/curve_linear_positive_preset.png).
Linear

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/curve_constant_preset.png).
Constant

**Table: Custom Preset Types with Negative Slope. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/curve_smooth_negative_preset.png).
Smooth

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/curve_round_negative_preset.png).
Round

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/curve_root_negative_preset.png).
Root

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/curve_sharp_negative_preset.png).
Sharp

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/curve_linear_negative_preset.png).
Linear

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/curve_constant_preset.png).
Constant

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/templates/curve.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/controls/templates/curve.html)
