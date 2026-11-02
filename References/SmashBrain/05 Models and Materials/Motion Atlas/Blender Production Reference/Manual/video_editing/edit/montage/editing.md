---
title: "Editing Strips"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: video_editing/edit/montage/editing.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/editing.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/editing.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Editing Strips

Section anchor. ^rst-5d573f9499e6ff87

## Controls

Section anchor. ^rst-7c8bc12d6087fb71

Reference anchor: `bpy.types.SequencerToolSettings.overlap_mode`. ^rst-29e223bfee129c44

### Overlap Mode

Section anchor. ^rst-1e2250e0df80d03f

Overlap Mode defines the result of transforming a strip so that it overlaps another strip.

**:Expand:**
All strips on the right side of (each) transformed will be shifted forward to accommodate the overlapping strip.
- :Overwrite: The overlapped strip will be overwritten, trimmed or split by the overlapping strip.
- :Shuffle: The overlapping strip will be moved to the nearest free space so that it does not overlap.

Reference anchor: `bpy.types.ToolSettings.use_snap_sequencer`. ^rst-39fb1ff7b69be4fc

### Snapping

Section anchor. ^rst-efada40b39eb00c3

Snapping can be toggled by clicking [icon omitted: snap_off] (Snap Off) / [icon omitted: snap_on] (Snap On)
in the 3D Viewport's header, or temporarily by holding **Ctrl** after starting to drag a strip.

The drop-down arrow offers the following options:

Reference anchor: `bpy.types.SequencerToolSettings.snap_to_frame_range`. ^rst-f47ddb9fa4986f53

Reference anchor: `bpy.types.SequencerToolSettings.snap_to_current_frame`. ^rst-cd938c227fa40738

Reference anchor: `bpy.types.SequencerToolSettings.snap_to_hold_offset`. ^rst-77d12d6fef551ee8

Reference anchor: `bpy.types.SequencerToolSettings.snap_to_markers`. ^rst-a3aa4ae3da97852d

Reference anchor: `bpy.types.SequencerToolSettings.snap_to_retiming_keys`. ^rst-40e966d69795e31b

Reference anchor: `bpy.types.SequencerToolSettings.snap_to_all_channels`. ^rst-ed679dd58e02b7b3

