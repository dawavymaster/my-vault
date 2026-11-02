---
title: "Motion Paths"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/motion_paths.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/motion_paths.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/motion_paths.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

Reference anchor: `bpy.types.AnimVizMotionPaths`. ^rst-188fc94fc2ea8bfd

Reference anchor: `bpy.types.MotionPath`. ^rst-513b2ef943de39eb

# Motion Paths

Section anchor. ^rst-289a86e1dfe7bf98

**UI reference**
:Editor:    3D Viewport, Properties
:Mode:      Object Mode
:Panel:     **Properties → Object Properties → Motion Paths**
**UI reference**
:Editor:    3D Viewport, Properties
:Mode:      Pose Mode
:Panel:     **Properties → Armature → Motion Paths**
:Menu:      **Pose → Motion Paths**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_motion-paths_example-object.png).
> Figure option: :width: 400px
An animated cube with its motion path displayed.

The Motion Paths tool allows you to visualize the motion of points as paths over a series of frames.
These points can be object origins and bone joints.

To create or remove motion paths, it is necessary to first select the bones. Then:

1. To show the paths (or update them, if needed), click on the *Calculate Path* button.
1. To hide the paths, click on the *Clear Paths* button.

**Note**
Remember that only selected bones and their paths are affected by these actions!

The paths are shown in red for the section in the past and green for the section in the future.
These colors follow the user preference options "Before Current Frame" and "After Current Frame",
which can be found in the 3D Viewport section.
Each frame is displayed by a small dot on the paths.

The paths are automatically updated when you edit your poses/keyframes,
and they are also active during animation playback. Playing the animation
affects the paths only when using the *Around Frame* type.

## Options

Section anchor. ^rst-ed58d13783a661b2

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_motion-paths_panel.png).
The Motion Paths panel in the Armature tab.

Reference anchor: `bpy.types.AnimVizMotionPaths.type`. ^rst-a607561616114b59

**Paths Type**
Type of range to show for Motion Paths.

**:Around Frame:**
Display paths of points within a fixed number of frames around the current frame.
When you enable this button, you get paths for a given number of frames before and after the current one
**:In Range:**
Display paths of points within specified range.

Reference anchor: `bpy.ops.pose.paths_range_update`. ^rst-c0f4718407c49dec

Reference anchor: `bpy.types.AnimVizMotionPaths.range`. ^rst-f4d203c08b24f3ca

**Calculation Range**
The range of the motion path. Only active when *Paths Type* is set to
*In Range*. Changing this option only takes effect when updating the path, via
the *Update Path* or *Update All Paths* buttons.

