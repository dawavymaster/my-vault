---
title: "Navigating"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/video_sequencer/sequencer/navigating.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/sequencer/navigating.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/sequencer/navigating.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Navigating

Section anchor. ^rst-30254eb63e3699c9

## Header

Section anchor. ^rst-0a9b995b4d5ace45

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/video-editing_sequencer_navigating_header.png).
> Figure option: :align: center
Video Sequencer Header.

Reference anchor: `bpy.types.SpaceSequenceEditor.show_region_hud`. ^rst-e4c1a7921143e74b

### View Menu

Section anchor. ^rst-5e86b8eaf54e2dac

The View menu controls the editor's view settings.

**Toolbar **T****
Show or hide the [Toolbar](../../../interface/tool_system.md#^rst-355662d27dcee9e0).
**Sidebar **N****
Show or hide the [Sidebar](../../../interface/window_system/regions.md#^rst-c22970fcbe61abc1).
**Tool Settings**
Show or hide the settings for the currently selected tool.
**Adjust Last Operation**
Displays a pop-up panel to alter properties of the last
completed operation. See [bpy.ops.screen.redo_last](../../../interface/undo_redo.md#^rst-aef268894086f8e8).
**Channels**
Show or hide the [bpy.types.SequenceTimelineChannel](channels.md#^rst-5d1ca6ebc5b097c1).
**Playback Controls**
Show or hide the [Playback Controls](../../../animation/animation_editors.md#^rst-e6b11d54c7141719).

Reference anchor: `bpy.types.SpaceSequenceEditor.show_scrubbing_region`. ^rst-47327acacd2ed346

**Scrubbing Region**
Show a dedicated region below the timeline for scrubbing through the
entire playback range without changing the current timeline zoom level.

Like other editor regions, the Scrubbing Region can be hidden by dragging
its boundary toward the edge of the editor.

----------

Reference anchor: `bpy.ops.sequencer.refresh_all`. ^rst-92d2d93a70d0ad12

**Refresh All **Ctrl-E****
Reloads external files and refreshes the current frame preview.
This is useful when you modified an external file or made a change in a scene that Blender
didn't detect.

----------

**Frame Selected **NumpadPeriod****
Zooms the display to show only the selected strips.
**Frame All **Home****
Zooms the display to show all strips.
**Frame Scene/Preview Range**
Reset the horizontal view to the current scene frame range,
taking the preview range into account if it is active.
**Go to Current Frame **Numpad0****
Centers the horizontal timeline on the current frame.
**Zoom to Border **Shift-B****
Click and drag to draw a rectangle and zoom to this rectangle.

Reference anchor: `bpy.types.SpaceSequenceEditor.use_clamp_view`. ^rst-b40f343e257f2f3f

**Limit View to Contents**
Prevents you from panning higher than the highest used channel.

----------

**Show Markers**
Shows the marker region. When disabled, the *Marker* menu is also hidden
and marker operators are not available in this editor.
**Use Timecode **Ctrl-T****
Shows seconds instead of frames on the time axis.
**Sync Visible Range**
Synchronizes the horizontal panning and scale of the editor
with other time-based editors that also have this option enabled.
That way, they always show the same section of time.

----------

**Navigation**
**Play Animation **Spacebar****
Start or stop animation playback. This will start playback in all editors.
**Go to Current Frame **Numpad0****
Scrolls the timeline so the current frame is in the center.
**Jump to Previous Strip **PageUp****
Moves the playhead to the nearest strip border (start or end) that's before the current frame.
**Jump to Next Strip **PageDown****
Moves the playhead to the nearest strip border (start or end) that's after the current frame.
**Jump to Previous Strip (Center) **Alt-PageUp****
Moves the playhead to the nearest strip center that's before the current frame.
**Jump to Next Strip (Center) **Alt-PageDown****
Moves the playhead to the nearest strip center that's after the current frame.

**Range**
**Set Preview Range **P****
Interactively define the frame range used for preview playback/rendering.

As long as this range is active, playback will be limited to it, letting you repeatedly view a
segment of the video without having to manually rewind each time. It also limits the range
that gets rendered by *Sequence Render Animation* (see below).

Reference anchor: `bpy.ops.sequencer.set_range_to_strips`. ^rst-c56217f150e09656

**Set Preview Range to Strips**
Apply a preview range that encompasses the selected strips.
**Clear Preview Range **Alt-P****
Clears the preview range.
**Set Start Frame **Ctrl-Home****
Set the Start frame of the scene to the current frame.
**Set End Frame **Ctrl-End****
Set the End frame of the scene to the current frame.
**Set Frame Range to Strips**
Set the Start and End frames of the scene so they encompass the selected strips.

----------

**Sequence Render Image**
Show the current frame preview as a Render Result where you can save it as an image file.
**Sequence Render Animation**
Save previews of the frames in the scene range (or the preview range, if active) to a video file
or a series of image files. See the [Output](../../../render/output/properties/output.md) panel for details.

**Note**
*Sequence Render Image* and *Sequence Render Animation* don't render the final video by default --
specifically, they don't render Scene Strips, instead using the preview's
[shading mode](../../3dview/display/shading.md) (which is initially Solid).

To output a video where the Scene Strips are rendered, use the *Render* menu in the top-bar,
or change **Sidebar → View → Scene Strip Display → Shading** to *Rendered*.
The latter option is only available if the Video Sequencer is in the *Preview* or
*Sequencer & Preview* mode.

----------

**Export Subtitles**
Exports [Text strips](../../../video_editing/edit/montage/strips/text.md),
which can act as subtitles, to a [SubRip ](https://en.wikipedia.org/wiki/SubRip) file (`.srt`).
The exported file contains all Text strips in the video sequence.

----------

**Toggle Sequencer/Preview **Ctrl-Tab****
Switch the editor mode between *Sequencer* and *Preview*.

----------

**Area**
Area controls. See the [user interface](../../../interface/window_system/areas.md)
documentation for more information.

### Marker Menu

Section anchor. ^rst-bd338eccc16a79ef

[Markers](../../../animation/markers.md) are used to denote frames with key points or significant events
within an animation. Like with most animation editors, markers are shown at the bottom of the editor.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_introduction_markers.png).
Markers in animation editor.

See [Editing Markers](../../../animation/markers.md#^rst-21f37988cb6c613a) for details.

### Sequencer Scene

Section anchor. ^rst-75ce8a7b15ad28bf

A [data-block menu](../../../interface/controls/templates/data_block.md#^rst-00f0f25bd9d2ab5a) to select a scene.
The [Sequencer Scene](../../../video_editing/sequencer_scene.md)
is the scene that the edit shown in the Sequencer is contained in.

## Playback Controls

Section anchor. ^rst-a2d6e4d2a818082c

The Playback Controls region contains controls and options
related to playback, keying, auto keyframing, and transport.

These settings allow you to:

- Control how animations are previewed and synchronized with audio.
- Insert and manage keyframes through keying sets and auto keying.
- Navigate the timeline using playback and transport controls.
- Adjust frame ranges and preview specific segments of the animation.

**Sync Scene Time**
Set the active scene and time based on the current scene strip.
See the [workspace settings](../../../interface/window_system/workspaces.md#^rst-02f2b67cb70f8e72).

**See also**
For a detailed description of all properties and controls commonly found in the footer,
see the [Playback Controls](../../../animation/animation_editors.md#^rst-e6b11d54c7141719) documentation.

## Main View

Section anchor. ^rst-4a404a0fd5f31a9c

### Adjusting the View

Section anchor. ^rst-f8577c7e5a47fe62

Use these shortcuts to adjust the view:

- Pan: **MMB**
- Horizontal scroll: use **Ctrl-Wheel**, or drag the horizontal scrollbar.
- Vertical scroll: use **Shift-Wheel**, or drag the vertical scrollbar.
- Zoom: **Wheel**
- Scale view: **Ctrl-MMB** and drag left/right (horizontal scale) or up/down (vertical scale).
Alternatively, you can drag the circles on the scrollbars with **LMB**.

### Playhead

Section anchor. ^rst-aabce47441a042ad

The Playhead is the blue vertical line with the current time at the top. To see how to interact with it
see the [Playhead](../../../animation/animation_editors.md#^rst-c2e94067d7b64f52) documentation. In addition to that, the Video
Sequencer has a special case where if you start dragging on a strip, that strip will be highlighted
and displayed *solo* in the preview (all other strips are temporarily muted).

If scrubbing (or regular playback) performs poorly, you can speed it up by creating
[proxies](sidebar/proxy.md).

**Hint**
The current frame is synchronized across all editors, so if you move the Playhead in the
Timeline editor for example, it will move in the Video Sequence editor as well (and vice versa).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/sequencer/navigating.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/video_sequencer/sequencer/navigating.html)
