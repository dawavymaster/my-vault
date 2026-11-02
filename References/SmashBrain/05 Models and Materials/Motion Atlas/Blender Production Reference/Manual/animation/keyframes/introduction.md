---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/keyframes/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/keyframes/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/keyframes/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Introduction

Section anchor. ^rst-f9f3ac60d58e51b9

A *Keyframe* is simply a marker of time which stores the value of a property.

For example, a Keyframe might define that the horizontal position of a cube is at 3 m on frame 1.

The purpose of a Keyframe is to allow for interpolated animation, meaning, for example,
that the user could then add another key on frame 10, specifying the cube's horizontal position at 20 m,
and Blender will automatically determine the correct position of the cube for all the frames between frame 1 and 10
depending on the chosen interpolation method (e.g. Linear, Bézier, Quadratic, etc.).

An overview of existing keyframes can be seen via the [Dope Sheet](../../editors/dope_sheet/index.md) editor.

## Visualization

Section anchor. ^rst-131ea4e498e6e97e

There are some important visualization features in the 3D Viewport that can help animation.

When the current frame is a keyframe for the current active object, the name of this object
(shown in the upper left corner of the 3D Viewport) turns yellow.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_keyframes_introduction_visualization.png).
> Figure option: :align: center
Top: Current frame is a keyframe for Cube. Bottom: Current frame isn't a keyframe.

## Interpolation

Section anchor. ^rst-94744e677dd4a8d2

Keyframe interpolation is represented and controlled by
[animation curves](../../editors/graph_editor/fcurves/introduction.md),
also known as [F-Curves](../../glossary/index.md#^rst-b33836e54ba2335d). These curves can be viewed and modified
via the [Graph Editor](../../editors/graph_editor/index.md).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_keyframes_introduction_curves.png).
> Figure option: :align: center
Constant, Linear, Quadratic and Bézier interpolation, with Linear extrapolation.

The X axis of the curve corresponds to time, while Y represents the value of the property.
Keyframes themselves define points of the curve, while interpolation is controlled by additional parameters.

The [Interpolation Mode](../../editors/graph_editor/fcurves/properties.md#^rst-b9a668cb50516849) is the main setting
that specifies for each keyframe how the curve is interpolated from that key to
the next one. There are a number of modes with fixed shapes,
e.g. *Constant*, *Linear*, *Quadratic* etc, and a free form *Bézier* mode.

[Extrapolation](../../editors/graph_editor/channels/editing.md#^rst-9db375b45f573841) specifies how
the curve extends before the first, and after the last keyframe.
The main available choices are *Constant* and *Linear*;
it is also possible to configure the curve to loop.

*Bézier* interpolation is controlled by handles, which have
a [handle type](../../editors/graph_editor/fcurves/properties.md#^rst-8339f611ce5b3fd2) and position.
The position of *Free* and *Aligned* handles must be set manually from the Graph editor,
while *Vector*, *Automatic* and *Auto Clamped* handles are computed automatically from
keyframe values.

Interpolation, Extrapolation and Handle Type can also be changed from
the [Dope Sheet](../../editors/dope_sheet/index.md) editor.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_fcurves_sidebar_curve_auto-smoothing.png).
> Figure option: :align: center
Handle smoothing modes. Red: *None*, Green: *Continuous Acceleration*.

The method how the three automatic handle types are computed is controlled by
the per-curve [Auto Handle Smoothing](../../editors/graph_editor/fcurves/properties.md#^rst-0ff96848b9d62e75) setting.
The *None* mode resembles how most other software works and only considers the values
of the immediately adjacent keys. The *Continuous Acceleration* mode considers the shape
of the whole curve, which produces smoother results out of the box, but means that changes
in one key affect interpolation over a larger section of the curve; it also tends to
overshoot more with *Automatic* handles.

Reference anchor: `keyframe-type`. ^rst-5e9050e08f13ade5

## Keyframe Types

Section anchor. ^rst-568788f4b44dd68d

For visually distinguishing regular keyframes from different animation events or
states (extremes, breakdowns, or other in-betweens)
there is the possibility of applying different colors on them for visualization.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_keyframes_introduction_types.webp).
> Figure option: :align: right
Left: not selected; Right: selected.

**Keyframe (white / yellow diamond)**
Normal keyframe.
**Breakdown (small cyan diamond)**
Breakdown state. e.g. for transitions between key poses.
**Moving Hold (dark gray / orange diamond)**
A keyframe that adds a small amount of motion around a holding pose.
In the Dope Sheet it will also display a bar between them.
**Extreme (big pink diamond)**
An 'extreme' state, or some other purpose as needed.
**Jitter (tiny green diamond)**
A filler or baked keyframe for keying on ones, or some other purpose as needed.
**Generated (dark diamond)**
A key generated by some tool, for example [Copy Global Transform: Fix to Camera](../../editors/3dview/animation/copy_global_transform.md#^rst-9845543bc46e5432). This keyframe type indicates
to Blender and add-ons that it is safe to remove and re-generate them, so be
careful when manually marking your hand-made animation with this type.

Reference anchor: `keyframe-handle-display`. ^rst-4978b91b98575e15

## Handles & Interpolation Mode Display

Section anchor. ^rst-a6204de1e652fb14

Dope Sheet can display the Bézier handle type associated with the keyframe,
and mark segments with non-Bézier interpolation.
This facilitates basic editing of interpolation without the use of the Graph Editor.

The icon shape represents the type of the [Bézier Handles](../../editors/graph_editor/fcurves/properties.md#^rst-8339f611ce5b3fd2)
belonging to the keyframe.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_keyframes_introduction_interpolation.png).
> Figure option: :align: right
From top: summary, Bézier, linear.

**Table — structured rows**
**Row 1**
**Column 1:**
Circle
**Column 2:**
Auto Clamped (default)
**Row 2**
**Column 1:**
Circle With Dot
**Column 2:**
Automatic
**Row 3**
**Column 1:**
Square
**Column 2:**
Vector
**Row 4**
**Column 1:**
Clipped Diamond
**Column 2:**
Aligned
**Row 5**
**Column 1:**
Diamond
**Column 2:**
Free

If the handles of a keyframe have different types,
or in case of summary rows representing multiple curves,
out of the available choices the icon that is furthest down the list is used.
This means that if a grouped row uses a circle icon,
it is guaranteed that none of the grouped channels have a non-auto key.

Horizontal green lines mark the use of
non-Bézier [Interpolation](../../editors/graph_editor/fcurves/properties.md#^rst-b9a668cb50516849).
The line is dimmed in summary rows if not all grouped channels have the same interpolation.

Display of this information can be disabled via the *Show Handles and Interpolation*
option of the Dope Sheet's [View Menu](../../editors/dope_sheet/navigating.md#^rst-21f065ed82f27cbc).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/keyframes/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/keyframes/introduction.html)
