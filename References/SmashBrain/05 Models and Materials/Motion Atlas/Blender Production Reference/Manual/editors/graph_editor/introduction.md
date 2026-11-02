---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/graph_editor/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/graph_editor/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/graph_editor/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

**Source index terms:** Editors; Graph Editor
# Introduction

Section anchor. ^rst-c6786ff71aeb56f1

The Graph Editor lets you edit animation curves, which determine how properties change over time.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_introduction_example.png).
The Graph Editor.

## Main Region

Section anchor. ^rst-8a1db066ff938f3b

The curve view allows you to view and edit [F-Curves](fcurves/introduction.md).
An F-Curve has several key parts:

**Curve**
The curve describes how the value of a property (Y axis) evolves over time (X axis).
**[Keyframes](../../animation/keyframes/index.md)**
Keyframes are user-defined values on certain frames and are represented
by little black discs that become orange when selected.
The values on the other frames are calculated automatically by interpolating
between these keyframes.
**[Handles](fcurves/properties.md#^rst-8339f611ce5b3fd2)**
Each keyframe has two handles -- points that can be dragged around to influence
the shape of the curve around it.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_introduction_f-curve-example.png).
A simple curve. The discs are keyframes, and the circles are their handles.

**See also**
See [F-Curves](fcurves/introduction.md) for more info.

### Navigation

Section anchor. ^rst-577654407fae11b8

As with most editors, you can:

**Pan**
Pan the view by dragging with **MMB**.
**Zoom**
Zoom in and out with the mouse **Wheel**.
**Scale View**
Scale the view horizontally or vertically by dragging with **Ctrl-MMB**.

You can also use the scrollbars.

**Tip**
You can focus the view on the curve of an animated property by right clicking it and choosing
**View in Graph Editor**. If you want to set up a hotkey for this, you need to open
the [Keymap](../preferences/keymap.md) preferences, open the *User Interface* category,
click *Add New*, fill in the operator name `anim.view_curve_in_graph_editor`, and finally choose
a shortcut. Normally this can be done more easily by right clicking the context menu item and
choosing *Assign Shortcut*, but in this case, the shortcut would be added to the wrong category
and not work.

Reference anchor: `graph_editor-2d-cursor`. ^rst-653782cf76cf2e7c

Reference anchor: `bpy.types.SpaceGraphEditor.cursor`. ^rst-ea37cdf8f1cfb436

### Playhead & 2D Cursor

Section anchor. ^rst-3702de39555dac7b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_introduction_2dcursor.png).
> Figure option: :align: right
Graph Editor 2D Cursor.

The current frame is represented by a vertical blue line called the *Playhead*.
Like other [Animation Editors](../../animation/animation_editors.md),
you can move it by clicking or dragging with **LMB** in the scrubbing area at the top.

Combined with the horizontal blue line, the Playhead forms the *2D Cursor*
which can be used as a [pivot point](../3dview/controls/pivot_point/index.md)
for rotating and scaling. You can disable the horizontal line using
**View → Show Cursor** or **Sidebar → View → Show Cursor**.

