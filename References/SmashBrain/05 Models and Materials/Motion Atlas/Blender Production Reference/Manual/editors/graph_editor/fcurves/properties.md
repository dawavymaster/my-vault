---
title: "F-Curve Properties"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/graph_editor/fcurves/properties.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/graph_editor/fcurves/properties.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/graph_editor/fcurves/properties.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# F-Curve Properties

Section anchor. ^rst-07862d963a34a034

## Active F-Curve

Section anchor. ^rst-bb81f3312375c345

**UI reference**
:Panel:     **Sidebar region → F-Curve → Active F-Curve**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_fcurves_sidebar_curve_active-fcurve-panel.png).
Active F-Curve panel.

This panel displays properties for the active F-Curve.

**Channel Name**
The name of the property that's animated by the curve.

Reference anchor: `bpy.types.FCurve.data_path`. ^rst-cf875065fd406092

**Data Path**
The programmatic path to the property.

Reference anchor: `bpy.types.FCurve.array_index`. ^rst-ef9f139695cbf0f0

**RNA Array Index**
The index into the property, for multi-value properties. As an example, the Location
property has three values (X, Y and Z), which means it can have three different curves
with indices 0, 1 and 2.

Reference anchor: `bpy.types.FCurve.color_mode`. ^rst-a7f1c0a3603239d3

**Display Color**
How to determine the color of the F-Curve in the Graph editor.

**:Auto Rainbow:**
Assigns a unique color to each curve that uses this setting.
**:Auto XYZ to RGB:**
Detects curves that animate an X/Y/Z coordinate and colors them red/green/blue accordingly.
**:User Defined:**
Lets you choose the color yourself.

Reference anchor: `bpy.types.FCurve.auto_smoothing`. ^rst-0ff96848b9d62e75

**Handle Smoothing**
How to compute the [Bézier handles](properties.md#^rst-8339f611ce5b3fd2)
when using the *Automatic* or *Auto Clamped* handle type.

**:None:**
Only directly adjacent key values are considered when computing the handles.

This older method is very simple and predictable, but it can only produce
truly smooth curves in the most trivial cases. Notice that the red curve
in the image above has a few kinks in the middle.
**:Continuous Acceleration:**
A system of equations is solved in order to avoid or minimize jumps in acceleration
at every keyframe.

It produces much smoother curves out of the box, but necessarily means that
any changes in the key values may affect interpolation over a significant stretch
of the curve; although the amount of change decays exponentially with distance.
This change propagation is stopped by any key with *Free*, *Aligned*, or *Vector*
handles, as well as by extremes with *Auto Clamped* handles.

The mode also tends to overshoot and oscillate more with fully *Automatic* handles
in some cases (see the image above). So it is recommended to use *Auto Clamped* by default,
and only switch to *Automatic* handles in places where this is desired behavior.
That effect can also be reduced by adding in-between keys.

**Tip**
Considering the upsides and downsides of each mode, *Continuous Acceleration* should be
better suited for limited animation, which uses a small number of interpolated keys with
minimal manual polish. In case of highly polished high key rate animation, the benefits of
smoothing may not outweigh the workflow disruption from more extensive change propagation.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_fcurves_sidebar_curve_auto-smoothing.png).
> Figure option: :align: center
Handle smoothing mode comparison.

## Active Keyframe

Section anchor. ^rst-a0d3a54b01e6e7b3

**UI reference**
:Panel:     **Sidebar region → F-Curve → Active Keyframe**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_fcurves_sidebar_curve_active-keyframe-panel.png).
Active Keyframe panel.

Reference anchor: `bpy.types.Keyframe.interpolation`. ^rst-23e81bcf065886b1

Reference anchor: `editors-graph-fcurves-settings-interpolation`. ^rst-b9a668cb50516849

**Interpolation**
The [Interpolation](../../../glossary/index.md#^rst-9afe58120d5209e1) to use between the active keyframe and the next.

### Interpolation
**:Constant:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_fcurves_introduction_constant.png).
> Figure option: :align: right
> Figure option: :width: 300px
Constant.

The curve holds the value until the next keyframe, producing a stair step effect with
very abrupt changes.
Normally only used during the initial "blocking" stage in pose-to-pose animation workflows.

**:Linear:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_fcurves_introduction_linear.png).
> Figure option: :align: right
> Figure option: :width: 300px
Linear.