**:All Keys:**
Generate a motion path ranging from the first keyframe to the last. Only
the keys of the active object / bone are considered.
**:Selected Keys:**
Same as *All Keys* except that it ranges from the first to the last
*selected* keyframe.
**:Scene Frame Range:**
Use the start & end frames of the scene, or the
[preview range](../editors/graph_editor/introduction.md#^rst-e95e36fee0cc9c51) if active.
**:Manual Range:**
Manually set the start and end frame.

Reference anchor: `bpy.types.AnimVizMotionPaths.frame_start`. ^rst-c360ab6c20bf76cd

Reference anchor: `bpy.types.AnimVizMotionPaths.frame_end`. ^rst-a811b729875b2271

**Frame Range Start, End**
Starting and Ending frame of range of paths to display/calculate
(not for the *Around Frame* type).

Although the start and end frame are always editable, updating the motion
path will change these according to the *Calculation Range* setting. To
ensure your chosen frame range is maintained, choose *Manual Range* there.

Reference anchor: `bpy.types.AnimVizMotionPaths.frame_before`. ^rst-319359587d47481d

Reference anchor: `bpy.types.AnimVizMotionPaths.frame_after`. ^rst-702a7a0dfe82b428

**Frame Range Before, After**
Number of frames to show before and after the current frame
(only for the *Around Frame* type).

Reference anchor: `bpy.types.AnimVizMotionPaths.frame_step`. ^rst-20e3e218cf0e561f

**Step**
Allows displaying one point for every *n* frames on the path.
Mostly useful when you enable the frame number display (see below), to avoid cluttering the 3D Viewport.

Reference anchor: `bpy.types.AnimVizMotionPaths.use_camera_space_bake`. ^rst-a8e437a2fd510bb7

**Bake to Active Camera**
When enabled the motion path is calculated in screen space for the active scene camera.
Note that the resulting motion path will only be useful for that single camera.
Switching cameras using markers is not supported. It will only bake to the camera
that is active when the bake was started.

Reference anchor: `bpy.types.MotionPath.frame_start`. ^rst-507c25152cc2ea31

Reference anchor: `bpy.types.MotionPath.frame_end`. ^rst-6f5d2363bf12e6f4

**Cache/Bone Cache From, To**
These are the start/end frames of the range in which motion paths are shown.
You cannot modify this range without deleting the motion path first.

Reference anchor: `bpy.ops.pose.paths_calculate`. ^rst-a28a8d393e579779

Reference anchor: `bpy.ops.object.paths_calculate`. ^rst-6facca8c5033a67b

**Calculate**
If no paths have been calculated, Calculate Paths will create a new motion path in cache based on
the options specified in the pop-up menu or the [bpy.ops.screen.redo_last](../interface/undo_redo.md#^rst-aef268894086f8e8) panel.
Note, if the current context is an Armature calculating the objects motion paths, and not the bones,
this operator will calculate the motion paths for all the bones within the armature as well.

**Start, End**
These are the start/end frames of the range in which motion paths are shown.
The start frame is *inclusive*, so if you set *Start* to 1,
you will really see the frame 1 as starting point of the paths...

**Bake Location**
Which point on the bones is used when calculating paths.
Only available for bones while in Pose Mode.

- :Heads: Calculates the path position of the bone's heads.
- :Tails: Calculates the path position of the bone's tails.

Reference anchor: `bpy.ops.pose.paths_update`. ^rst-978d096e312387a5

Reference anchor: `bpy.ops.object.paths_update`. ^rst-dd0d6944efbd7a99

**Update Paths**
In the case a path has already been calculated, this operator will update the path shape to the current animation.
To change the frame range of the calculated path, you need to delete the path and calculate it again.

Reference anchor: `bpy.ops.pose.paths_clear`. ^rst-32583b957f86d5f2

Reference anchor: `bpy.ops.object.paths_clear`. ^rst-c21f84317d9752fa

**[icon omitted: x] (Clear Paths)**
Clears paths on all objects/bones or just the selected ones when holding **Shift**.

Reference anchor: `bpy.ops.object.paths_update_visible`. ^rst-35b2ed17170df340

**Update All Paths**
Recalculates the motion paths for all visible objects and poses.

### Display

Section anchor. ^rst-21384a5931514e1a

Reference anchor: `bpy.types.AnimVizMotionPaths.show_frame_numbers`. ^rst-1a161e484a3d9f05

**Frame Numbers**
When enabled, a small number appears next to each frame dot on the path,
which is of course the number of the corresponding frame.

Reference anchor: `bpy.types.AnimVizMotionPaths.show_keyframe_highlight`. ^rst-f8a3fbc6c86b12a7

**Keyframes**
When enabled, big yellow square dots are displayed on motion paths, showing the keyframes of their bones
(i.e. only the paths of keyed bones at a given frame get a yellow dot at this frame).

Reference anchor: `bpy.types.AnimVizMotionPaths.show_keyframe_action_all`. ^rst-6659c5b10e2f3bf1

**\+ Non-Grouped Keyframes**
For bone motion paths, it searches the whole Action for keyframes instead of
in groups with matching name only (this is slower).

Reference anchor: `bpy.types.AnimVizMotionPaths.show_keyframe_numbers`. ^rst-067619b0e0705b6e

**Keyframe Numbers**
When enabled, you will see the numbers of the displayed keyframes,
so this option is obviously only valid when *Show Keys* is enabled.

Reference anchor: `bpy.types.MotionPath.lines`. ^rst-891540d20df34e46

**Lines**
Toggles whether the lines between the points are shown.

Reference anchor: `bpy.types.MotionPath.line_thickness`. ^rst-03d0c848c4dbc6af

**Thickness**
Line thickness for motion path.

Reference anchor: `bpy.types.MotionPath.use_custom_color`. ^rst-ed4eae3d05fd1a00

Reference anchor: `bpy.types.MotionPath.color`. ^rst-c25f5fe067f733c9

**Custom Color**
Use custom color for this motion path. The custom color can be modified for time
before and after the current frame.

## Example

Section anchor. ^rst-8047484f25e8891b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_motion-paths_example-armature.png).
An example of a motion path of an armature.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/motion_paths.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/motion_paths.html)
