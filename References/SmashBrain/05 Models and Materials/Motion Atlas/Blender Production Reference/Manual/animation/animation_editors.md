---
title: "Animation Editors"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/animation_editors.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/animation_editors.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/animation_editors.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

# Animation Editors

Section anchor. ^rst-cd7c80dbcb371e08

Blender provides a set of editors designed for creating, editing, and refining animation.
These editors let you work with keyframes, curves, non-linear actions, drivers,
video sequencing, and motion tracking as part of the animation pipeline.

Each editor serves a different purpose:

- The [Dope Sheet](../editors/dope_sheet/introduction.md) organizes and manipulates keyframes
across multiple objects and data-blocks.
- The [Graph Editor](../editors/graph_editor/introduction.md) provides fine control over F-Curves
to refine motion and interpolation.
- The [Nonlinear Animation (NLA) Editor](../editors/nla/introduction.md) arranges and layers animation
actions for complex sequencing.
- The [Drivers Editor](../editors/drivers_editor.md) links properties with expressions
for procedural animation.
- The [Movie Clip Editor](../editors/clip/introduction.md) supports motion tracking, mask editing,
and stabilization, which can be integrated into animation and compositing workflows.
- The [Video Sequence Editor](../editors/video_sequencer/introduction.md) (VSE) combines
rendered animations, image sequences, audio, and effects into a final movie edit.

Together, these editors form the backbone of Blender's animation system --
from quick keyframe adjustments to advanced rigging, motion editing, visual effects integration,
and final shot assembly.

This page describes features that are shared across the different animation focused editors.

Reference anchor: `playhead`. ^rst-c2e94067d7b64f52

## Playhead

Section anchor. ^rst-ead6815a92e47a88

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_timeline_cursor.png).
> Figure option: :align: right
Playhead.

The *Playhead* is the blue vertical line showing the current frame number.

It can be moved to a new position by clicking or
dragging **LMB** in the scrubbing area at the top or by
click and drag **Shift-RMB** anywhere in the timeline.

While dragging it can snap to elements of the editor in which it is dragged.
- Seconds
- Frames
- Markers
- Strips
- Keys

It is only possible to snap to elements that are visible in the editor in which the playhead is dragged.
For example having "Strips" enabled but dragging in the Graph Editor will do nothing.
Snapping can be toggled during scrubbing by holding down **Ctrl**.

Snapping to seconds or frames can have a custom increment for example snapping to every third frame.
This is always relative to the first frame of the scene and ignores the preview range.
In contrast to the other snapping options, seconds and frames will always snap to the closest position,
regardless of the snap distance set. When mixing options, the system will first try to snap to
elements that are snapped by distance. Only if no element is close enough will it snap to seconds or frames.

You can also move it in single-frame increments by pressing **Left** or **Right** or **Alt-Wheel**.
To jump to the beginning or end frame (of the ends of the preview range if that is active)
press **Shift-Left** or **Shift-Right**.

Reference anchor: `playhead-snapping`. ^rst-0f62f6c58ff5b0ce

### Snapping

Section anchor. ^rst-1cb17433831ddaf5

**UI reference**
:Menu:      **Header → Snapping**
Playhead snapping helps you position the playhead precisely when scrubbing the timeline
by snapping it to specific elements like frames, markers, or keyframes.

Reference anchor: `bpy.types.ToolSettings.use_snap_playhead`. ^rst-d831f46fa2248942

**Use Snapping**
Enables or disables snapping behavior when moving the playhead.

Reference anchor: `bpy.types.ToolSettings.playhead_snap_distance`. ^rst-bccc7a8a2622dd24

**Snap Distance**
The maximum distance (in pixels) the playhead can be from a target before snapping to it.

Reference anchor: `bpy.types.ToolSettings.snap_playhead_element`. ^rst-4891f39b81c6dee0

**Snap Target**
Specifies which elements the playhead can snap to:

- :Frames: Snap to frame intervals.
- :Seconds: Snap to second intervals.
- :Markers: Snap to timeline markers.
- :Keyframes: Snap to animation keyframes.
- :Strips: Snap to the start and end points of strips (e.g. in the Video Sequencer).

Reference anchor: `bpy.types.ToolSettings.snap_playhead_frame_step`. ^rst-79b22b6b67f0438e

**Frame Step **Frames****
The interval in frames between each snap point when using the *Frames* target.

Reference anchor: `bpy.types.ToolSettings.snap_playhead_second_step`. ^rst-e2243fb3f016d7d5

