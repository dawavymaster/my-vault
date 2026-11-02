---
title: "Draw Brushes"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modes/draw/brushes/draw.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/brushes/draw.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/brushes/draw.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Draw Brushes

Section anchor. ^rst-dd2005c5a2f6a971

**UI reference**
:Mode:      Draw Mode
:Brush:     **Asset Shelf → Draw**
The Draw brush allows you to draw free-hand strokes.

Reference anchor: `grease-pencil-draw-common-options`. ^rst-1305a35d4fff29ef

## Brush Settings

Section anchor. ^rst-3a6dd85358d522db

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_draw_settings.png).
> Figure option: :width: 275px
> Figure option: :align: right
**Material**
Data-block selector for the [material](../../../materials/index.md).

**Size**
The diameter of the brush in pixels.

**F** allows you to change the brush size interactively by dragging the pointer or
by typing a number then confirm.

**[icon omitted: stylus_pressure] (Size Pressure)**
Adjusts the brush size based on the stylus pressure when using a [Graphics Tablet](../../../../getting_started/configuration/hardware.md#^rst-a2c3c080c225cce7).
The gradient of the pressure can be customized using
the [curve widget](../../../../interface/controls/templates/curve.md).

**Strength**
Control the stroke transparency (alpha).
From fully transparent (0.0) to fully opaque (1.0).

You can change the brush strength interactively by pressing **Shift-F**
in the 3D Viewport and then moving the pointer and then **LMB**.
You can also enter the size numerically.

**[icon omitted: stylus_pressure] (Strength Pressure)**
Adjusts the strength based on the stylus pressure when using a [Graphics Tablet](../../../../getting_started/configuration/hardware.md#^rst-a2c3c080c225cce7).
The gradient of the pressure can be customized using
the [curve widget](../../../../interface/controls/templates/curve.md).

Reference anchor: `bpy.types.BrushGpencilSettings.stroke_type`. ^rst-bfe1f55046263d0b

**Stroke Mode**
Defines which part of the Grease Pencil material is affected when drawing.

**:Stroke:**
Applies only the stroke (outline) component of the material.
The fill is not created or modified.
**:Fill:**
Applies only the fill component of the material.
No stroke outline is drawn.
**:Both:**
Applies both the stroke and fill components of the material
when creating or editing strokes.

Reference anchor: `bpy.types.BrushGpencilSettings.caps_type`. ^rst-6bd8efff99a780e9

**Caps Type**
The shape of the start and end of the stroke.

- :Round: Strokes start and stop with a curved shape.
- :Flat: Strokes start and stop with a straight cutoff.

### Advanced

Section anchor. ^rst-68743be251703051

**Spacing**
Controls the minimum spacing between points in the stroke as a percentage of
the brush size.

A lower spacing is useful when doing fast movements. Normally this would generate
less samples and lead to a larger spacing between points. When the spacing percentage
is lowered, more points are generated to ensure the minimum spacing.

When drawing slowly, the point density is usually already high. In this case the
spacing setting doesn't add new points. It only ensures a minimum spacing and won't
remove points.

Reference anchor: `bpy.types.BrushGpencilSettings.active_smooth_factor`. ^rst-14ba74c468765827

**Active Smooth**
The number of smoothing iterations to apply to the stroke while drawing.

Reference anchor: `bpy.types.BrushGpencilSettings.angle`. ^rst-f56955e98c100a2b

**Angle**
Direction of the input device that gives the maximum thickness to the stroke (0° for horizontal).

Reference anchor: `bpy.types.BrushGpencilSettings.angle_factor`. ^rst-0da04b417f9ecf3c

**Factor**
Amount of thickness reduction when the stroke is perpendicular to the *Angle* value.

Reference anchor: `bpy.types.BrushGpencilSettings.hardness`. ^rst-ce5410df8612bd60

**Hardness**
Amount of transparency (alpha) to apply from the border of the point to the center.
Works only when the brush is using stroke materials of *Dot* or *Box* style.

Reference anchor: `bpy.types.BrushGpencilSettings.aspect`. ^rst-26c3be3d0b482f4a

**Aspect X, Y**
Controls the width and height of the alpha gradient.

### Stroke

Section anchor. ^rst-1bb7698ca1bea147

Reference anchor: `bpy.types.BrushGpencilSettings.use_settings_postprocess`. ^rst-0d761d23024e4749

#### Post-Processing

Section anchor. ^rst-f15c725dd1a4f205

Post-processing methods that are executed on the strokes
when you finished drawing, right after releasing the **LMB** or **Pen** tip.
You can toggle the use of post-processing using the checkbox in the section panel header.

Reference anchor: `bpy.types.BrushGpencilSettings.pen_smooth_factor`. ^rst-43b1a1eac70cb5d4

**Smooth**
Strength of smoothing process on the points location along the stroke.

Reference anchor: `bpy.types.BrushGpencilSettings.pen_smooth_steps`. ^rst-079243653eee162e

**Iterations**
The number of smoothing iterations to apply to the stroke.

Reference anchor: `bpy.types.BrushGpencilSettings.pen_subdivision_steps`. ^rst-91e1d2261108085c

**Subdivisions**
Number of subdivisions to apply to newly created strokes.

Reference anchor: `bpy.types.BrushGpencilSettings.simplify_factor`. ^rst-8af068e65f2de623

**Simplify**
Reduces final points numbers in the stroke with an adaptive algorithm.

Reference anchor: `bpy.types.BrushGpencilSettings.use_trim`. ^rst-2d3718249d98219a

**Trim Strokes End**
Automatically trim intersection strokes ends.

Reference anchor: `bpy.types.BrushGpencilSettings.use_settings_outline`. ^rst-1d153d36e1f67abc

Reference anchor: `bpy.types.BrushGpencilSettings.material_alt`. ^rst-bdf1e73e1e6e2c4a

Reference anchor: `bpy.types.BrushGpencilSettings.outline_thickness_factor`. ^rst-c96e8079bbe5ea81

**Outline**
Activate the conversion of the newly created stroke to its outline.

**Material**
Material used for outline stroke.
**Thickness**
Thickness used for outline stroke.

Reference anchor: `bpy.types.BrushGpencilSettings.curve_type`. ^rst-566933f904af352a

**Curve Type**
The type of curve used to interpolate between stroke points when drawing.

**:Catmull Rom:**
Creates a smooth interpolating curve that passes through all points,
producing natural-looking strokes.
**:Poly:**
Connects points with straight line segments without smoothing.
**:Bézier:**
Generates a smooth curve using Bézier interpolation,
allowing for more controlled and rounded stroke shapes.
**:NURBS:**
Uses Non-Uniform Rational B-Splines for smooth curves,
suitable for precise and mathematically defined shapes.

Reference anchor: `bpy.types.BrushGpencilSettings.conversion_threshold`. ^rst-6289adbdad3c16b5

**Threshold**
The minimum distance between points required when converting strokes.

Points closer than this distance are merged or ignored during conversion,
reducing the number of points and simplifying the resulting curve.

Reference anchor: `bpy.types.BrushGpencilSettings.use_settings_random`. ^rst-5ed8f8e44b6c01ca

#### Randomize

Section anchor. ^rst-a85e6193c612ae8e

Adds randomness to the position of the points along the stroke.
You can toggle the use of Randomize using the checkbox in the section panel header.

Reference anchor: `bpy.types.BrushGpencilSettings.use_stroke_random_radius`. ^rst-04fe299a45158023

Reference anchor: `bpy.types.BrushGpencilSettings.use_random_press_radius`. ^rst-6eb7bd373fb91402

Reference anchor: `bpy.types.BrushGpencilSettings.random`. ^rst-aaaa48f05c81519e

**Radius**
The amount of randomness to apply using the pressure of the input device.

Reference anchor: `bpy.types.BrushGpencilSettings.use_stroke_random_strength`. ^rst-5a5133195d5ce6b0

Reference anchor: `bpy.types.BrushGpencilSettings.use_random_press_strength`. ^rst-243e8ad1018b14f0

Reference anchor: `bpy.types.BrushGpencilSettings.random_strength`. ^rst-d6f8ce8b754718ad

**Strength**
The amount of randomness to apply to the stroke strength value (alpha).

Reference anchor: `bpy.types.BrushGpencilSettings.use_stroke_random_uv`. ^rst-8cf064922685e3e6

Reference anchor: `bpy.types.BrushGpencilSettings.use_random_press_uv`. ^rst-aacfcd2a31d43238

Reference anchor: `bpy.types.BrushGpencilSettings.uv_random`. ^rst-df1347b3d9ced7aa

**UV**
The amount of randomness to apply to the UV rotation.

Reference anchor: `bpy.types.BrushGpencilSettings.use_stroke_random_hue`. ^rst-6f39a4d976c01677

Reference anchor: `bpy.types.BrushGpencilSettings.use_random_press_hue`. ^rst-93dac15f24d05ca8

Reference anchor: `bpy.types.BrushGpencilSettings.random_hue_factor`. ^rst-d4e6b54113f091f7

Reference anchor: `bpy.types.BrushGpencilSettings.use_stroke_random_sat`. ^rst-eafd5e98fb356203

Reference anchor: `bpy.types.BrushGpencilSettings.use_random_press_sat`. ^rst-18652023e0dd4fbc

Reference anchor: `bpy.types.BrushGpencilSettings.random_saturation_factor`. ^rst-8723061c5e0dad3f

Reference anchor: `bpy.types.BrushGpencilSettings.use_stroke_random_val`. ^rst-caba5457f718036d

Reference anchor: `bpy.types.BrushGpencilSettings.use_random_press_val`. ^rst-909bd53e0a08a9a0

Reference anchor: `bpy.types.BrushGpencilSettings.random_value_factor`. ^rst-06c8d3cf41294c6e

**Hue, Saturation, Value**
Randomizes the hue, saturation, and value of the stroke's [Color](../tool_settings/color.md#^rst-666e6b23ef8f6cc3).

Reference anchor: `bpy.types.BrushGpencilSettings.use_jitter_pressure`. ^rst-ca529a4fecd3d391

Reference anchor: `bpy.types.BrushGpencilSettings.pen_jitter`. ^rst-3cdae4724570ed82

**Jitter**
The amount of jittering to add to the stroke.

### Common Options
**[icon omitted: gp_select_strokes] Stroke Random**
Use randomness only at stroke level.

**[icon omitted: stylus_pressure] Use Pressure**
Uses the stylus pressure to control how strong the effect is.
The gradient of the pressure can be customized using
the [curve widget](../../../../interface/controls/templates/curve.md).

Reference anchor: `bpy.types.BrushGpencilSettings.use_settings_stabilizer`. ^rst-b457b8db5aa7e400

#### Stabilize Stroke

Section anchor. ^rst-9e572a188379c19e

*Stabilize Stroke* helps to reduce jitter of the strokes while drawing by
delaying and correcting the location of points.
You can toggle the use of *Stabilize Stroke* using the checkbox in the section panel header.

**Radius**
Minimum distance from the last point before the stroke continues.
**Factor**
A smooth factor, where higher values result in smoother strokes but the drawing sensation
feels like as if you were pulling the stroke.

### Cursor

Section anchor. ^rst-bc1ff6e87d14b8da

The cursor can be disabled by toggling the checkbox in the *Cursor* header.

Reference anchor: `bpy.types.BrushGpencilSettings.show_lasso`. ^rst-e9684725ed09c25e

**Show Fill Color while Drawing**
Shows the brush linked material color in the viewport.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/brushes/draw.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modes/draw/brushes/draw.html)
