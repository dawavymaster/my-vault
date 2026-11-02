---
title: "Sidebar"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/nla/sidebar.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/nla/sidebar.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/nla/sidebar.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Sidebar

Section anchor. ^rst-1880f09df49a5375

## Edited Action

Section anchor. ^rst-123929a858e6c9e1

**UI reference**
:Panel:     **Sidebar → Edited Action**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_nla_sidebar_animation-data-panel.png).
Edited Action panel.

Contains settings for the object's active action. Only visible if the
[Action Track](tracks.md#^rst-57146a468a1eb415) is selected.

**Action**
A [data-block](../../interface/controls/templates/data_block.md#^rst-00f0f25bd9d2ab5a) menu where you can see, change, and clear the active action.
See also the Action Editor's [Action](../dope_sheet/modes/action.md#^rst-4fdde38f3b524bda).

**Slot**
The slot within the active action to use.

Reference anchor: `bpy.types.AnimData.action_extrapolation`. ^rst-bce70c075595a173

**Extrapolation**
Determines whether the action will influence the frames before/after its boundaries
once it has been pushed down into a strip. (As long as it's still the active action,
*Hold* is used regardless of the choice.)

**Hold**
The property values at the action's first keyframe also apply to the earlier frames
(if the strip is the first in the track). The values at its last keyframe also
apply to the later frames (up to the next strip).
**Hold Forward**
The property values at the action's last keyframe also apply to the later frames
(up to the next strip).
**Nothing**
The animated properties return to their default values outside of the strip boundaries.

Reference anchor: `bpy.types.AnimData.action_blend_type`. ^rst-789e2b3f36c8e642

**Blending**
How to combine the action's property values with those of the tracks below.

**Replace**
Overwrites the values produced by the lower tracks. If *Influence* is less than 1,
a linear interpolation between the previous and new values is used instead.
**Multiply, Subtract, Add**
Blends the action's values with those of the lower tracks using a simple calculation.
If *Influence* is less than 1, a linear interpolation between the previous values
and these calculated values is used.

$result = mix(previous, previous (+-×) value, influence)$
**Combine**
Depending on the type of each property, one of the following methods is automatically chosen:

**Axis/Angle Rotation**
$result = previous + value × influence$

This results in averaging the axis and adding the amount of rotation.
**Quaternion Rotation**
Quaternion math is applied to all four channels of the property at once:

$result = {previous} × {value} ^ {influence}$
**Proportional (Scale)**
$result = previous × (value / default) ^ {influence}$
**Others**
$result = previous + (value - default) × {influence}$

**Note**
Since this blending mode uses quaternion multiplication to calculate
the Quaternion Rotation properties, it always drives all four channels during playback,
and *Insert Single Keyframe* is forced to insert all four keys.
Other types of channels can still be keyed individually.

Reference anchor: `bpy.types.AnimData.action_influence`. ^rst-7ebb5be08ea9aa47

**Influence**
How much the action contributes to the result of the NLA stack.

## Strip

Section anchor. ^rst-24c8cc5c08d52857

**Name**
Name of the strip.

Reference anchor: `bpy.types.NlaStrip.mute`. ^rst-4ab74172ada30ee6

**Mute (checkbox)**
When unchecked, the strip will no longer contribute to the animation.
It's shown with a dotted outline to indicate this.

### Active Strip

Section anchor. ^rst-0530dfa173aaa3d1

**UI reference**
:Panel:     **Sidebar → Strip → Active Strip**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_nla_sidebar_active-strip-panel.png).
Active Strip panel.

Contains common strip properties.

**Frame Start**
The frame where the strip begins. Changing this will move the strip while
keeping its duration constant.

**Frame End**
The frame where the strip ends. Changing this will also change the *Action Clip Frame End*,
thereby cropping or extending the action. If you instead want to speed it up or slow it down,
scale it by using **Strip → Transform → Scale**
or adjusting the *Playback Scale* setting.

**Extrapolation**
See [Extrapolation](sidebar.md#^rst-bce70c075595a173).

**Blending**
See [Blending](sidebar.md#^rst-789e2b3f36c8e642).

**Blend In, Out**
How many frames it takes for the strip's influence to ramp up at the start
and wind down at the end.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_nla_sidebar_active-strip_auto-blend.png).
> Figure option: :align: right
Two strips with Auto Blend enabled.

**Auto Blend In/Out**
Calculates *Blend In/Out* automatically by looking at the strips in the track
above or below that overlap the current strip in time.

**Playback**
**Reversed**
Makes the strip play backwards.
**Cyclic Strip Time**
Whether to wrap the *Animated Strip Time* back to the start if it exceeds
the Action Clip Frame End.

Reference anchor: `bpy.types.NlaStrip.influence`. ^rst-19c62bb1bdea386d

#### Animated Influence

Section anchor. ^rst-f6f6481433a64c0e

Lets you manually specify, and animate, how strongly the strip affects the animation.
This is an alternative to using the *(Auto) Blend In/Out* settings above.

To create an influence keyframe, first type a value, then either click
**Insert Keyframe** in its context menu or press **I**
while hovering over it. You can see the keyframes in e.g. the
[Graph Editor](../graph_editor/introduction.md).

#### Animated Strip Time

Section anchor. ^rst-a8c1bbc58472ef4c

Lets you manually specify, and animate, the frame at which the underlying action
is sampled.

**Note**
Although the setting is called *Strip Time*, its value is a frame number
inside the action, not inside the strip. If you have an action going
from frame 1 to frame 50 that's referenced by a strip going from frame
101 to 150, you'd set the *Strip Time* to 1 to see the first keyframe,
not 101.

In combination with *Cyclic Strip Time*, this lets you play the
action's keyframes multiple times in a single strip.
As an example, say that the action's keyframes are between frames 1 and 50.
If you animate the strip time to instead go from 1 to 100,
the keyframes will play twice (at twice the speed).

In practice, however, it's easier to use the *Repeat* setting described below.

Reference anchor: `nla-sidebar-action-clip`. ^rst-96e9cf9e981b66f9

### Action Clip

Section anchor. ^rst-c7e28e64c710e4ce

**UI reference**
:Panel:     **Sidebar region → Strip → Action Clip**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_nla_sidebar_action-clip-panel.png).
Action Clip panel.

Contains properties specific to Action strips.

**Action**
The action referenced by the strip.

**Slot**
The slot within the action to use.

**Frame Start, End**
How much of the action to use. By adjusting these, you can crop or extend the action
(and the strip, as its *Frame End* will change accordingly).
If you extend the action, [F-Curve Extrapolation](../graph_editor/channels/editing.md#^rst-9db375b45f573841)
will kick in.

One case where these settings can be useful is in cyclic animation where the first
and last keyframes of the action have the same value (meaning this value applies for
two frames when the animation restarts). By reducing the *Frame End*, you can exclude
the last keyframe and have the value apply for only one frame instead.

**Sync Length**
Automatically sets *Frame Start/End* to the action's first/last keyframe when exiting
Tweak Mode.

**Now**
Sets *Frame Start/End* to the action's first/last keyframe.

**Playback Scale**
Makes the animation play more quickly (scale < 1) or slowly (scale > 1) than the
original action.

**Repeat**
Makes the action play multiple times.

### Action

Section anchor. ^rst-3788e9bef229f009

**UI reference**
:Panel:     **Sidebar region → Strip → Action**
See [Action Properties](../../animation/actions.md#^rst-960d299c20320239).

## Modifiers

Section anchor. ^rst-410c5aa8cca8ed40

**UI reference**
:Panel:     **Sidebar region → Modifiers**
Strip modifiers let you make non-destructive changes to all the curves inside
the strip's action.

See [F-Curve Modifiers](../graph_editor/fcurves/modifiers.md).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/nla/sidebar.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/nla/sidebar.html)