**Snap to**
**Frame Range**
Snaps to the start and end frames of the preview or scene range or
when inside a [Meta Strip](meta.md)
snaps the target to the meta strip's display range.
**Current Frame**
Snaps the transformed selection to the Playhead.
**Hold Offset**
Snaps the transformed selection to the [Hold Offset](strips/strip_properties.md#^rst-bb695854b3eee232).
**Markers**
Snaps the transformed selection to [Markers](../../../animation/markers.md).
**Retiming Keys**
Snaps the transformed selection to [sequencer-editing-retiming](editing.md#^rst-e889b5804cee7dcc).
**All Channels**
Allows snapping to any strip channel.
If disabled, snapping only snaps to strips currently on the same channel as transformed strips.

Reference anchor: `bpy.types.SequencerToolSettings.snap_ignore_muted`. ^rst-efded21d683d5b58

Reference anchor: `bpy.types.SequencerToolSettings.snap_ignore_sound`. ^rst-7c0d52ba355156b5

**Ignore**
**Muted Strips**
Muted Strips are not considered as snap targets.
**Sound Strips**
Sound Strips are not considered as snap targets.

## Transform

Section anchor. ^rst-06746f6c50f90db6

Reference anchor: `bpy.ops.transform.seq_slide`. ^rst-c91a9e9f9c3b9246

### Move

Section anchor. ^rst-d4efbd7dbb6e4da1

**UI reference**
:Menu:      **Strip → Transform → Move**
:Shortcut:  **G**
Pressing **G** moves all the selected strip(s).
Move your mouse horizontally (left/right) to change the strip's position in time.
Move vertically (up/down) to change channels.

Holding down **Ctrl** while dragging enables or disables snapping.

You can also lock the direction to time with **X** or to change the strip's channel with **Y**.

It is possible to move strips using mouse by dragging them while holding **LMB**.
Currently it is possible to move only one strip by dragging.

#### Start Frame Offset

Section anchor. ^rst-12c775f8fc7f63a8

The *Start Frame Offset* for that strip can be selected by clicking **LMB** on the left handle of the strip;
holding it down (or pressing **G** and then moving the mouse left/right)
changes the start frame within the strip by the number of frames you move it.
The frame number label under the strip displays the start frame of the strip.

- If you have a 20-image sequence strip, and drag the left handle to the right by 10 frames,
the strip will start at image 11 (images 1 to 10 will be skipped).
Use this to clip off a roll-up or undesired lead-in.
- Dragging the left handle left will create a lead-in (copies) of the first frame for as many frames as you drag it.
Use this when you want some frames for a transition at the start of the clip.

#### End Frame

Section anchor. ^rst-e41c4ee995c39c79

The *End Frame* of the strip could be selected by clicking **LMB** on the right handle of the strip;
holding it down (or pressing **G**) and then moving the mouse changes the ending frame within the strip.
The frame number label over the strip displays the end frame of the strip.

- Dragging the right handle to the left shortens the clip;
any original images at the tail are ignored. Use this to quickly clip off a roll-down.
- Dragging the right handle to the right extends the clip.
For movies and images sequences, more of the animation is used until exhausted.
Extending a clip beyond its length will render as a copy of the last image.
Use this for transitions out of this clip.

**Note: Multiple selection**
You can select several (handles of) strips by **Shift-LMB** clicking: when you press **G**,
everything that is selected will move with your mouse -- this means that,
for example, you can at the same time move a strip, shorten two others, and extend a fourth one.

### Move/Extend from Current Frame

Section anchor. ^rst-720231d3d202afe8

**UI reference**
:Menu:      **Strip → Transform → Move/Extend from Current Frame**
:Shortcut:  **E**
With a number of strips selected, pressing **E** lets you interactively extend the strips.
This is similar to moving but is useful for extending (or shortening) time around the current frame.

All selected strip handles to the "mouse side" of the current frame indicator will transform together,
so you can change the duration of strips at the current frame.

**Hint**
Extend is a convenient way to adjust the time of rough edits such as an "animatic" (sequential storyboards).
Where it's possible to select everything and adjust the length of strips around the current frame.
This can be especially useful when adding in audio or other elements that could cause
the timing to need adjustment.

When performing this operation you may want to enable **Markers → Sync Markers**
so markers are updated too.

This simply a convenience operation, instead of manually selecting strips
on one side of the current frame, as well as handles on one side of overlapping strips.
Then selecting and transforming markers as well.
This avoids the manual process, so re-timing can be accessed quickly.

Reference anchor: `bpy.ops.sequencer.slip`. ^rst-2f5f5d7a58be147c

### Slip Strip Contents

Section anchor. ^rst-eefe643a1948bf6e

**UI reference**
:Menu:      **Strip → Transform → Slip Strip Contents**
:Shortcut:  **S**
The *Slip Strip Contents* operator adjusts the start point of the source media inside a strip,
without changing the strip's position or length on the timeline.
This is useful for fine-tuning what portion of the media is shown.

It is commonly used when you want to preserve the strip's timing in the sequence
but choose a different part of the source to display.

**Offset**
Number of frames to shift the content forward (positive) or backward (negative) in time.
**Slip Keyframes**
If enabled, keyframes on the strip's properties (e.g. opacity, transform) will be moved along
with the content. Disable this to keep keyframes fixed at their original timeline positions.

### Usage
Move the mouse left or right to shift the strip's content, then confirm the operation.
Additional options are available during the operation:

- **Confirm**: **LMB**, **Return**, **Spacebar**
- **Cancel**: **Esc**, **RMB**
- **Precision Mode**: Hold **Shift** to enable subframe slipping which slips the audio.
The subframe amount is shown in the header as *Sound Offset*.
- **Clamp**: Press **C** to toggle the clamping of the slip range to the strip's start and end bounds.

**Tip**
Use [bpy.types.PreferencesEdit.clamp_strips_by_default](../../../editors/preferences/editing.md#^rst-a74ef5c235144157) to toggle the clamping default.

Reference anchor: `bpy.ops.sequencer.snap`. ^rst-b8f4f542f9baf8a0

### Snap Strips to the Current Frame

Section anchor. ^rst-2a3bdb19aa05159e

**UI reference**
:Menu:      **Strip → Transform → Snap Strips to the Current Frame**
:Shortcut:  **Shift-S**
Moves the selected strips so that they align with the current frame.
The active strip is used as the reference, and the mouse position
relative to the playhead determines which side of the strip snaps
to the current frame.

When invoked from the menu, click with **LMB** on either side
of the playhead to choose which side to snap.

**Frame**
The frame to which the selected strips will be snapped.

**Snap Side**
Determines which side of the strip snaps to the frame when
no strip handles are selected.

**Keep Offset**
If enabled, all selected strips are moved together,
preserving their relative timing.
If disabled, each strip snaps individually.

Reference anchor: `bpy.ops.sequencer.offset_clear`. ^rst-1b2eaf3f1994c6a3

### Clear Strip Offset

Section anchor. ^rst-782a57fa19155955

**UI reference**
:Menu:      **Strip → Transform → Clear Strip Offset**
:Shortcut:  **Alt-O**
To reset the (soft) start/end frame handles.

Reference anchor: `bpy.ops.sequencer.swap`. ^rst-8ad1275fae1ff539

### Swap Strip

Section anchor. ^rst-37091ca20a1bb6c9

**UI reference**
:Menu:      **Strip → Transform → Swap Strip**
**Left **Alt-Left****
Swaps the active strip with the strip to the left.
**Right **Alt-Right****
Swaps the active strip with the strip to the right.

Reference anchor: `bpy.ops.sequencer.gap_remove`. ^rst-cbf931a81043d26c

### Remove Gaps

Section anchor. ^rst-9cafff5cb566a023

**UI reference**
:Menu:      **Strip → Transform → Remove Gaps**
:Shortcut:  **Backspace**
Remove blank frames between the current frame and the first strip to the left,
independent of selection or locked state of strips.

**All Gaps**
Remove gaps to the right of the strip along with the left.

### Remove Gaps (All)

Section anchor. ^rst-34aa4dce3f485f38

**UI reference**
:Menu:      **Strip → Transform → Remove Gaps (All)**
Same as [bpy.ops.sequencer.gap_remove](editing.md#^rst-cbf931a81043d26c) but with *All Gaps* enabled.

Reference anchor: `bpy.ops.sequencer.gap_insert`. ^rst-a2dfd98de0ca378f

### Insert Gaps

Section anchor. ^rst-0ffc0f1bcb9a7fe0

**UI reference**
:Menu:      **Strip → Transform → Insert Gaps**
:Shortcut:  **Shift-Equals**
Insert blank frames between the current frame and the first strips to the right,
independent of selection or locked state of strips.

Reference anchor: `sequencer-editing-retiming`. ^rst-e889b5804cee7dcc

## Retiming Keys

Section anchor. ^rst-4c2a6e267aae5392

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/video-editing-retiming.png).
Strips can be sped up or, slowed down by adding and moving retiming keys. Retiming controls can be activated for
individual strips, after which keys can be selected and moved.

**Note**
- Only strip content is retimed, existing animation is not handled by the tool.
- Effect strips can not be retimed.

**Hint**
To quickly change selected strip speed, press **R** and enter desired speed.

### Selecting Retiming Keys
Retiming keys are always shown on strip as inactive by default.
In order to select retiming keys, [Show Retiming Keys](strips/strip_properties.md#^rst-c548458f5a7f16ef) must be enabled.
This property can also be enabled using [bpy.ops.sequencer.retiming_show](editing.md#^rst-31cbd99e584fb3f7).

Multiple keys can be selected at once with box selection. Box select will select keys, only if a key is already
selected. Otherwise it will select strips only.

Use **Ctrl-LMB** to select all keys to the right of the selected key.

### Moving Retiming Keys
Retiming key can be moved by dragging it with mouse, or by pressing **G**. The key is mapped to particular frame
of strip content, so moving it effectively means moving a frame to a new position and therefore stretching, or
contracting time flow.

When a key is moved, this does not affect position of other keys inside of the strip. If strip has more keys inside,
multiple keys have to be selected, if only 1 segment has to be retimed. However if there are retiming keys outside
of strip boundary, these will be moved along with first or last key in strip in order to preserve
existing retiming, that is not visible.

Reference anchor: `bpy.ops.sequencer.retiming_key_add`. ^rst-7bd1145ad5eb1e8e

### Add Retiming Keys

Section anchor. ^rst-73de49d6f040a31c

**UI reference**
:Editor:    Video Sequencer
:Menu:      **Strip → Retiming → Add Retiming Key**
Retiming key can be added to selected strips from retiming menu
or by pressing **I** and choosing Add Retiming Key option. This adds a key to current frame.
This operation will also create keys at strip start and end point, since these keys must be always present.

When keys are selected, strips are deselected, but it is still possible to add new keys.
In this case keys will be added to strips where any key is selected.

Reference anchor: `bpy.ops.sequencer.retiming_add_freeze_frame_slide`. ^rst-f04c6bd18058edb6

### Add Freeze Frame and Slide

Section anchor. ^rst-0d0922112d4b1459

**UI reference**
:Editor:    Video Sequencer
:Menu:      **Strip → Retiming → Add Freeze Frame and Slide**
Freeze frame is used to stop strip playback at particular frame for any duration.
Freeze frame can be added from strip retiming menu or context menu.

**Note**
It is not possible to make smooth transition into or from freeze frame.

Reference anchor: `bpy.ops.sequencer.retiming_add_transition_slide`. ^rst-4b4de13c8eaa689a

### Add Speed Transition and Slide

Section anchor. ^rst-3bb0953bc7d7876c

**UI reference**
:Editor:    Video Sequencer
:Menu:      **Strip → Retiming → Add Speed Transition and Slide**
It is possible to create smooth transition from one speed to another speed.
This can be done by selecting retiming key between 2 segments of different speeds,
and choosing Add Speed Transition either from strip retiming menu or context menu.
This will create 2 keys, that are linked and always move in opposite direction.
If both keys are moved at once, this changes where transition starts and ends.

### Delete Retiming Keys

Section anchor. ^rst-752caacb864f193e

**UI reference**
:Editor:    Video Sequencer
:Menu:      **Strip → Retiming → Delete Retiming Keys**
Retiming key can be deleted by selecting and pressing **Delete** or **X**.
When handle is deleted, strip size will not change,
therefore speed will change to average between 2 retimed segments.

**Note**
When transition key is removed, it will re-create simple retiming key from which transition was created.

Reference anchor: `bpy.ops.sequencer.retiming_reset`. ^rst-cf269c91c300fcc0

### Reset Retiming

Section anchor. ^rst-eaacd579274d8760

**UI reference**
:Editor:    Video Sequencer
:Menu:      **Strip → Retiming → Reset Retiming**
Reverts all timing to the original strip.

Reference anchor: `bpy.ops.sequencer.retiming_segment_speed_set`. ^rst-d6a57a9f8d55d337

### Set Speed

Section anchor. ^rst-fbeb949beb512102

**UI reference**
:Editor:    Video Sequencer
:Menu:      **Strip → Retiming → Set Speed**
Sets the speed of a retimed segment.

**Speed**
The rate compared to the original time.
**Preserve Current retiming**
Keeps the speed of the other retiming segments unchanged by adjusting the
[Duration](strips/strip_properties.md#^rst-6a1b4a5aa0d5d86d) of the strip instead.

Reference anchor: `bpy.ops.sequencer.retiming_show`. ^rst-31cbd99e584fb3f7

### Toggle Retiming Keys

Section anchor. ^rst-a5567be1e887e802

**UI reference**
:Editor:    Video Sequencer
:Menu:      **Strip → Retiming → Toggle Retiming Keys**
:Shortcut:  **Ctrl-R**
Enables the [Show Retiming Keys](strips/strip_properties.md#^rst-c548458f5a7f16ef) strip property.
This allows retiming keys to be shown for the first time and enables interacting with them.

Reference anchor: `bpy.ops.sequencer.split`. ^rst-26eafda337ca5b64

## Split

Section anchor. ^rst-144f1626e9704876

**UI reference**
:Menu:      **Strip → Split**
:Shortcut:  **K**
This splits the selected strip in two at the current frame.
This will result in two strips which use the same source, fitting the original strip's timing and length.

**Hint**
This can be thought of as a quick way to duplicate the current strip,
adjusting the start/end frames to form two non-overlapping strips showing the same content as before.

## Hold Split

Section anchor. ^rst-398759b43967819b

**UI reference**
:Menu:      **Strip → Hold Split**
:Shortcut:  **Shift-K**
Like *Split*, it splits a strip in two distinct strips;
however you will not be able to drag the endpoints to show the frames past the split of each resulting strip.

Although you can adjust the [Hold Offset](strips/strip_properties.md#^rst-bb695854b3eee232)
number fields in the *Strip Info* panel.

**Hint**
This can be thought of as a way to simulate splitting the video file in two parts at the cut-point,
replacing the current strip with each.

Reference anchor: `bpy.ops.sequencer.duplicate_move`. ^rst-bb1d41f36d07b13d

## Duplicate

Section anchor. ^rst-b3abb8d22507eba1

**UI reference**
:Menu:      **Strip → Duplicate**
:Shortcut:  **Shift-D**
Duplicate a strip to make an unlinked copy;
drag it to a time and channel, and drop it by **LMB** click.

For strips that reference an ID, for example scene strips, this will
duplicate the scene and use this new scene in the duplicated strip.

Reference anchor: `bpy.ops.sequencer.duplicate_move_linked`. ^rst-d2df981fccd6d052

## Duplicate Linked

Section anchor. ^rst-07e5203f906ea799

**UI reference**
:Menu:      **Strip → Duplicate Linked**
:Shortcut:  **Alt-D**
Duplicate a strip to make a linked copy;
drag it to a time and channel, and drop it by **LMB** click.

For strips that reference an ID, for example scene strips, this will
use the same scene in the duplicated strip.

Reference anchor: `bpy.ops.sequencer.ripple_delete`. ^rst-dee233e95f9ed49f

## Ripple Delete

Section anchor. ^rst-ead5e551faed12b3

**UI reference**
:Menu:      **Strip → Ripple Delete**
:Shortcut:  **Shift-Delete**, **Shift-X**
Deletes the selected strips and closes the resulting gaps by moving later strips earlier in the timeline.

**All Channels**
Also shifts strips on channels other than those containing the deleted strips.

When disabled, only strips on the same channels as the deleted strips are shifted.

**Markers**
Shifts timeline [Markers](../../../animation/markers.md) together with the affected strips,
keeping their positions relative to the sequence.

Reference anchor: `bpy.ops.sequencer.delete`. ^rst-5a769f767bab9d1c

## Delete

Section anchor. ^rst-338a6e1bec74e1db

**UI reference**
:Menu:      **Strip → Delete**
:Shortcut:  **Delete**, **X**
Deletes the selected strips from the sequence.

The remaining strips keep their current positions in the timeline, which can leave gaps where the deleted strips
were located. To automatically close these gaps, use [Ripple Delete](editing.md#^rst-dee233e95f9ed49f).

Reference anchor: `bpy.ops.sequencer.scene_frame_range_update`. ^rst-abc04b4211d8fe94

## Update Scene Frame Range

Section anchor. ^rst-d1c722bc80e98e88

**UI reference**
:Menu:      **Strip → Update Scene Frame Range**
For Scene strips only -- Updates the strip's [sequencer-strips-properties-time](strips/strip_properties.md#^rst-5f1f8e16ba2f044c)
properties to match the referenced scene's frame range.
This operator should be used when the referenced scene's length is extended or shortened.

Reference anchor: `bpy.ops.sequencer.images_separate`. ^rst-bc2fe26b4360b794

## Separate Images

Section anchor. ^rst-f57637ce481290c8

**UI reference**
:Menu:      **Strip → Separate Images**
:Shortcut:  **Y**
For images sequence only -- Converts the strip into multiple strips, one strip for each frame.
Useful for slide shows and other cases where you want to bring in a set on non-continuous images.

**Length**
You have to specify the duration you want the resulting strips will be.

Reference anchor: `bpy.ops.sequencer.rendersize`. ^rst-454cd19cf725254e

## Set Render Size

Section anchor. ^rst-ca875f698014b681

**UI reference**
:Menu:      **Strip → Set Render Size**
Sets the render resolution and aspect to match the strip's resolution.

## Movie Strip

Section anchor. ^rst-0897086f137d1b16

Reference anchor: `bpy.ops.sequencer.deinterlace_selected_movies`. ^rst-959ee90df4fa5d53

### Deinterlace Movies

Section anchor. ^rst-a9a4b446f077c109

**UI reference**
:Menu:      **Strip → Deinterlace Movies**
Converts interlaced video into progressive video.

Reference anchor: `sequencer-edit-change`. ^rst-47db7082278ec4d2

## Effect Strip

Section anchor. ^rst-37c95eec167fb518

Reference anchor: `bpy.ops.sequencer.change_effect_type`. ^rst-21b84038e8e95fa6

### Change Effect Type

Section anchor. ^rst-d5df2e8091fee494

**UI reference**
:Menu:      **Strip → Effect Strip → Change Effect Type**
Replaces the selected effect strip with another effect type that requires the same number of inputs.

This operator preserves existing input strips and settings where possible,
making it quicker to experiment with different effects without manually recreating the setup.

For example, you can switch between effects like *Cross*, *Gamma Cross*, and *Wipe*, since they all use two inputs.

Reference anchor: `bpy.ops.sequencer.reassign_inputs`. ^rst-c9f4f310b82bc11f

### Reassign Inputs

Section anchor. ^rst-0ce6464d108ef393

**UI reference**
:Menu:      **Strip → Effect Strip → Reassign Inputs**
:Shortcut:  **R**
This tool can be used to assign (reconnect) effect strips in a different way.
Select three arbitrary strips and press **R**.
If you don't create a cycle, those will be connected to a new effect chain.

Reference anchor: `bpy.ops.sequencer.swap_inputs`. ^rst-c3ba0c5b770a2e02

### Swap Inputs

Section anchor. ^rst-a492074efec05fb9

**UI reference**
:Menu:      **Strip → Effect Strip → Swap Inputs**
:Shortcut:  **Alt-S**
Swaps the first two inputs for the effect strip.

## Lock/Mute

Section anchor. ^rst-101e1657429a7666

Reference anchor: `bpy.ops.sequencer.lock`. ^rst-95a7008d1b7c3513

**Lock Strips **Ctrl-H****
Disables the strip from being transformed.

Reference anchor: `bpy.ops.sequencer.unlock`. ^rst-b3483fdb1efd7711

**Unlock Strips **Ctrl-Alt-H****
Enables disabled strips allowing them to be transformed.

Reference anchor: `bpy.ops.sequencer.mute`. ^rst-4e95bfa68febf4bf

Reference anchor: `bpy.ops.sequencer.unmute`. ^rst-a27f9a40019114af

**Mute/Unmute Strips **H**, **Alt-H****
Mute or unmute the selected strips.

**Mute/Unmute Deselected Strips **Shift-H**, **Shift-Alt-H****
Mute or unmute all strips but the selected.

## Inputs

Section anchor. ^rst-91525d0caa66ed1f

Reference anchor: `bpy.ops.sequencer.reload`. ^rst-93d92456759b888e

**Reload Strips **Alt-R****
Reloads the strips from their external saved location.
**Reload Strips and Adjust Length **Shift-Alt-R****
Reloads the strips from their external saved location and re-adjusts the strip duration.

Reference anchor: `bpy.ops.sequencer.change_path`. ^rst-6b276bd54b874c4c

**Change Path/Files**
Changes the source file contained in a selected strip.

Reference anchor: `bpy.ops.sequencer.swap_data`. ^rst-683e3eb47bea261c

**Swap Data**
Swaps two sequence strips.

## Image Menu

Section anchor. ^rst-2f0070d88cade76c

Reference anchor: `bpy.ops.sequencer.strip_transform_clear`. ^rst-7045303769f21925

### Clear

Section anchor. ^rst-9e541008528602f9

#### Position

Section anchor. ^rst-40d38daad48677a9

**UI reference**
:Menu:      **Image → Clear → Position**
Resets the strips [Position Transforms](strips/strip_properties.md#^rst-b254019494c83d52) to a value of zero.

#### Scale

Section anchor. ^rst-ce8e5ab799bb3ed9

**UI reference**
:Menu:      **Image → Clear → Scale**
Resets the strips [Scale Transforms](strips/strip_properties.md#^rst-f716458902e6993e) to a value of one.

#### Rotation

Section anchor. ^rst-1cee27ecc2540b9f

**UI reference**
:Menu:      **Image → Clear → Rotation**
Resets the strips [Rotation Transform](strips/strip_properties.md#^rst-b254019494c83d52) to a value of zero.

#### All Transforms

Section anchor. ^rst-120158ed78ac769e

**UI reference**
:Menu:      **Strip → Clear → All Transforms**
Resets the strips position, scale, and rotation [Transforms](strips/strip_properties.md#^rst-00577796999e2e03) to
their default values.

Reference anchor: `bpy.ops.sequencer.strip_transform_fit`. ^rst-69dde4cbabbe3922

### Apply

Section anchor. ^rst-5f6dd4a4b651959c

#### Scale to Fit

Section anchor. ^rst-27f6d0a266d16122

**UI reference**
:Menu:      **Strip → Image Transform → Scale to Fit**
Adjusts the strips [Scale Transforms](strips/strip_properties.md#^rst-f716458902e6993e)
so the visual contents of the strip to fit exactly within the project's
[Resolution](../../../render/output/properties/format.md#^rst-9c357f9e1e67a23d)
while maintaining the original aspect ratio.

This may mean that the transparent areas may be added
along the content's border to fit the content in the rendered area.

#### Scale to Fill

Section anchor. ^rst-f1364ad8787897c4

**UI reference**
:Menu:      **Strip → Image Transform → Scale to Fill**
Adjusts the strips [Scale Transforms](strips/strip_properties.md#^rst-f716458902e6993e)
so the visual contents of the strip to span the project's
[Resolution](../../../render/output/properties/format.md#^rst-9c357f9e1e67a23d)
while maintaining the original aspect ratio.

This may mean that portions of the original image no longer fit the content inside the rendered area.

#### Stretch to Fill

Section anchor. ^rst-07461c566547b577

**UI reference**
:Menu:      **Strip → Image Transform → Stretch to Fill**
Adjusts the strips [Scale Transforms](strips/strip_properties.md#^rst-f716458902e6993e)
so the visual contents of the strip to fill the project's
[Resolution](../../../render/output/properties/format.md#^rst-9c357f9e1e67a23d).
Note, unlike the other two methods described above, *Stretch to Fill* does not maintaining the original aspect ratio.

This may mean that the original image becomes distorted to fit the content inside the rendered area.

## Context Menu

Section anchor. ^rst-197db4b9d5581b3f

You can activate context menu by clicking **RMB** in the Sequencer's timeline.
In this menu you can quickly access some commonly used tools.

## Fades

Section anchor. ^rst-41a4620e4df5097a

**UI reference**
:Menu:      **Add → Fades**
This submenu contains tools to add or remove fades to strips.
In case of visual strips the tools will animate the opacity or volume in case of audio strips.

**Clear Fades**
Removes fade animation from selected sequences.
**Fade In and Out**
Fade selected strips in and out.
**Fade In**
Fade in selected strips.
**Fade Out**
Fade out selected strips.
**From Current Frame**
Fade from the current frame to the end of overlapping sequences.
**To Current Frame**
Fade from the start of sequences under the Playhead to the current frame.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/editing.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/video_editing/edit/montage/editing.html)
