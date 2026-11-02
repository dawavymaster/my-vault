---
title: "Markers"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/markers.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/markers.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/markers.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

Reference anchor: `bpy.types.TimelineMarker`. ^rst-68cdd7266ebfb6b9

Reference anchor: `bpy.ops.marker`. ^rst-81c153befdf5d69c

# Markers

Section anchor. ^rst-ac8ecb0984c7f4a3

Markers are used to denote frames with key points or significant events within an animation.
E.g. it could be that a character's animation starts, the camera changes position, or a door opens.
Markers can be given names to make them more meaningful at a quick glance.
They are available in many of Blender's editors.

**Note**
Unlike keyframes, markers are always placed at a whole frame number, you cannot set a marker at frame 2.5.

Markers can be created and edited in the following editors:

- [Graph Editor](../editors/graph_editor/introduction.md)
- [Dope Sheet](../editors/dope_sheet/introduction.md)
- [NLA Editor](../editors/nla/index.md)
- [Video Sequence Editor](../video_editing/index.md)

**Note**
A marker created in one of these editors will also appear in all others that support them.

Reference anchor: `marker-types`. ^rst-491c91f8e7942bfd

## Types

Section anchor. ^rst-03574a0e095eec2a

Blender supports two types of markers: *timeline markers* and *pose markers*.

- **Timeline Markers** -- Mark specific frames in the scene's timeline.
They are shared across animation editors and can be used to identify important events,
animation transitions, or other points of interest.

See [Timeline Markers](markers.md) for more information.

- **Pose Markers** -- Mark specific frames within an [Action](actions.md),
allowing poses or shape key configurations to be identified and organized.

Unlike timeline markers, pose markers belong to an individual Action rather than the scene.
They are displayed in the *Action Editor* and *Shape Key Editor* modes of the Dope Sheet
when the corresponding Action is active.

Pose markers can be used to label key poses, identify important animation states,
and make it easier to navigate and reuse poses within an Action.

Existing timeline markers can be converted into pose markers using
[Convert to Pose Markers](markers.md#^rst-1b5b36a4d6460d45).

## Visualization

Section anchor. ^rst-5c8095b2ae8778ac

In the supported editors, if at least one is created, markers are visualized
in a separate row at their bottom.
This area can be disabled per editor via the **View → Show Markers** menu option.

**Note**
While the markers area is disabled, markers operators are not available in that editor,
and in the header the *Marker* menu is hidden.

### Standard

Section anchor. ^rst-750171b7764a906b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_markers_standard.png).
> Figure option: :align: right
Regular markers are shown as small white triangles, empty if unselected or filled if selected,
and with a dashed line that covers the editor height at the corresponding frame.
If they have a name, this is shown to their right in white.

### 3D Viewport

Section anchor. ^rst-124dfec45ba3162e

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_markers_3d-view.png).
> Figure option: :align: right
The 3D Viewport does not allow you to create, edit or remove markers,
but it shows their name in the Object Info in the upper left corner,
when on their frame.

### Pose Markers

Section anchor. ^rst-8bb868e8c49e94b7

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_markers_pose.png).
> Figure option: :align: right
Pose markers show a diamond-shaped icon in the Dope Sheet.
In the NLA editor pose markers are shown as a red dashed line inside the relative action strip.

> Source layout/condition: `container lead`. Content below is preserved without Sphinx layout/conditional evaluation.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/markers.rst#L102).

Reference anchor: `bpy.ops.marker.add`. ^rst-34aeac47660eb760

## Add Marker

Section anchor. ^rst-474457784a0c927a

**UI reference**
:Mode:      All modes
:Menu:      **Marker → Add Marker**
:Shortcut:  **M**
The simplest way to add a marker is to move to the frame where you would like it to appear,
and press **M**.

**Hint**
Markers can also be added during playback.

Reference anchor: `marker-pose-add`. ^rst-258297605ce01fd7

### Pose Markers

Section anchor. ^rst-ef89329d4742516b