The curve goes from one keyframe to the next in a straight line, which prevents abrupt
changes in value but not in speed. By creating two keyframes with Linear interpolation
and [extrapolation](../channels/editing.md#^rst-51b174f98c286940), you can easily make a straight
line curve that goes on forever.

**:Bézier:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_fcurves_editing_clean1.png).
> Figure option: :align: right
> Figure option: :width: 300px
Bézier.

The default interpolation, which is smooth in both values and speed.

**Note**
F-Curves for properties that only accept discrete values will always have a stair step pattern,
no matter which option you chose.

### Easing (by strength)
A set of interpolations that specialize in accelerating or decelerating an value,
"easing" it from a stationary into a moving state or vice versa.

**See also**
For more info and a few live demos,
see [easings.net ](https://easings.net) and
[Robert Penner's Easing Functions ](https://robertpenner.com/easing).

### Dynamic Effects
These additional easing types imitate (fake) physics-based effects like bouncing.

**Back**
With *Ease In*, the value first moves away from the target and then shoots towards it.
With *Ease Out*, it goes towards the target, overshoots it, and then returns.

**Back**
The size and direction (i.e. above/below the curve) of the overshoot.

**Bounce**
Makes the value bounce a few times with exponential decay,
like a tennis ball that was dropped on the floor.

**Elastic**
Makes the value overshoot the target, then rebound and undershoot it,
then overshoot it again... with ever-decreasing intensity until it eventually settles.

**Amplitude**
How far the value initially overshoots its target.
**Period**
How much time there is between each oscillation.

Reference anchor: `editors-graph-fcurves-settings-easing`. ^rst-6b732e008590281b

**Easing**
This option only applies to the *Easing* and *Dynamic Effects* categories above.

**:Automatic Easing:**
Automatically pick the most commonly used type: *Ease In* when using one of the *Easing* interpolations,
and *Ease Out* when using one of the *Dynamic Effects*.
**:Ease In:**
The value accelerates, moving slowly at the beginning of the curve segment and speeding up towards the end.
**:Ease Out:**
The value decelerates, moving quickly at the beginning of the curve segment and slowing down towards the end.
**:Ease In Out:**
The value moves slowly in the beginning, speeds up towards the middle, and slows down again towards the end.

Reference anchor: `bpy.types.Keyframe.co_ui`. ^rst-04125293bdc81cf2

**Key Frame**
The frame of the active keyframe.
**Value**
The value of the active keyframe.

Reference anchor: `bpy.types.Keyframe.handle_left_type`. ^rst-8467d48fd91f3ba0

Reference anchor: `bpy.types.Keyframe.handle_right_type`. ^rst-e748a037b86c8881

Reference anchor: `editors-graph-fcurves-settings-handles`. ^rst-8339f611ce5b3fd2

**Left/Right Handle Type**
When the keyframe's interpolation is set to *Bézier*, the shape of the curve around it is
influenced by its handles. Each handle has its own type which determines if (and how) Blender
positions it automatically, and if not, how much freedom you have in positioning it manually.

You can change the handles' types in multiple ways: using these dropdowns in the Sidebar;
through the menu **Key → Handle Type**; or by pressing **V** and selecting from the popup menu.

If you want to change an automatic handle's position, just drag it;
you don't need to manually change its type first.

**:Automatic:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_fcurves_introduction_auto.png).
> Figure option: :align: right
> Figure option: :width: 300px
Auto handles.

Automatic handles that produce smooth curves.

**:Auto Clamped:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_fcurves_introduction_autoclamped.png).
> Figure option: :align: right
> Figure option: :width: 300px
Auto clamped handles.

Automatic handles clamped to prevent overshoots and
changes in the curve direction between keyframes (S-shapes).

**:Vector:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_fcurves_introduction_vector.png).
> Figure option: :align: right
> Figure option: :width: 300px
Vector handles.

Automatic handles that produce straight curve segments (like linear interpolation).

**:Aligned:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_fcurves_introduction_aligned.png).
> Figure option: :align: right
> Figure option: :width: 300px
Aligned handles.

Manual handles, which are however locked together to always point in opposite directions.
This results in a curve that is always smooth at the control point.

**:Free:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_fcurves_introduction_free.png).
> Figure option: :align: right
> Figure option: :width: 300px
Free handles.

Manual handles that can be moved independently, and thus can result in a sharp change of direction.

Reference anchor: `bpy.types.Keyframe.handle_left`. ^rst-c112276b8677010e

Reference anchor: `bpy.types.Keyframe.handle_right`. ^rst-7eb70c881f596c21

**Frame, Value**
The frame and value for the left/right handle of the active keyframe.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/graph_editor/fcurves/properties.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/graph_editor/fcurves/properties.html)
