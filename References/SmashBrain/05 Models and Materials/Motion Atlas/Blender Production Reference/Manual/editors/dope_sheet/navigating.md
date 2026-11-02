---
title: "Navigating"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/dope_sheet/navigating.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/dope_sheet/navigating.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/dope_sheet/navigating.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Navigating

Section anchor. ^rst-30254eb63e3699c9

As with most editors, you can:

- Pan the view vertically (channels) and horizontally (time) by dragging **MMB**.
- Zoom in and out by rolling **Wheel** or dragging **Ctrl-MMB**.

You can also use the scrollbars for this.

Reference anchor: `dope-sheet-view-menu`. ^rst-21f065ed82f27cbc

## View Menu

Section anchor. ^rst-a336d8f2257d00db

**Sidebar **N****
Shows or hides the [Sidebar Region](../../interface/window_system/regions.md#^rst-c22970fcbe61abc1).
**Adjust Last Operation**
Displays a pop-up panel to alter the properties of the last
completed operation. See [bpy.ops.screen.redo_last](../../interface/undo_redo.md#^rst-aef268894086f8e8).
**Channels**
Shows or hides the Channels region (the list of animated property names on the left).
**Playback Controls**
Show or hide the [Playback Controls](../../animation/animation_editors.md#^rst-e6b11d54c7141719).

----------

**Frame Selected **NumpadPeriod****
Pans and zooms the view to focus on the selected keyframes.
**Frame All **Home****
Pans and zooms the view to show all keyframes.
**Frame Scene/Preview Range**
Reset the horizontal view to the current scene frame range,
taking the preview range into account if it is active.
**Go to Current Frame **Numpad0****
Pans the view so the Playhead is in the center.

----------

**Multi-Word Match Search**
Lets you filter by multiple search terms instead of just one (in the search textbox above the
channel list and in the [Filters popover](navigating.md#^rst-25dcb7001a62d3f0)).
The terms are space-separated, so you can for example type "loc rot" to find all channels that
have "loc" or "rot" in their name. If this option were disabled, the list would only show
channels containing the text "loc rot", of which there are likely none.

----------

**Realtime Updates**
Whether to update other views (such as the 3D Viewport) while you're moving keyframes around.
If disabled, the other views only get updated once you finish the move.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_keyframes_introduction_sliders.png).
> Figure option: :align: right
Sliders.

**Show Sliders**
Shows a value slider next to each channel. Adjusting such a slider automatically creates a keyframe.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_keyframes_introduction_interpolation.png).
> Figure option: :align: right
Handle types.

**Show Handles and Interpolation**
Displays keyframes using shapes that represent their Bézier handle type.
In addition, if a keyframe uses a non-default interpolation type for the curve segment
that comes after it, this is indicated by a green line.

See [Handles & Interpolation Display](../../animation/keyframes/introduction.md#^rst-4978b91b98575e15).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_dope-sheet_introduction_extremes.png).
> Figure option: :align: right
Extreme markers.

**Show Curve Extremes**
Detects keys where the curve changes direction, and marks them by displaying an arrow inside their shape.
Local maxima (hills) are shown as up arrows, while local minima (valleys) are shown as down arrows.

A keyframe may show both arrows, namely when it's part of a summary row containing a channel with a
maximum and one with a minimum.

**Auto-Merge Keyframes**
Automatically merge keyframes that end up on the same frame after transformation.

----------

**Show Markers**
Shows the marker region (provided any markers have been defined).
When disabled, the [Marker menu](editing.md#^rst-5b6e53c8ea40ea51) is also hidden and marker operators are
not available in this editor.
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
Applies a preview range that encompasses the selected keyframes.

----------

**Toggle Graph Editor **Ctrl-Tab****
Changes the area's editor to the [Graph Editor](../graph_editor/index.md).

----------

Reference anchor: `bpy.types.SpaceDopeSheetEditor.show_cache`. ^rst-f63a7d32a08c3377

**Cache**
Which caches to show on the timeline.

Baked simulations will be shown as fully opaque, cached simulations will be slightly transparent,
and invalid caches will be slightly transparent with dark diagonal stripes.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_timeline_cache.png).
Timeline Cache.

----------

**Area**
Area controls. See the [user interface](../../interface/window_system/areas.md)
documentation for more information.

## Filters

Section anchor. ^rst-7a3b77553c04359a

These filters are available in the funnel dropdown button in the header.

Reference anchor: `bpy.types.DopeSheet.show_summary`. ^rst-24023185b3517a53

**Summary**
Toggles the "Summary" row at the top of the Channels region.
This row shows the union of all keyframes across all channels.

Reference anchor: `bpy.types.DopeSheet.show_only_selected`. ^rst-d4a42aa733a0c172

**Only Show Selected**
Only show keyframes belonging to objects/bones/... that are selected.

**Note**
If this option is enabled, the Dope Sheet may not show all [material](../../render/materials/introduction.md)
keyframes of the selected objects. Instead, it only shows the keyframes belonging to the selected nodes
in the [Shader Editor](../shader_editor.md).

**Show Hidden**
Show keyframes from objects/bones/... that are hidden.
**Only Show Errors**
Only show channels that have errors (for example, because they try to animate a property that doesn't
exist on the object).

Reference anchor: `bpy.types.DopeSheet.filter_fcurve_name`. ^rst-25dcb7001a62d3f0

**Search**
Filters the channel list by a search term (or multiple search terms if *Multi-Word Match Search*
is enabled).

**Filtering Collection**
Select a collection to only show keyframes from objects in that collection.

**Filter by Type**
Filter curves by property type.

**Sort Data-Blocks**
Sorts data-blocks alphabetically to make them easier to find.

If your playback speed suffers because of this
(should only really be an issue when working with lots of objects),
you can turn it off.

## Playback Controls

Section anchor. ^rst-f419ca5c4b39ef30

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

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/dope_sheet/navigating.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/dope_sheet/navigating.html)