**Second Step **Seconds****
The interval in seconds between each snap point when using the *Seconds* target.

Reference anchor: `animation-editors-footer`. ^rst-e6b11d54c7141719

## Playback Controls

Section anchor. ^rst-b43372dfcad28d17

The Playback Controls region of the animation editors (such as the Timeline, Dope Sheet, Graph Editor, and NLA Editor)
contains controls and options related to playback, keying, auto keyframing, and transport.

These settings allow you to:

- Control how animations are previewed and synchronized with audio.
- Insert and manage keyframes through keying sets and auto keying.
- Navigate the timeline using playback and transport controls.
- Adjust frame ranges and preview specific segments of the animation.

The footer is shared across animation editors to provide a consistent workflow for animators,
whether they are editing keyframes, adjusting curves, or sequencing actions.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_playback_controls.png).
Reference anchor: `animation-editors-playback`. ^rst-6c6fb94a7ab009e8

### Playback

Section anchor. ^rst-2504044de4e38852

Properties for how animations are played.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_timeline_playback.png).
#### Timeline

Section anchor. ^rst-6a1521a0aba6bde0

Reference anchor: `bpy.types.Scene.sync_mode`. ^rst-80f83de06e5034e0

**Sync**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_timeline_red-fps.png).
> Figure option: :figwidth: 109px
> Figure option: :align: right
3D Viewport red FPS.

If animation playback can't keep up with the desired [Frame Rate](../render/output/properties/format.md#^rst-0f7d0b8d36df4ac8),
the actual frame rate (shown in the top left corner of the 3D Viewport) will turn red,
and the *Sync* option determines how the situation should be handled.

**:Play Every Frame:**
Play every frame, even if this results in the animation playing slower than intended.
**:Frame Dropping:**
Drop frames if playback becomes slower than the scene's frame rate.
**:Sync to Audio:**
Drop frames if playback becomes too slow to remain synced with audio.

Reference anchor: `bpy.types.Scene.lock_frame_selection_to_range`. ^rst-f24f709fd0ec32c1

**Playback -- Limit to Frame Range**
Don't allow moving the Playhead outside of the Frame Range using the mouse.

Reference anchor: `bpy.types.Scene.allow_preroll`. ^rst-1dc1787f5eb7bb7b

**Playback -- Allow Preroll**
Allows playback to continue before the *Start Frame*.

This is useful when starting playback from outside the scene frame range,
such as when scrubbing earlier frames or previewing motion that leads into the defined frame range.

This option is disabled when *Limit to Frame Range* is enabled.

Reference anchor: `bpy.types.Screen.use_follow`. ^rst-e63d5ac64a72ea52

**Playback -- Follow Current Frame**
Automatically pan the view to catch up when the Playhead goes off screen.

Reference anchor: `bpy.types.Scene.playback_loop_mode`. ^rst-066a28560aaceda1

**Loop**
Defines what happens when playback reaches the last frame.

**:Infinite:**
After the last frame, playback jumps back to the first frame and continues playing indefinitely.
**:Stop at End Frame:**
Playback stops when the last frame is reached.
**:Stop at Start Frame:**
After reaching the last frame, playback jumps to the first frame and stops.
**:Restore Frame:**
After reaching the last frame, playback stops at the frame where playback originally started.
**:Bounce:**
When the last frame is reached, playback reverses direction.

Reference anchor: `bpy.types.Scene.show_subframe`. ^rst-bd7720df15e20945

**Show -- Subframes**
Display and allow setting fractional frame values for the current frame.

#### Audio

Section anchor. ^rst-7c4b36c527a25292

**Audio -- Scrubbing**
Play bits of the sound in the animation (if there is any) while you drag the Playhead around.
**Audio -- Play Audio**
Uncheck to mute all sound.

#### Editors

Section anchor. ^rst-8c28d1b106d481c7

Reference anchor: `bpy.types.Screen.use_play`. ^rst-81a4a17d34961daf

**Play In**
Which editors to update on each animation frame. If an editor is unchecked,
it'll only be updated once playback stops (with some exceptions where it'll
update on each frame anyway). When starting playback in either the
[Graph Editor](../editors/graph_editor/introduction.md),
[Dope Sheet](../editors/dope_sheet/introduction.md) or the
[NLA Editor](../editors/nla/introduction.md),
all editors will play back regardless of the settings.
This is a feature requested by animators to easily play back all views.

#### Sequencer