The 2D Cursor can be moved by clicking or dragging with **Shift-RMB**
or by adjusting its coordinates in the [View tab](introduction.md#^rst-367bc0dd7a4c4bc9) of the Sidebar.

## Header

Section anchor. ^rst-a9e79f626767205d

Reference anchor: `graph-view-menu`. ^rst-32c0f463659c458b

### View Menu

Section anchor. ^rst-4db1e62f394a520d

**Sidebar **N****
Shows or hides the [Sidebar Region](../../interface/window_system/regions.md#^rst-c22970fcbe61abc1).
**Adjust Last Operation**
Displays a pop-up panel to alter properties of the last
completed operation. See [bpy.ops.screen.redo_last](../../interface/undo_redo.md#^rst-aef268894086f8e8).
**Channels**
Shows or hides the [Channels Region](channels/introduction.md#^rst-a7dc18cc408e15c4).
**Playback Controls**
Show or hide the [Playback Controls](../../animation/animation_editors.md#^rst-e6b11d54c7141719).

----------

**Frame Selected **NumpadPeriod****
Pans and zooms the view to focus on the selected keyframes.
**Frame All **Home****
Pans and zooms the view to show all keyframes.

Reference anchor: `bpy.ops.graph.local_view`. ^rst-820d1173a45aa8dc

**Local View **NumpadSlash**, **Slash****
Isolates the selected F-Curves in the Graph Editor view.

While Local View is enabled, only the isolated F-Curves are visible
and editable in the Graph Editor.

Use the operator again to restore the normal view and show all F-Curves.

**Frame Scene/Preview Range**
Reset the horizontal view to the current scene frame range,
taking the preview range into account if it is active.
**Go to Current Frame **Numpad0****
Centers the area to the Playhead.

----------

**Realtime Updates**
Whether to update other views (such as the 3D Viewport) while you're moving keyframes around.
If disabled, the other views only get updated once you finish the move.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_keyframes_introduction_sliders.png).
> Figure option: :align: right
Sliders.

**Show Sliders**
Shows a value slider next to each channel. Adjusting such a slider automatically creates a keyframe.
**Auto-Merge Keyframes**
Automatically merge keyframes that end up on the same frame after transformation.

Reference anchor: `bpy.types.SpaceGraphEditor.use_auto_lock_translation_axis`. ^rst-b3632cf5c2278efc

**Auto-Lock Key Axis**
Automatically locks the movement of keyframes to the axis that best matches the direction
of the mouse cursor.

----------

**Show Markers**
Shows the marker region. When disabled, the [Marker Menu](introduction.md#^rst-c5d9472d84e2be61) is also hidden
and marker operators are not available in this editor.
**Show Cursor**
Toggles the visibility of the horizontal blue line (see [Playhead & 2D Cursor](introduction.md#^rst-3702de39555dac7b)).

Reference anchor: `bpy.types.SpaceGraphEditor.show_seconds`. ^rst-dfa4e6ea8dfb4de4

**Use Timecode **Ctrl-T****
Show timing in seconds instead of frames.
As an example, the timestamp [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/graph_editor/introduction.rst) means "1 minute, 3 seconds, 2 frames."
**Sync Visible Range**
Synchronizes the horizontal panning and scale of the editor
with other time-based editors that also have this option enabled.
That way, they always show the same section of time.

----------

Reference anchor: `bpy.types.SpaceGraphEditor.show_extrapolation`. ^rst-723f7e3f2ffda5a3

**Show Extrapolation**
Toggles the visibility of the [extrapolated](channels/editing.md#^rst-9db375b45f573841)
portion of curves.
**Show Handles **Ctrl-H****
Toggles the display of keyframe handles.
**Only Selected Keyframes Handles**
Only shows the handles for the selected keyframes.

----------

Reference anchor: `graph-preview-range`. ^rst-e95e36fee0cc9c51

Reference anchor: `bpy.ops.anim.previewrange_set`. ^rst-e7dcfd759283f4f3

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

**Toggle Dope Sheet**
Changes the area's editor to the [Dope Sheet Editor](../dope_sheet/introduction.md).

----------

**Area**
Area controls. See the [user interface](../../interface/window_system/areas.md)
documentation for more information.

### Select Menu

Section anchor. ^rst-6462518e4f96ea53

Reference anchor: `bpy.ops.graph.select_all`. ^rst-83721178e107d592

**All **A****
Selects all keyframes and handles.
**None **Alt-A****
Clears the selection.
**Invert **Ctrl-I****
Inverts the selection.

----------

Reference anchor: `bpy.ops.graph.select_box`. ^rst-6b51b00f56551e8e

**[Box Select](../../interface/selecting.md#^rst-a9dcca8b5079732f) **B****
Lets you drag a box and selects the keyframes and handles inside it.
**Box Select (Axis Range) **Alt-B****
Lets you drag a box and selects the keyframes and handles inside the corresponding time range,
even if they're above or below the box.
**Box Select (Include Handles)**
Selects keyframes and their handles inside the defined box.
**[Circle Select](../../interface/selecting.md#^rst-620302cd33112670) **C****
Displays a circle around the cursor, which you can drag over keyframes and handles to select them.
**[Lasso Select](../../interface/selecting.md#^rst-d71409a5838f4312) **Ctrl-RMB****
Lets you draw a freehand shape and selects the keyframes and handles inside it.

----------

Reference anchor: `bpy.ops.graph.select_column`. ^rst-24859859917632e5

**Columns on Selected Keys **K****
Selects keys that are on the same frame as a key that's already selected.
**Column on Current Frame **Ctrl-K****
Selects all the keys that are on the current frame.
**Columns on Selected Markers **Shift-K****
Selects keys that are on the same frame as a selected [marker](../../animation/markers.md).
**Between Selected Markers **Alt-K****
Selects keys that lie between the leftmost and rightmost selected markers.

----------

Reference anchor: `bpy.ops.graph.select_leftright`. ^rst-708f12e09c3c6713

**Before Current Frame **[****
Select the keys that lie before (or on) the current frame.
You can also click **Shift-Ctrl-LMB** anywhere to the left of the Playhead.
**After Current Frame **]****
Select the keys that lie after (or on) the current frame.
You can also click **Shift-Ctrl-LMB** anywhere to the right of the Playhead.

----------

Reference anchor: `bpy.ops.graph.select_key_handles`. ^rst-2037ebd4ffeb6e67

**Select Handles**
Selects the handles of the currently selected keyframes.
**Select Keys**
Selects the keyframes of the currently selected handles.

----------

Reference anchor: `bpy.ops.graph.select_more`. ^rst-c2395dbc4ce96d60

Reference anchor: `bpy.ops.graph.select_less`. ^rst-77ac33f6f1b874c8

**Select More **Ctrl-NumpadPlus****
Expands the selection to include the neighbors (in time) of the currently selected keys.
**Select Less **Ctrl-NumpadMinus****
Deselects keyframes with fewer than two selected neighbors.

----------

Reference anchor: `bpy.ops.graph.select_linked`. ^rst-a1098c3f1011af33

**Select Linked**
Selects keys that are on the same curve as a key that's already selected.

### Marker Menu

Section anchor. ^rst-c5d9472d84e2be61

[Markers](../../animation/markers.md) are used to denote frames with key points or significant events
within an animation. Like with most animation editors, they're shown at the bottom.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_introduction_markers.png).
Markers in animation editor.

For descriptions of the different marker tools, see [Editing Markers](../../animation/markers.md#^rst-21f37988cb6c613a).

### Channel Menu

Section anchor. ^rst-bcb48bbd98ee1a18

See [Editing Channels](channels/editing.md).

### Key Menu

Section anchor. ^rst-dd79f98243962ebe

See [Editing F-Curves](fcurves/editing.md).

### Normalize

Section anchor. ^rst-264fb7351a4298c2

Scales the display of each curve so that they all (appear to) occupy the same value range,
going from -1 to 1. This can make editing easier when you're working with curves whose value
ranges are far apart.

When you enable this option, the view is zoomed accordingly and the area outside the normalized
value range is darkened.

If a preview range is defined, keyframes within the range are normalized,
while the others are scaled proportionally.

#### Auto Normalization

Section anchor. ^rst-985ecb0b5d258dee

Automatically recalculate curve normalization on every curve edit.

### View Controls

Section anchor. ^rst-4bdf4ab7c5c91122

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_introduction_header-view.png).
View controls.

**Show Only Selected**
Only show curves belonging to objects/bones/... that are selected.
**Show Hidden**
Show keyframes from objects/bones/... that are hidden.
**Show Only Errors**
Only show channels that have errors (for example, because they try to animate a property that doesn't
exist on the object).
**Create Ghost Curves (framed F-Curve icon)**
Creates a snapshot of the current curves and shows it in the background
so that you can use it as a reference. Click the button again to clear the snapshot.
**Filter (funnel icon)**
**Search**
Filters the channel list by a search term.

**Filtering Collection**
Select a collection to only show keyframes from objects in that collection.

**Filter by Type**
Filter curves by property type.

**Sort Data-Blocks**
Sorts data-blocks alphabetically to make them easier to find.

If your playback speed suffers because of this
(should only really be an issue when working with lots of objects),
you can turn it off.

### Transform Controls

Section anchor. ^rst-c86b50e4411fc48a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_introduction_header-edit.png).
Transform controls.

**Pivot Point**
Pivot point for rotating and scaling.

**Bounding Box Center**
Center of the smallest possible box around the selected keyframes.
2D Cursor
The intersection between the Playhead and the horizontal Cursor line.
**Individual Centers**
Rotate/scale each handle around its keyframe.

Reference anchor: `bpy.types.ToolSettings.use_snap_anim`. ^rst-7127c1acc2291274

**Snap**
The icon toggles snapping on or off. The dropdown offers the following options:

Reference anchor: `bpy.types.ToolSettings.snap_anim_element`. ^rst-1d53d481f142c0e5

**Snap To**
Type of element to snap to.

- :Frame: Snap to full frames.
- :Second: Snap to seconds.
- :Nearest Marker: Snap to the nearest [Marker](../../animation/markers.md).

Reference anchor: `bpy.types.ToolSettings.use_snap_time_absolute`. ^rst-6e987a2f02accb56

**Absolute Time Snap**
When disabled, keyframes will move in increments of *Snap To*.
For example, if you selected *Second* and have a keyframe that's currently on
0:06+5, dragging it to the right will snap it to 0:07+5. Its time
increases by a second, and its subsecond offset of 5 frames remains the same.

When enabled, keyframes will snap to multiples of *Snap To*.
Taking the above example, the keyframe would snap to 0:07+0,
removing the subsecond offset.

**Proportional Editing **O****
See [Proportional Editing](../3dview/controls/proportional_editing.md).

## Playback Controls

Section anchor. ^rst-fa7c4f36ff73c8e9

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

## Sidebar Region

Section anchor. ^rst-caf955b4f771aff5

Reference anchor: `bpy.types.SpaceGraphEditor.show_cursor`. ^rst-1cb0b0833b0e307d

Reference anchor: `graph_editor-view-properties`. ^rst-367bc0dd7a4c4bc9

### View Tab

Section anchor. ^rst-b5d18007387b1e09

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_introduction_view-panel.png).
> Figure option: :align: right
View Tab.

**Show Cursor**
Toggles the visibility of the [2D Cursor](introduction.md#^rst-653782cf76cf2e7c)'s horizontal line.
**Cursor X, Y**
Shows, and lets you change, the X coordinate (current frame) and Y coordinate (value) of the 2D Cursor.
**Cursor to Selection**
Places the 2D Cursor at the average time and value of the selected keyframes.
**Cursor Value to Selection**
Places the 2D Cursor at the average value of the selected keyframes, leaving its time unchanged.

### F-Curve Tab

Section anchor. ^rst-53d3b750042442d9

See [F-Curve Properties](fcurves/properties.md).

### Modifiers Tab

Section anchor. ^rst-f30be59f503e135c

See [F-Curve Modifiers](fcurves/modifiers.md).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/graph_editor/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/graph_editor/introduction.html)
