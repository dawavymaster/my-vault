---
title: "Stroke"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/brush/stroke.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/brush/stroke.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/brush/stroke.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Stroke

Section anchor. ^rst-3a71e591ae921f94

The stroke settings define the behavior of the sculpted/painted stroke.
Any other brush behavior and effect is applied on top of the stroke.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_brush_stroke_stroke-panel.png).
Stroke panel.

Reference anchor: `bpy.types.Brush.stroke_method`. ^rst-5d7349f7df38a1a3

**Stroke Method **Alt-E****
Defines the way brush strokes are applied to the canvas.

> Source layout/condition: `container lead`. Content below is preserved without Sphinx layout/conditional evaluation.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/brush/stroke.rst#L19).

**:Dots:**
Apply paint on each mouse move step. This is regardless of their distance to each other,
and instead depends on the stroke speed.
This means that a slower stroke will have more accumulative strength applied.
**:Drag Dot:**
Leaves only one dab on the canvas which can be placed by dragging.
**:Space:**
Creates brush stroke as a series of dots,
whose distance (spacing) is determined by the *Spacing* setting.

Reference anchor: `bpy.types.Brush.spacing`. ^rst-c6897f02e2aee574

**Spacing**
Limits brush application to the distance specified by the percentage of the brush radius.

Reference anchor: `bpy.types.Brush.use_pressure_spacing`. ^rst-343ffc523f55d685

