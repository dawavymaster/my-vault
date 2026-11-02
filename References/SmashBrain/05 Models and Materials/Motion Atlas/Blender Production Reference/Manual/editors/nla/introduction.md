---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/nla/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/nla/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/nla/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

**Source index terms:** Editors; NLA Editor
# Introduction

Section anchor. ^rst-c6786ff71aeb56f1

The NonLinear Animation editor, or NLA editor for short, lets you animate on a higher level.
Instead of working with individual keyframes, it works with [actions](../../animation/actions.md),
which are named, reusable animation segments.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_nla_introduction_example.png).
The NLA editor.

## Main Region

Section anchor. ^rst-ad0f64ca2d74641e

The editor displays a stack of [tracks](tracks.md) which work like layers in an image editing
program. Higher tracks take precedence over lower ones, although you can also choose to blend them.

Each track can contain any number of [strips](strips.md) -- typically Action Strips,
which are instances of actions.

The top track highlighted in orange is special: this is the Action Track. Unlike the other tracks,
it doesn't contain strips -- instead, it contains the object's *active action*,
which is where new keyframes are added to by default.

Editors like the [Dope Sheet Editor](../dope_sheet/introduction.md)
normally only show the keyframes of this active action. If you want to edit another action,
you can select it in the NLA editor and press **Tab** to enter Tweak Mode.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_nla_introduction_tweak-mode.png).
Tweaking an action. Notice that it's shown in both its original track and the Action Track.
The active action is temporarily hidden.

## Header

Section anchor. ^rst-ec9d7e4302f446ed

### View Menu

Section anchor. ^rst-8988242416f19a5b