If [bpy.types.SpaceDopeSheetEditor.show_pose_markers](markers.md#^rst-d8db89df9ece8c7b) is enabled, a pose marker is added.

Reference anchor: `bpy.ops.marker.select`. ^rst-9007bd376258a782

## Selecting

Section anchor. ^rst-8784182ec6e4258d

**UI reference**
:Mode:      All modes
:Shortcut:  **LMB**
Click **LMB** on the marker's triangle to select it.
Use **Shift-LMB** to select multiple markers.

In the Graph Editor, Dope Sheet, NLA Editor, Timeline, and Video Sequence Editor,
you can also select all markers with **A** while hovering the mouse over the marker row,
and apply selection tools on them like Box Select, etc.
(as usual, **LMB** to select, **RMB** to deselect).
The corresponding options are found in the Select menu of these editors.

Reference anchor: `animation-markers-editing`. ^rst-21f37988cb6c613a

## Editing

Section anchor. ^rst-e6dc6f2d2bb769be

Reference anchor: `bpy.ops.marker.duplicate`. ^rst-c95c29bdda86a5ff

### Duplicate Marker

Section anchor. ^rst-41d4fe017a759d32

**UI reference**
:Mode:      All modes
:Menu:      **Marker → Duplicate Marker**
:Shortcut:  **Shift-D**
You can duplicate the selected markers by pressing **Shift-D**. Once duplicated,
the new ones are automatically placed in select mode, so you can move them to the desired location.

**Note**
Note that unlike most other duplications in Blender,
the names of the duplicated markers are not altered at all
(no `.001` numeric counter append).

Reference anchor: `bpy.ops.marker.make_links_scene`. ^rst-7b90a197d8fc1480

### Duplicate Marker to Scene

Section anchor. ^rst-7310309ee51dcafa

**UI reference**
:Mode:      All modes
:Menu:      **Marker → Duplicate Marker to Scene...**
Duplicates the selected markers into another scene.

Reference anchor: `bpy.ops.marker.delete`. ^rst-dab60cfccaa1c9b7

### Delete Marker

Section anchor. ^rst-e050d033687f4160

**UI reference**
:Mode:      All modes
:Menu:      **Marker → Delete Marker**
:Shortcut:  **X**
To delete the selected markers simply press **X**,
and confirm the pop-up message with **LMB**.

### Rename Marker

Section anchor. ^rst-017dc1d5c698b945

**UI reference**
:Mode:      All modes
:Menu:      **Marker → Rename Marker**
:Shortcut:  **F2**
Having dozens of markers scattered throughout your scene's time will not help you much unless you
know what they stand for. You can name a marker by selecting it, pressing **F2**,
typing the name, and press **Return**

Reference anchor: `bpy.ops.marker.move`. ^rst-3f3e632085d15514

### Move Marker

Section anchor. ^rst-271c66f0c3660554

**UI reference**
:Mode:      All modes
:Menu:      **Marker → Move Marker**
:Shortcut:  **G**
Once you have one or more markers selected, press **G**,
while hovering with the mouse over the marker bar,
to move them, and confirm the move with **LMB** or **Return**
(as usual, cancel the move with **RMB**, or **Esc**).
Or drag them with the **LMB**.

By default, you move the markers in one-frame steps, but if you hold **Ctrl**,
the markers will move in steps corresponding to 1 second (according to the scene's *FPS*).

### Select

Section anchor. ^rst-bd796943862689ce

**UI reference**
:Mode:      All modes
:Menu:      **Marker → Select**
Convenient operators for selecting Marks; see [bpy.ops.marker.select](markers.md#^rst-9007bd376258a782) for more information on selecting Markers.

Reference anchor: `bpy.ops.marker.select_all`. ^rst-4e7e1b117b1a9238

**All **A****
Selects all Markers.
**None **Ctrl-A****
Deselects any already selected Markers.
**Invert **Ctrl-I****
Select all unselected Markers and deselects all selected Markers.

Reference anchor: `bpy.ops.marker.select_leftright`. ^rst-c10f3f20f5e0eff0

**Before Current Frame **[****
Selects all markers before the current frame, including the marker on the current frame if one exists.
**After Current Frame **]****
Selects all markers after the current frame, including the marker on the current frame if one exists.

**Tip**
Markers can also be selected interactively by clicking with **Ctrl-LMB** on either side of the playhead.

Reference anchor: `bpy.types.SpaceDopeSheetEditor.show_pose_markers`. ^rst-d8db89df9ece8c7b

### Show Pose Markers

Section anchor. ^rst-371c8e5d8f056b88

**UI reference**
:Editor:    Dope Sheet
:Mode:      Action Editor or Shape Keys Editor mode
:Menu:      **Marker → Show Pose Markers**
Shows markers belonging to the active action instead of scene markers.

Reference anchor: `bpy.ops.action.markers_make_local`. ^rst-1b5b36a4d6460d45

### Convert to Pose Markers

Section anchor. ^rst-ac6e656697c6b84f

**UI reference**
:Editor:    Dope Sheet (Action Editor mode only)
:Menu:      **Marker → Convert to Pose Markers**
Converts timeline markers into [Pose Markers](markers.md#^rst-491c91f8e7942bfd)
associated with the active Action.

The original timeline markers are removed during conversion.
To preserve them, duplicate the markers before converting.

Reference anchor: `bpy.ops.screen.marker_jump`. ^rst-fe90b16dc70a0e2c

### Jump to Next/Previous Marker

Section anchor. ^rst-4e9cd16cf509c219

**UI reference**
:Mode:      All modes
:Menu:      **Marker → Jump to Next/Previous Marker**
Moves the Playhead to the next/previous marker relative to the current frame.

Reference anchor: `bpy.ops.marker.camera_bind`. ^rst-1e5c9ca88f95bf65

## Bind Camera to Markers

Section anchor. ^rst-666ce340a650397a

**UI reference**
:Mode:      All modes
:Menu:      **Marker → Bind Camera to Markers**
:Shortcut:  **Ctrl-B**
*Bind Camera to Markers* allows markers to be used to set the active object as the active camera.

To use this operator, select the object to become the active camera
and select a marker to bind the active camera to.
If no marker is selected when the operator is applied, a marker will be added.
When an object is bound to a marker, the marker will be renamed to the name of the active object.
These markers also have a camera icon next to the left of the name
to easily distinguish them from other informative markers.

These markers can be moved to change the frame at which
the active camera is changed to the object the marker is bound to.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/markers.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/markers.html)