**[icon omitted: stylus_pressure] (Spacing Pressure)**
Brush *Spacing* can be affected by enabling the pressure sensitivity icon,
if you are using a [Graphics Tablet](../../getting_started/configuration/hardware.md#^rst-a2c3c080c225cce7).
**[icon omitted: rightarrow] / [icon omitted: downarrow_hlt] (Expand/Collapse)**
Show or hide the customizable pressure curve.

**Custom Curve**
By default this is a straight line with positive slope such that
increased pressure results in a larger brush spacing.

For the curve controls see: [Curve widget](../../interface/controls/templates/curve.md#^rst-ead66f21540f0584).

**:Airbrush:**
Flow of the brush continues as long as the mouse click is held (spray),
determined by the *Rate* setting.

Reference anchor: `bpy.types.Brush.rate`. ^rst-477d9d5d7c8b6519

**Rate**
Interval for how frequent the brush is applied during the stroke.
**:Anchored:**
Creates a single dab at the brush location.
Clicking and dragging will resize the dab diameter.

Reference anchor: `bpy.types.Brush.use_edge_to_edge`. ^rst-610d8bc3d84445ae

**Edge to Edge**
The brush location and orientation are determined by a two point circle,
where the first click is one point, and dragging places the second point, opposite from the first.
**:Line:**
Clicking and dragging lets you define a line in screen space.
The line dabs are separated by *Spacing*, similar to space strokes.
With **Alt** the line stroke is constrained to 45 degree increments.
**:Curve:**
Defines the stroke curve with a Bézier curve (dabs are separated according to *Spacing*).
This Bézier curve is stored in Blender as a "Paint Curve" data-block.

Use **Ctrl-RMB** to create the initial control point of the curve.

**Paint Curves**
Paint Curves are reusable and can be stored and selected by using the [ui-data-block](../../interface/controls/templates/data_block.md#^rst-00f0f25bd9d2ab5a) menu.

Reference anchor: `bpy.ops.paintcurve.new`. ^rst-fdde660672157ea5

    - **Add Points**
You can define additional curve control points by using **Ctrl-RMB**.
The handles can be defined by dragging the mouse.
The stroke flows in the direction of the first control point to the second control point, and so on.
    - **Transforming Points**
The control points and handles can be dragged with **RMB** (In right click select with **LMB**).
To make sure that the handles of a control point are symmetrical,
drag them using **Shift-RMB**.
A few transform operators are supported such as moving
(**G**), rotating (**R**) and scaling (**S**).

Reference anchor: `bpy.ops.paintcurve.select`. ^rst-cbecf77ff42c6cc1

    - **Selection**
The handles can be selected individually by using **LMB** (In right click select with **RMB**),
extend the selection by **Shift-LMB** and deselect/select all by using **A**.

Reference anchor: `bpy.ops.paintcurve.delete_point`. ^rst-bd8020d412f56bb0

    - **Delete Points** **X**
To delete a curve point, use **X**.

Reference anchor: `bpy.ops.paintcurve.draw`. ^rst-cc2fc1425737b1cf

**Draw Curve **Return****
To confirm and execute the curved stroke,
press **Return** or use the Draw Curve button.
Alternatively, **Ctrl-LMB** can be used to execute the stroke (In right click select with **LMB**).

Reference anchor: `bpy.types.Brush.use_scene_spacing`. ^rst-58fa5ea28c1479f7

**Spacing Distance **Sculpt Mode Only****
Method used to calculate the distance to generate a new brush step.

**:View:**
Calculates the brush spacing relative to the view.
**:Scene:**
Calculates the brush spacing relative to all three dimensions of the scene using the stroke location.
This avoids artifacts when sculpting across curved surfaces and keeps the spacing much more consistent.

Reference anchor: `bpy.types.Brush.use_space_attenuation`. ^rst-e4820858144feb87

**Adjust Strength for Spacing**
Keep the brush strength consistent, even if the spacing changes.
Available for the *Space*, *Line*, and *Curve* stroke methods.

Reference anchor: `bpy.types.Brush.dash_ratio`. ^rst-b8d291572844ee8f

**Dash Ratio**
Ratio of samples in a cycle that the brush is enabled.
This is useful to create dashed lines in texture paint or stitches in Sculpt Mode.
Available for the *Space*, *Line*, and *Curve* stroke methods.

Reference anchor: `bpy.types.Brush.dash_samples`. ^rst-4c06b63786a1ace2

**Dash Length**
Length of a dash cycle measured in stroke samples.
This is useful to create dashed lines in texture paint or stitches in Sculpt Mode.
Available for the *Space*, *Line*, and *Curve* stroke methods.

Reference anchor: `bpy.types.Brush.jitter`. ^rst-8375ce5bbff8c927

**Jitter**
Jitter the position of each step in the brush stroke.

Reference anchor: `bpy.types.Brush.use_pressure_jitter`. ^rst-d104b6513ef8d1ab

**[icon omitted: stylus_pressure] (Jitter Pressure)**
Brush *Jitter* can be affected by enabling the pressure sensitivity icon,
if you are using a [Graphics Tablet](../../getting_started/configuration/hardware.md#^rst-a2c3c080c225cce7).
**[icon omitted: rightarrow] / [icon omitted: downarrow_hlt] (Expand/Collapse)**
Show or hide the customizable pressure curve.

**Custom Curve**
By default this is a straight line with positive slope such that
increased pressure results in more jitter of the brush positions.

For the curve controls see: [Curve widget](../../interface/controls/templates/curve.md#^rst-ead66f21540f0584).

Reference anchor: `bpy.types.Brush.jitter_unit`. ^rst-a1d40915fb519b4f

**Jitter Unit**
Controls how the brush *Jitter* is measured.

**:View:**
The *Jitter* is relative to the view direction i.e. "screen space".
**:Scene:**
The *Jitter* is measured relative to all three dimensions of the scene.
The unit type and scaling can be configured in the [Scene Units](../../scene_layout/scene/properties.md#^rst-03bd01ab13ee4458).

Reference anchor: `bpy.types.Brush.input_samples`. ^rst-dde092cacacc0612

**Input Samples**
Recent mouse locations (input samples) are averaged together to smooth brush strokes.

Reference anchor: `bpy.types.Brush.use_unified_input_samples`. ^rst-f75545ad4765e6ce

**[icon omitted: brushes_all] Use Unified Input Samples**
Use the shared brush *Input Samples* value for this brush.

Reference anchor: `bpy.types.Brush.use_smooth_stroke`. ^rst-68fb589ed79ac8c0

## Stabilize Stroke

Section anchor. ^rst-d9c3b0b5c6d39645

*Stabilize Stroke* makes the stroke lag behind the cursor
and creates a smoothed curve to the path of the cursor.
This can be enabled pressing **Shift S** or by clicking the checkbox found in the header.

Reference anchor: `bpy.types.Brush.smooth_stroke_radius`. ^rst-5f3a498fbfe5113e

**Radius**
Minimum distance from the last point before the stroke continues.

Reference anchor: `bpy.types.Brush.smooth_stroke_factor`. ^rst-11dd06e1d3159130

**Factor**
A smooth factor, where higher values result in smoother strokes but the drawing sensation
feels like as if you were pulling the stroke.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/brush/stroke.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/brush/stroke.html)
