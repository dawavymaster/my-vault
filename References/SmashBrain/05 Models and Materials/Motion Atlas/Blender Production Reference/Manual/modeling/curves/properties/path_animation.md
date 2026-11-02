---
title: "Path Animation"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/curves/properties/path_animation.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves/properties/path_animation.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves/properties/path_animation.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `curve-path-animation`. ^rst-45b82a592a23f1e7

# Path Animation

Section anchor. ^rst-c5959d179ba83e9e

The *Path Animation* settings can be used to determine how child objects move along a certain path.

**Note**
This feature is deprecated, but still available.
A more future-proof method is the [Follow Path Constraint](../../../animation/constraints/relationship/follow_path.md).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_path-animation_panel.png).
> Figure option: :align: center
Path Animation panel.

Reference anchor: `bpy.types.Curve.path_duration`. ^rst-a5a19ce1876f6194

**Frames**
The number of frames that are needed to traverse the path,
defining the maximum value for the *Evaluation Time* setting.

Reference anchor: `bpy.types.Curve.eval_time`. ^rst-f9be13caed41d821

**Evaluation Time**
Parametric position along the length of the curve that object following it should be at
(the position is evaluated by dividing by the *Frames* value).
By default, it is linked to the global frame number,
but could be keyframed to give more control over the path animation.

Reference anchor: `bpy.types.Curve.use_path_clamp`. ^rst-243b5e6ffcde1453

**Clamp**
Clamp the curve path children so they can't travel past the start/end point of the curve.

Reference anchor: `bpy.types.Curve.use_path_follow`. ^rst-acfe40f619a80bdf

**Follow**
Make the curve path children rotate along the curvature of the path.

## Example

Section anchor. ^rst-a37ba6ac016c5cef

This example shows you how setup a *Path Animation*.

1. Add an object you want to animate and a path along which this object will move.
    In this example it's the *Monkey* and the *Bézier Circle*.
1. To parent the monkey to the Bézier circle, first select the monkey then the curve
    (so that the curve is the active object), press **Ctrl-P** and select *Follow Path*.
    It will automatically animate *Evaluation Time* and activate *Follow* option
    in the *Path Animation* panel.
1. Select the monkey and
    [Clear Origin](../../../scene_layout/object/editing/clear.md) to reset its offset.
1. You can change the orientation of the monkey by changing
    the [Tracking Axis](../../../scene_layout/object/properties/relations.md).

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_path-animation_example-1.png).
Monkey parented to the Bézier Circle.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_path-animation_example-2.png).
The final result.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves/properties/path_animation.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/curves/properties/path_animation.html)