Section anchor. ^rst-07628be1b93aeb4a

**Sync -- Scene Time**
See [bpy.types.WorkSpace.use_scene_time_sync](../interface/window_system/workspaces.md#^rst-02f2b67cb70f8e72).

------

**Set Start/End Frame**
Set the scene's start/end frame to the current frame.
If the Preview Range is active (see [Frame Controls](animation_editors.md#^rst-8aff2583818b0645)), that one is changed instead.

Reference anchor: `animation-editors-keying`. ^rst-3458d9f1f5a23bdc

### Keyframing

Section anchor. ^rst-f324ed587d888034

The *Keyframing* popover contains options that affect keyframe insertion.
The record button ([icon omitted: rec]) enables auto keying (see below).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_timeline_keying.png).
Reference anchor: `bpy.types.KeyingSetsAll.active`. ^rst-e4c4b490b2fa66c6

**Active Keying Set**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_timeline_keying-sets.png).
> Figure option: :align: right
Timeline Keying Sets.

A *Keying Set* is a named collection of animatable properties. If you select
one and then press **I** while not hovering over any input field,
Blender will create keyframes for the properties in that keying set.

If you don't have a keying set selected, you'll get keyframes on a default
set of properties instead (e.g. Location/Rotation/Scale for objects).

There are a number of predefined keying sets, but you can also create your own
in the [Keying Sets](keyframes/keying_sets.md#^rst-b4da3188cb83d44c) panel.

**Insert Keyframes [icon omitted: key_hlt] **I****
Insert keyframes on the current frame.
**Delete Keyframes [icon omitted: key_dehlt] **Alt-I****
Delete keyframes on the current frame.

Reference anchor: `bpy.types.ToolSettings.keyframe_type`. ^rst-a782115a05561ef0

**New Keyframes**
The [keyframe type](keyframes/introduction.md#^rst-5e9050e08f13ade5) for newly created keyframes.

Reference anchor: `bpy.types.ToolSettings.use_keyframe_cycle_aware`. ^rst-f31b1f39d3d4f7df

**Cycle Aware**
When inserting keyframes into [trivially cyclic curves](../editors/graph_editor/fcurves/modifiers.md#^rst-36e3ebcebe64764b),
special handling is applied to preserve the cycle integrity (most useful while tweaking an established cycle):

  - If a key insertion is attempted outside of the main time range of the cycle,
it is remapped back inside the range.
  - When overwriting one of the end keys, the other one is updated accordingly.

In addition, when adding a new curve into an action with a
[Manual Frame Range](actions.md#^rst-2a8cd3a6a1b5e856)
and *Cyclic Animation* enabled, the curve is automatically made cyclic with the period matching the frame range.
For convenience, this check and conversion is also done before adding the second keyframe to such a curve.

Reference anchor: `bpy.types.ToolSettings.use_keyframe_insert_auto`. ^rst-031ea3799e35cbd1

#### Auto Keying

Section anchor. ^rst-276be0b1d30e4752

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_timeline_keyframes-auto.png).
> Figure option: :align: right
Auto Keying button.

When the record button ([icon omitted: rec]) is enabled, Blender will automatically create keyframes on the current
frame whenever you transform an object or bone in the 3D Viewport (or change one of its transform properties
in the [Properties Editor](../editors/properties_editor.md)).

One special use case is to record a camera path as you fly through the scene.
See [Fly/Walk Navigation](../editors/3dview/navigate/walk_fly.md#^rst-dfb50a324a3d29c3).

**Note**
Auto Keying only works for transform properties (Location, Rotation, Scale).
It won't create a keyframe if you change, say, the color of a material --
you still have to do that manually.

Reference anchor: `bpy.types.ToolSettings.auto_keying_mode`. ^rst-a91bfead817371ad

**Mode**
- :Add & Replace: Add or replace keyframes as needed.
- :Replace: Only replace existing keyframes.

Reference anchor: `bpy.types.ToolSettings.use_keyframe_insert_keyingset`. ^rst-3a1213f32e4a01df

**Only Active Keying Set**
By default, Auto Keying will create keyframes even for properties that are not in the
[active keying set](animation_editors.md#^rst-e4c4b490b2fa66c6). Use this checkbox to change that.

Reference anchor: `bpy.types.ToolSettings.use_record_with_nla`. ^rst-048c6441f0ba127a

**Layered Recording**
Adds a new [NLA Track](../editors/nla/tracks.md) for every pass made over the animation
to allow non-destructive tweaking.

Reference anchor: `bpy.ops.screen.frame_jump`. ^rst-872d623ed20b5062

Reference anchor: `bpy.ops.screen.keyframe_jump`. ^rst-553054ddc4f2da11

Reference anchor: `bpy.ops.screen.animation_play`. ^rst-a0847c5085a8091d

Reference anchor: `animation-editors-controls`. ^rst-ee8a39e4e2ade6a5

### Transport Controls

Section anchor. ^rst-1c19b3642593eaca

These buttons are used to set the current frame and control playback.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_timeline_player-controls.png).
> Figure option: :align: right
Transport controls.

Reference anchor: `bpy.ops.screen.time_jump`. ^rst-c10fc07cb553d95c

**[icon omitted: rew] Jump to Start **Shift-Left****
Sets the Playhead to the start of the frame range.
**[icon omitted: frame_prev] Jump Backward by Delta **Ctrl-Left****
Jumps the playhead backwards by a user-configured delta.
**[icon omitted: prev_keyframe] Jump to Previous Keyframe **Up****
Moves the Playhead to the previous keyframe.
**[icon omitted: play_reverse]  Rewind **Shift-Ctrl-Spacebar****
Starts playing the animation in reverse.
**[icon omitted: play] Play **Spacebar****
Starts playing the animation.
**[icon omitted: pause] Pause **Spacebar****
Stops playing the animation.
**[icon omitted: next_keyframe] Jump to Next Keyframe **Down****
Moves the Playhead to the next keyframe.
**[icon omitted: frame_next] Jump Forward by Delta **Ctrl-Right****
Jumps the playhead forward by a user-configured delta.
**[icon omitted: ff] Jump to End **Shift-Right****
Sets the Playhead to the end of the frame range.

#### Playback Options

Section anchor. ^rst-ada575108ea3186e

The popover next to the transport controls contains settings
that determine how far the Playhead moves when using these operators.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_timeline_player-jump_delta_panel.png).
Playback Options for time jumps.

Reference anchor: `bpy.types.Scene.wrap_timeline_navigation`. ^rst-df66af440328b17c

**Wrap Timeline Navigation**
Wrap the Playhead around the active playback range when navigating beyond its boundaries.

Wrapping applies when:

  - Stepping between frames.
  - Jumping forward or backward by a specified delta.
  - Jumping between keyframes.
  - Jumping between markers.

Keyframes and markers outside the playback range are ignored when navigating.

When a [Preview Range](../editors/graph_editor/introduction.md#^rst-e7dcfd759283f4f3) is active,
its boundaries are used instead of the scene's frame range.

Reference anchor: `bpy.types.Scene.time_jump_unit`. ^rst-185294a123e0bb05

**Jump Unit**
Determines the unit used by the *Jump Forward/Backward by Delta* operators.

**:Frame:**
Jumps by a specified number of frames.
**:Second:**
Jumps by a specified amount of time in seconds. The corresponding number
of frames depends on the scene's [frame rate](../render/output/properties/format.md#^rst-0f7d0b8d36df4ac8).

Reference anchor: `bpy.types.Scene.time_jump_delta`. ^rst-bbd6c0f50b7d5179

**Delta**
The number of frames or seconds to move the Playhead when using
*Jump Forward/Backward by Delta*. The unit is determined by *Jump Unit*.

Reference anchor: `animation-editors-frame_controls`. ^rst-c10244b8c68faff6

### Frame Controls

Section anchor. ^rst-8aff2583818b0645

Reference anchor: `bpy.types.Scene.frame_current`. ^rst-fc1ca844dc6ff68e

**Current Frame **Alt-Wheel****
The number of the frame that's currently being displayed in the 3D Viewport.
This is also the location of the Playhead.

Reference anchor: `bpy.types.Scene.use_preview_range`. ^rst-7d7ef95db9862c54

**[icon omitted: preview_range] Use Preview Range**
The Preview Range is an alternative Frame Range that you can use for focusing on a
particular part of the animation. It lets you repeatedly play a short segment without
having to manually rewind or change the frame range of the entire scene.

This range only affects the preview in the 3D Viewport; it doesn't affect rendering.

The boundaries of the Preview Range are shown in dark orange. You can quickly configure
and enable it by pressing **P** and dragging a box. To disable it,
you can press **Alt-P**.

**Start, End**
The start/end frame of the scene (or the preview range, if active).

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/animation_editors.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/animation_editors.html)
