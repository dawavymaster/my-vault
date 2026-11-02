---
title: "Header"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/video_sequencer/preview/header.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/preview/header.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/preview/header.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Header

Section anchor. ^rst-2c6fbaf05997375d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/video-editing_preview_introduction_header.png).
Header in Preview mode.

Reference anchor: `bpy.types.SpaceSequenceEditor.show`. ^rst-b1b690f3d83138ab

## View Menu

Section anchor. ^rst-73ce2ed3d1ce3890

**Toolbar **T****
Show or hide the [Toolbar](../../../interface/tool_system.md#^rst-355662d27dcee9e0).
**Sidebar **N****
Show or hide the [Sidebar](../../../interface/window_system/regions.md#^rst-c22970fcbe61abc1).
**Tool Settings**
Show or hide the settings for the currently selected tool.
**Footer**
Show or hide the [Sidebar](../../../interface/window_system/regions.md#^rst-a477a200c45be782).
**Scrubbing Region**
Show a dedicated region below the preview for scrubbing through the
entire playback range without changing the current timeline zoom level.

Like other editor regions, the Scrubbing Region can be hidden by dragging
its boundary toward the edge of the editor.

----------

Reference anchor: `bpy.types.SpaceSequenceEditor.show_transform_preview`. ^rst-ca296a9d6afc5462

**Preview During Transform**
Show a preview of the start or end frame of a strip while transforming its respective handle.

----------

**Refresh All**
Reloads external files and refreshes the current frame preview.
This is useful when you modified an external file or made a change in a scene that Blender
didn't detect.

----------

**Frame Selected**
Pan and zoom the view to focus on the selected image.
**Fit Preview in Window **Home****
Pan and zoom the view so that the entire video is visible.
This enables *Zoom to Fit*.

**Zoom**
Menu with convenient zoom levels and operations.
The zoom levels are calculated based on the images resolution compared to the screen resolution.

  - 12.5% (1:8) **Numpad8** zoom out to a factor of 12.5%.
  - 25% (1:4) **Numpad4** zoom out to a factor of 25%.
  - 50% (1:2) **Numpad2** zoom out to a factor of 50%.
  - 100% (1:1) **Numpad1** resets the zoom to 100%.
  - 200% (2:1) **Ctrl-Numpad2** zoom in to a factor of 200%.
  - 400% (4:1) **Ctrl-Numpad4** zoom in to a factor of 400%.
  - 800% (8:1) **Ctrl-Numpad8** zoom in to a factor of 800%.

**Zoom In/Out **Wheel****
Zooms the view in or out.
**Zoom to Fit **Shift-Home****
Like *Frame All*, but uses as much space in the editor as possible.
**Zoom Region **Shift-B****
Zoom in the view to the nearest item contained in the border.

Reference anchor: `bpy.types.SpaceSequenceEditor.use_zoom_to_fit`. ^rst-efff4fe839f2d6ae

**Auto Zoom**
As long as this option is enabled, the preview will automatically zoom to keep the
video size synchronized with the editor size.

----------

**Proxy**
See [Proxy](../sequencer/sidebar/proxy.md).

----------

**Use Timecode **Ctrl-T****
Shows seconds instead of frames on the time axis.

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

----------

Reference anchor: `bpy.ops.sequencer.export_subtitles`. ^rst-b009839fb8b91853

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

## Select Menu

Section anchor. ^rst-e036dfd0cf853ebf

See [Selecting Strips](../../../video_editing/edit/montage/selecting.md).

## Strip Menu

Section anchor. ^rst-a5cc79ccc31a4881

See [Editing Strips](../../../video_editing/edit/montage/editing.md) for more information.

**Mirror**
**Interactive Mirror **Ctrl-M****
Starts mirror operation based on mouse cursor position
**X Global**
Mirrors the image in global X coordinates
**Y Global**
Mirrors the image in global Y coordinates
**X Local**
Mirrors the image in local X coordinates
**Y Local**
Mirrors the image in local Y coordinates

Reference anchor: `bpy.ops.sequencer.preview_duplicate_move`. ^rst-655b2b63be732275

**Duplicate **Shift-D****
The *Duplicate* operator creates a copy of the selected strip(s)
and places them in the nearest available channel above the original.

The duplicated content remains selected, allowing immediate repositioning.

**See also**
[bpy.ops.sequencer.duplicate_move](../../../video_editing/edit/montage/editing.md#^rst-bb1d41f36d07b13d)
**Copy **Ctrl-C****
Adds selected strips to copy-paste buffer.

**Paste **Ctrl-V****
Paste strips from copy-paste buffer.

**Animation**
**Insert Keyframe **I****
See [Insert Keyframe](../../../animation/keyframes/editing.md#^rst-6aba5cbd2c1d1e6b).

**Insert Keyframe with Keying Set **K****
See [Insert Keyframe with Keying Set](../../../animation/keyframes/editing.md#^rst-4353459cfb680eff).

**Change Keying Set **Shift-K****
See [Set Active Keying Set](../../../animation/keyframes/keying_sets.md#^rst-f45422370a8167ad).

**Delete Keyframes **Alt-I****
See [Delete Keyframes](../../../animation/keyframes/editing.md#^rst-06ecf4358c4ac119).

**Clear Keyframes **Shift-Alt-I****
See [Clear Keyframes](../../../animation/keyframes/editing.md#^rst-6d9b4a57ca89ed25).

**See also**
[Editing Keyframes](../../../animation/keyframes/editing.md)
**Show/Hide**
**Show Hidden Strips **Alt-H****
Reveals all hidden/muted strips.
**Hide Selected **H****
Mutes the selected strips.
**Hide Unselected **Shift-H****
Mutes all strips except for the currently selected strips.

**Delete**
Delete selected strips

## Image Menu

Section anchor. ^rst-a553bdc722686148

**Transform**
**Move Origin **Ctrl-Period****
Moves the origin of the image strip without changing the strip's content position.

This is useful for adjusting the reference point for transformations like rotation, scaling, or further
positioning. For example, shifting the origin to a corner of the image allows rotations to pivot around that
corner, rather than the default center.

**Clear**
Resets the position, rotation, or scale of the selected images.
**Apply**
**Scale to Fit**
Resizes the selected images so that they're as large as possible while still
fitting completely inside the video. They don't get cropped, and their aspect ratio
stays the same.

**Scale to Fill**
Resizes the selected images to that they fill the entire video space.
They may get cropped, but their aspect ratio stays the same.

**Stretch to Fill**
Resizes the selected images to match the video dimensions.
They don't get cropped, but their aspect ratio may change.

## Pivot Point

Section anchor. ^rst-2409b5a656ef7f6a

See [Pivot Point](controls/pivot_point.md).

## Display Mode

Section anchor. ^rst-807a7ea20143cecc

See [Display Mode](display/display_mode.md).

## Display Channels

Section anchor. ^rst-e0def2f238dec85b

**Color & Alpha**
Display the preview image with transparency over a checkerboard pattern.
**Color**
Ignore the transparency of the preview image (fully transparent areas will be black).

## Gizmos

Section anchor. ^rst-7f55bd0940aa04cf

See [Gizmos](display/gizmos.md).

## Overlays

Section anchor. ^rst-b9dbc4a1fc1bc27f

See [Sequencer Preview Overlays](display/overlays.md).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/preview/header.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/video_sequencer/preview/header.html)
