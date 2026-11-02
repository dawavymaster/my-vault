---
title: "Timeline"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/timeline.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/timeline.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/timeline.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

**Source index terms:** Editors; Timeline
# Timeline

Section anchor. ^rst-1fd06343353f51ec

The *Timeline* editor is used to jump to different frames, manipulate keyframes,
and control animation playback.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_timeline_interface.png).
The Timeline.

## Main View

Section anchor. ^rst-8d01a26910947eef

The X axis represents time, with the numbers 0/50/100/... being frame numbers.
The blue line is the *Playhead* indicating the current frame,
and the diamond shapes are *Keyframes*, points where you specified
a certain value for a certain property at a certain time.

### Adjusting the View

Section anchor. ^rst-6c0746722829c23b

Panning is done by dragging **MMB**.

Zooming is done by dragging **Ctrl-MMB**, rolling the mouse **Wheel**,
or pressing **NumpadMinus**/**NumpadPlus**.

You can also use the scrollbars located at the bottom and the right of the editor.

### Frame Range

Section anchor. ^rst-0d334005e5de85b8

The *Frame Range* determines the length of the scene's animation.
By default, it's set to start at frame 1 and end at frame 250.
You can change this using the Start/End inputs in the Timeline header,
or in the [Output Properties](../render/output/properties/frame_range.md).

### Keyframes

Section anchor. ^rst-373326f10648fed7

By default, the timeline only shows keyframes for selected items.
You can make it show all keyframes by unchecking
**View → Only Show Selected**.

You can click a keyframe to select it (and deselect all others),
or click it while holding **Shift** to add it to the selection
(or remove it if it was already selected). You can also drag a box
to select multiple keyframes in one go.

To move the selected keyframes, simply drag one of them. Alternatively,
you can press **G**, move the mouse, and click **LMB** to confirm
(or **RMB** to cancel). You can also press **S** to scale the keyframes
in relation to the Playhead.

### Markers

Section anchor. ^rst-bef158ff88856afe

See the [Markers page](../animation/markers.md) for more information.

## Header

Section anchor. ^rst-768e8d194761b0e7

Reference anchor: `animation-editors-timeline-headercontrols`. ^rst-bd4a2c7612e29178

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_timeline_header.png).
Popovers for Playback and Keying; transport controls; and frame controls

Reference anchor: `timeline-view-menu`. ^rst-18f30370b926eff2

### View Menu

Section anchor. ^rst-e2bc93127e3b1a14

**Adjust Last Operation**
Displays a pop-up panel to alter properties of the last
completed operation. See [bpy.ops.screen.redo_last](../interface/undo_redo.md#^rst-aef268894086f8e8).
**Channels**
Show or hide the Channels region (the tree of objects and animatable properties on the left).

----------

**Frame All **Home****
Pans and zooms the view so that all keyframes are visible.

Reference anchor: `bpy.ops.anim.scene_range_frame`. ^rst-fe4fd1ad8ac101e8

**Frame Scene/Preview Range**
Reset the horizontal view to the current scene frame range,
taking the preview range into account if it is active.
**Go to Current Frame **Numpad0****
Centers the Timeline to the Playhead.

----------

**Show Markers**
Shows the Markers region (if any markers are defined).
When disabled, the [Marker Menu](timeline.md#^rst-c3cadd4d0cede959) is also hidden and marker operators are not
available in this editor.
**Use Timecode **Ctrl-T****
Shows the time on the X axis and the *Playhead* as timestamps instead of frame numbers.
A timestamp such as [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/timeline.rst) means "1 minute, 3 seconds, 2 frames."
**Sync Visible Range**
Synchronizes the horizontal panning and scale of the editor
with other time-based editors that also have this option enabled.
That way, they always show the same section of time.

----------

**Only Show Selected**
Only show keyframes related to the selected items.
This could be objects, bones, nodes, and so on.

**Note**
If this option is enabled, the Timeline may not show all [material](../render/materials/introduction.md)
keyframes of the selected objects. Instead, it only shows the keyframes belonging to the selected nodes
in the [Shader Editor](shader_editor.md).

**Only Show Errors**
Only show curves and drivers that are disabled or have errors.
Useful for debugging.

----------

**Cache**
Which caches to show on the timeline.
See [bpy.types.SpaceDopeSheetEditor.show_cache](dope_sheet/navigating.md#^rst-f63a7d32a08c3377) for more information.

----------

**Area**
Area controls. See the [user interface](../interface/window_system/areas.md)
documentation for more information.

### Marker Menu

Section anchor. ^rst-c3cadd4d0cede959

[Markers](../animation/markers.md) are used to denote frames with key points or significant events
within an animation. Like in most animation editors, they're shown at the bottom of the Timeline.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_introduction_markers.png).
Markers in an animation editor.

For descriptions of the different marker tools, see [Editing Markers](../animation/markers.md#^rst-21f37988cb6c613a).

----------

**Playback Popover**
Properties for how animations are played.
See [animation-editors-playback](../animation/animation_editors.md#^rst-6c6fb94a7ab009e8) for more information.

**Keyframing Popover**
Properties for how keyframes are added.
See [animation-editors-keying](../animation/animation_editors.md#^rst-3458d9f1f5a23bdc) for more information.

**Transport Controls**
These buttons are used to control playback.
See [animation-editors-controls](../animation/animation_editors.md#^rst-ee8a39e4e2ade6a5) for more information.

**Frame Controls**
Used to set the current frame and the start/end frame.
See [animation-editors-frame_controls](../animation/animation_editors.md#^rst-c10244b8c68faff6) for more information.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/timeline.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/timeline.html)
