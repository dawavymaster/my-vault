---
title: "Editing Keyframes"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/keyframes/editing.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/keyframes/editing.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/keyframes/editing.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Editing Keyframes

Section anchor. ^rst-975ee1ede353669c

Reference anchor: `bpy.ops.anim.keyframe_insert`. ^rst-6aba5cbd2c1d1e6b

## Insert Keyframe

Section anchor. ^rst-e03b42e064487d97

**UI reference**
:Mode:      Object Mode, Pose Mode, Video Sequencer Preview
:Menu:      **Object/Pose/Strip → Animation → Insert Keyframe**
:Shortcut:  **I**
There are several methods of adding new keys. Namely:

- In the 3D Viewport and Video Sequencer Preview, pressing **I** will key properties based on the
[Default Key Channels](../../editors/preferences/animation.md#^rst-8637e5798b0c7153) User Preferences.
- When a [Keying Set](keying_sets.md) is active,
it is used instead of reading the User Preferences.
- Hovering over a property and pressing **I** or with the context menu by **RMB**
a property and choose *Insert Keyframe* from the menu.
- With the User Preference "Pie Menu on Drag" enabled, holding down **I**
and moving the cursor will bring up a pie menu to insert one of Location, Rotation, Scale, and Available.

### Auto Keyframe

Section anchor. ^rst-5ee82aa338693bb7

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_timeline_keyframes-auto.png).
Timeline Auto Keyframe.

Auto Keyframe is the record button in the *Timeline* header. Auto Keyframe adds
keyframes automatically to the set frame if the value for transform type properties changes.

See [Timeline Keyframe Control](../animation_editors.md#^rst-031ea3799e35cbd1) for more info.

Reference anchor: `bpy.ops.anim.keyframe_insert_menu`. ^rst-4353459cfb680eff

## Insert Keyframe with Keying Set

Section anchor. ^rst-4aacf77d482d2dff

**UI reference**
:Mode:      Object Mode, Pose Mode, Video Sequencer Preview
:Menu:      **Object/Pose/Strip → Animation → Insert Keyframe with Keying Set**
:Shortcut:  **K**
Insert Keyframes for specified [Keying Set](keying_sets.md),
with menu of available Keying Sets.

Reference anchor: `bpy.ops.anim.keyframe_delete`. ^rst-06ecf4358c4ac119

## Delete Keyframes

Section anchor. ^rst-d5efe3e7ad28fab0

**UI reference**
:Mode:      Object Mode, Pose Mode, Video Sequencer Preview
:Menu:      **Object/Pose/Strip → Animation → Delete Keyframes...**
:Shortcut:  **Alt-I**
There are several methods of removing keyframes:

- In the 3D Viewport or Video Sequencer Preview press **Alt-I** to remove keys from selected objects, bones or
strips on the current frame.
- When the mouse is over a value, press **Alt-I**.
- **RMB** a value and choose *Delete Keyframe* from the menu.

Reference anchor: `bpy.ops.anim.keyframe_clear`. ^rst-6d9b4a57ca89ed25

## Clear Keyframes

Section anchor. ^rst-323edbef2d95a99e

**UI reference**
:Mode:      Object Mode, Pose Mode, Video Sequencer Preview
:Menu:      **Object/Pose/Strip → Animation → Clear Keyframes...**
:Shortcut:  **Shift-Alt-I**
Removes all keyframes from the selected object, bone or strip.

## Editing Keyframes

Section anchor. ^rst-d81ef926364a42c1

Keyframes can be edited in two editors. To do so go to either
the [Graph Editor](../../editors/graph_editor/index.md)
or the [Dope Sheet](../../editors/dope_sheet/index.md).

## Examples

Section anchor. ^rst-93d4370d32519566

### Keyframe Animation

Section anchor. ^rst-65224dff667bfc0f

This example shows you how to animate a cube's location, rotation, and scale.

1. First, in the Timeline, or other animation editors, set the frame to 1.
1. With the cube selected in Object Mode, press **I** in the 3D Viewport.
    This will record the location, rotation, and scale, for the cube on frame 1.
1. Set the frame to 100.
1. Use Move **G**, Rotate **R**, Scale **S**, to transform the cube.
1. Press **I** in the 3D Viewport.

To test the animation, press **Spacebar** to play.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_keyframes_editing_keyframe-animation-examples.png).
> Figure option: :width: 600px
The animation on frames 1, 50 and 100.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/keyframes/editing.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/keyframes/editing.html)