**Sidebar **N****
Shows or hides the [Sidebar Region](../../interface/window_system/regions.md#^rst-c22970fcbe61abc1).
**Adjust Last Operation**
Displays a pop-up panel to alter properties of the last
completed operation. See [bpy.ops.screen.redo_last](../../interface/undo_redo.md#^rst-aef268894086f8e8).
**Channels**
Shows or hides the Track Region.
**Playback Controls**
Show or hide the [Playback Controls](../../animation/animation_editors.md#^rst-e6b11d54c7141719).

----------

**Frame Selected **NumpadPeriod****
Pans and zooms the view to focus on the selected strips.
**Frame All **Home****
Pans and zooms the view to show all strips.
**Frame Scene/Preview Range**
Reset the horizontal view to the current scene frame range,
taking the preview range into account if it is active.
**Go to Current Frame **Numpad0****
Centers the view on the Playhead.

----------

**Realtime Updates**
Whether to update other views (such as the 3D Viewport) while you're moving strips around.
If disabled, the other views only get updated once you finish the move.
**Show Control F-Curves**
Shows a graph on top of each strip that uses [Animated Influence](sidebar.md#^rst-19c62bb1bdea386d).

----------

**Show Markers**
Shows the marker region (provided any markers have been defined).
When disabled, the [Marker Menu](introduction.md#^rst-c3cadd4d0cede959) is also hidden and marker operators are not available in this editor.
**Show Local Markers**
Shows action-local markers (which you can create in the [Action Editor](../dope_sheet/editing.md#^rst-5b6e53c8ea40ea51)).
This can be useful to align strips to each other.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_nla_tracks_local_markers.png).
Local markers shown in the NLA Editor (top) and the Action Editor (bottom).
**Use Timecode **Ctrl-T****
Shows timing in seconds instead of frames.
**Sync Visible Range**
Synchronizes the horizontal panning and scale of the editor
with other time-based editors that also have this option enabled.
That way, they always show the same section of time.

----------

**Set Preview Range **P****
Lets you drag a box to define a time range for previewing. As long as this range is active,
playback will be limited to it, letting you repeatedly view a segment of the animation without
having to manually rewind each time.

You can change the start or end frame using the corresponding button in the
Timeline editor's [Playback](../../animation/animation_editors.md#^rst-6c6fb94a7ab009e8) popover.
Alternatively, you can simply run *Set Preview Range* again.
**Clear Preview Range **Alt-P****
Clears the preview range.
**Set Preview Range to Selected **Ctrl-Alt-P****
Applies a preview range that encompasses the selected strips.

----------

**Area**
Area controls. See the [user interface](../../interface/window_system/areas.md)
documentation for more information.

### Select Menu

Section anchor. ^rst-deb8d2d38cfb2bdd

**All **A****
Selects all strips.
**None **Alt-A****
Deselects all strips.
**Invert **Ctrl-I****
Inverts the current selection.

----------

**[Box Select](../../interface/selecting.md#^rst-a9dcca8b5079732f) **B****
Lets you drag a box and selects the strips that are partially or completely inside it.
**Box Select (Axis Range) **Alt-B****
Lets you drag a box and selects the strips that overlap the corresponding time range,
even if they're above or below the box.

----------

**Before Current Frame **[****
Selects all the strips that start before (or on) the current frame.
**After Current Frame **]****
Selects all the strips that end after (or on) the current frame.

### Marker Menu

Section anchor. ^rst-c3cadd4d0cede959

[Markers](../../animation/markers.md) are used to denote frames with key points or significant events
within an animation. Like with most animation editors, they're shown at the bottom.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_introduction_markers.png).
Markers in animation editor.

For descriptions of the different marker tools, see [Editing Markers](../../animation/markers.md#^rst-21f37988cb6c613a).

### Add Menu

Section anchor. ^rst-1cb62c8619e3229a

**Action **Shift-A****
Adds a strip referencing an action to the active track.
**Transition **Shift-T****
Adds a transition strip between the two selected action strips.
**Sound **Shift-K****
Adds a strip that controls when the [Speaker Objects](../../render/output/audio/speaker.md) object plays its sound clip.

----------

Reference anchor: `bpy.ops.nla.selected_objects_add`. ^rst-1bdc9d4b8b52587b

**Selected Objects**
Makes the selected objects appear in the NLA Editor without adding an action or track to them.

See [Strips](strips.md) for details on the various strip types.

### Track Menu

Section anchor. ^rst-213fdb943bfcbcb2

Contains tools for working with NLA tracks.
See [Editing Tracks](editing/track.md) for details.

### Strip Menu

Section anchor. ^rst-8295c9bed5bf8775

Contains tools for working with NLA strips.
See [Editing Strips](editing/strip.md) for details.

### Filters

Section anchor. ^rst-de4a450f9303a445

**Only Show Selected**
Only shows tracks belonging to objects that are selected.
**Show Hidden**
Shows tracks from objects that are hidden.
**Include Missing NLA**
Shows the Action Track even if there is no action in it.
**Search**
Filters the track list by a search term.
**Filtering Collection**
Select a collection to only show tracks from objects in that collection.
**Filter by Type**
Filter tracks by target type.
**Sort Data-Blocks**
Sorts data-blocks alphabetically to make them easier to find.

If your playback speed suffers because of this
(should only really be an issue when working with lots of objects),
you can turn it off.

### Snap

Section anchor. ^rst-b6bb66f4dcff92b4

The toggle button enables/disables automatic strip snapping.
The dropdown button shows a popover with the following options:

**Snap To**
Type of element to snap to.

- :Frame: Snap to full frames.
- :Second: Snap to seconds.
- :Nearest Marker: Snap to the nearest [Marker](../../animation/markers.md).

**Absolute Time Snap**
When disabled, strips will move in increments of *Snap To*.
For example, if you selected *Second* and have a strip that currently
starts on 0:06+5, dragging it to the right will snap it to 0:07+5. Its time
increases by a second, and its subsecond offset of 5 frames remains the same.

When enabled, strips will snap to multiples of *Snap To*.
Taking the above example, the strip would snap to 0:07+0,
removing the subsecond offset.

## Playback Controls

Section anchor. ^rst-3a649f5edea6cdd9

The Playback Controls region contains controls and options
related to playback, keying, auto keyframing, and transport.

These settings allow you to:

- Control how animations are previewed and synchronized with audio.
- Insert and manage keyframes through keying sets and auto keying.
- Navigate the timeline using playback and transport controls.
- Adjust frame ranges and preview specific segments of the animation.

**See also**
For a detailed description of all properties and controls commonly found in the footer,
see the [Playback Controls](../../animation/animation_editors.md#^rst-e6b11d54c7141719) documentation.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/nla/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/nla/introduction.html)
