---
title: "Track"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: movie_clip/tracking/clip/editing/track.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/editing/track.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/editing/track.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Track

Section anchor. ^rst-effd5282b9760ba7

## Transform

Section anchor. ^rst-7a81dcd47494668d

**Todo: Add this information.**
Reference anchor: `bpy.ops.clip.track_markers`. ^rst-152491ecbbe64230

## Track Motion

Section anchor. ^rst-d8adbca70133dad2

The Track Motion menu is used to perform tracking of selected tracks
(i.e. following the selected feature from frame to frame).

This operator depends on settings from the Tracking Settings panel.
If during sequence tracking the algorithm fails to track some markers,
they will be disabled and tracking will continue for the rest of the markers.
If the algorithm fails when tracking frame-by-frame, the marker is not disabled,
and the most likely position of the feature on the next frame is used.

### Backwards

Section anchor. ^rst-3508d1b8e0c904fe

**UI reference**
:Mode:      Tracking
:Menu:      **Track → Track Motion → Backwards**
:Shortcut:  **Shift-Ctrl-T**
Tracks the motion backward along the sequence.

### Frame Backwards

Section anchor. ^rst-97d125631a14a4b2

**UI reference**
:Mode:      Tracking
:Menu:      **Track → Track Motion → Frame Backwards**
:Shortcut:  **Alt-Left**
Tracks the motion backward by one frame.

### Forwards

Section anchor. ^rst-8809fecad9b984f0

**UI reference**
:Mode:      Tracking
:Menu:      **Track → Track Motion → Forwards**
:Shortcut:  **Ctrl-T**
Tracks the motion forward along the whole sequence.

### Frame Forwards

Section anchor. ^rst-6417d6d0dce9065f

**UI reference**
:Mode:      Tracking
:Menu:      **Track → Track Motion → Frame Forwards**
:Shortcut:  **Alt-Right**
Tracks the motion forward one frame.

## Clear

Section anchor. ^rst-a009a0908621111d

Reference anchor: `bpy.ops.clip.clear_track_path`. ^rst-ec255f4b3f59134f

### Before

Section anchor. ^rst-65ef096e1da0930e

**UI reference**
:Mode:      Tracking
:Menu:      **Track → Clear → Before**
:Shortcut:  **Shift-T**
Deletes all tracked and keyframed markers after the current frame for all selected tracks.

**Clear Active**
Limits clear action to only active track (as opposite to all selected ones).

### After

Section anchor. ^rst-e9f064a74ef2da73

**UI reference**
:Mode:      Tracking
:Menu:      **Track → Clear → After**
:Shortcut:  **Alt-T**
Deletes all tracked and keyframed markers before the current frame for all selected tracks.

**Clear Active**
Limits clear action to only active track (as opposite to all selected ones).

### Track Path

Section anchor. ^rst-b12c687b4168e764

**UI reference**
:Mode:      Tracking
:Menu:      **Track → Clear → Track Path**
:Shortcut:  **Shift-Alt-T**
Clears all markers except the current one from all selected tracks.

**Clear Active**
Limits clear action to only active track (as opposite to all selected ones).

### Clear Solution

Section anchor. ^rst-cb2e979fd15a9551

**Todo: Add this information.**
Reference anchor: `bpy.ops.clip.refine_markers`. ^rst-2ca4e1c56e55bca8

## Refine

Section anchor. ^rst-a51105c166ee581a

This operator will run a tracker from previous keyframe to current frame for all selected markers.
Current markers positions are considering initial position guess
which could be updated by a tracker for better match.

Useful in cases when feature disappears from the frame and then appears again. Usage in this case is the following:

- When feature point re-appeared on frame, manually place marker on it.
- Use Refine Markers operation to allow tracker to find a better match.

Depending on direction of tracking use either *Forwards* or *Backwards* refining.
Accordingly if tracking happens forwards, use *Refine Forwards*, otherwise use *Refine Backwards*.

### Backwards

Section anchor. ^rst-180862cb0410a094

**UI reference**
:Mode:      Tracking
:Menu:      **Track → Refine → Backwards**
Refine the track backwards.

### Forwards

Section anchor. ^rst-e37918c8a15b409b

**UI reference**
:Mode:      Tracking
:Menu:      **Track → Refine → Forwards**
Refine the track forwards.

Reference anchor: `bpy.ops.clip.add_marker_move`. ^rst-e148cd34e5ad0779

## Add Marker

Section anchor. ^rst-efd21cdef4ec4208

**UI reference**
:Mode:      Tracking
:Menu:      **Track → Add Marker**
Places a new marker at the position of the mouse
(which is under the button in this case, not ideal but it is just how things work)
and then it can be moved to the needed location. When it is moved to the desired position,
**LMB** can be used to finish placing the new marker.
Also, **Return** and **Spacebar** can be used to finish placing the marker.
But it is faster to use **Ctrl-LMB** to place markers directly on the footage.
This shortcut will place the marker in the place you have clicked.

In addition to this until you have released the mouse button,
you can adjust the marker position by moving the mouse and
using the track preview widget to control how accurately the marker is placed.

Reference anchor: `bpy.ops.clip.detect_features`. ^rst-dc54b18785de578d

## Detect Features

Section anchor. ^rst-59e17eaef679eedf

**UI reference**
:Mode:      Tracking
:Menu:      **Track → Detect Features**
Detects all possible features on the current frame and places markers at these features.
This operator does not take other frames into account,
so it might place markers on features which belong to moving objects.
If the camera is turning away from this shot,
no markers could be present within the frames after the camera moved away.

There are several properties for this operator:

**Placement**
Controls where to place markers.

**Whole Frame**
Places markers throughout the whole frame.
**Inside Annotated Area**
Places markers inside the area outlined with the [tool-annotate](../../../../interface/annotate_tool.md#^rst-e2ad740a3ed4f064).
This can be used to outline some areas with interesting features
and place markers only inside the outlined area.
**Outside Annotated Area**
Places markers outside the area outlined with the [tool-annotate](../../../../interface/annotate_tool.md#^rst-e2ad740a3ed4f064).
This can be used to outline areas of no interest (like trees, humans, etc.)
and place markers outside of these areas.
**Margin**
Controls the distance from the image boundary for created markers.
If markers are placed too close to the image boundary,
they will fail to track really quickly and they should be deleted manually.
To reduce the amount of manual clean-up, this parameter can be used.
**Threshold**
Limits minimal threshold for placing markers.
This value comes from the feature detection algorithm and it means:
low values means most probably this feature would fail to track very soon,
high value means it is not much such track.
Amount of markers to be added can be controlled with this value.
**Distance**
Defines the minimal distance between placed markers.
It is needed to prevent markers from being placed too close to each other
(such placement can confuse the camera solver).

Reference anchor: `clip-tracking-plane`. ^rst-5f2a2313a0d6e282

Reference anchor: `bpy.ops.clip.create_plane_track`. ^rst-e0fcbd97dc41c396

## Create Plane Track

Section anchor. ^rst-749860d72b960727

**UI reference**
:Mode:      Tracking
:Menu:      **Track → Create Plane Track**
The *Create Plane Track* operator creates a new plane track.
Planar tracking takes advantage of the fact that there are often planar surfaces in footage,
by attaching markers to points on these flat planes.
It can be used to replace things like billboards and screens on the footage with another image or video.
It also might be used for masking.

This button will create a plane object
which is deforming in the same way as plane defined by all selected point tracks.
At least four feature points tracked across the footage which belongs to
the plane you want to replace are needed. More tracks will give better estimation of plane motion.

Feature points used to estimate plane motion could be used from any place on the plane,
meaning it's not necessarily need to be corners. Corners are not always easy to be tracked,
they might be occluded. In this case you can position tracked features that lay on the same plane
far away from the actual plane which should be replaced.

This provides more information about the possible deformation of the marker in following frames,
and such markers can be tracked even if partially occluded (appear and disappear during the time).
It is only required that two neighbor frames have at least four common tracks.

An image can be projected onto the plane with
the [Plane Track Deform Node](../../../../compositing/types/tracking/plane_track_deform.md) compositing node.

Reference anchor: `bpy.ops.clip.solve_camera`. ^rst-6e5f864e6778cad4

## Solve Camera/Object Motion

Section anchor. ^rst-71f2213160b99340

**UI reference**
:Mode:      Tracking
:Menu:      **Track → Solve Camera/Object Motion**
The *Solve Camera/Object Motion* operator solves the motion of the camera or the
selected [tracked object](../sidebar/track/objects.md),
using all tracks placed on the footage and two keyframes specified on this panel.
There are some requirements:

- There should be at least eight common tracks on the both of the selected keyframes.
- There should be noticeable parallax effects between these two keyframes.

If everything goes smoothly during the solve, the average reprojection error is reported to
the information space and to the Clip editor header. Reprojection error means the average
distance between reconstructed 3D position of tracks projected back to footage and
original position of tracks. Basically, reprojection error below 0.3 means accurate reprojection,
(0.3 - 3.0) means quite nice solving which still can be used.
Values above 3 means some tracks should be tracked more accurately,
or that values for focal length or distortion coefficients were set incorrectly.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/editing/track.rst#L303).

Reference anchor: `bpy.ops.clip.join_tracks`. ^rst-068c5e060291a1de

## Join Tracks

Section anchor. ^rst-a3e8845ca6a68b2f

**UI reference**
:Mode:      Tracking
:Menu:      **Track → Join Tracks**
:Shortcut:  **Ctrl-J**
This operator joins all selected tracks into one.
Selected tracks should not have common tracked or keyframed markers at the same frame.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/editing/track.rst#L320).

Reference anchor: `bpy.ops.clip.average_tracks`. ^rst-ee3bd6d73f93be2d

## Average Tracks

Section anchor. ^rst-b99cce73b3f012f1

**UI reference**
:Mode:      Tracking
:Menu:      **Track → Average Tracks**
The Average Tracks operator creates a new tracking marker by averaging the data from the selected tracks.
This can be used to improve stability of tracking on blurry or non-very-sharp feature shapes.
The operator takes into account all [Marker properties](../sidebar/track/marker.md)
however, disabled markers do not affect the averaging.

Gaps in the original tracks will be linearly interpolated, to reduce result track jump.
Note that this only applies to gaps "in between".
This means that if a track does not have markers in the beginning or end of it,
there is nothing to interpolate with and the resulting track will jump.

**Keep Original**
When enabled, the selected tracks are *not* deleted.

## Copy Tracks

Section anchor. ^rst-47ef861ffb8730d7

**Todo: Add this information.**
## Paste Tracks

Section anchor. ^rst-577e8e074d0b365c

**Todo: Add this information.**
## Animation

Section anchor. ^rst-41aaf8a684695b1b

**Todo: Add this information.**
## Show/Hide

Section anchor. ^rst-8a643a69c485c55f

**Todo: Add this information.**
## Clean Up

Section anchor. ^rst-2fb2a186674e6cad

Reference anchor: `bpy.ops.clip.clean_tracks`. ^rst-12e17b4fd839e788

### Clean Tracks

Section anchor. ^rst-0418ccfd619bf7d6

**UI reference**
:Mode:      Tracking
:Menu:      **Track → Clean Up → Clean Tracks**
Identifies all tracks which match settings from above and performs desired action on them.

**Tracked Frames**
Tracks or tracked segments shorter than this number of frames will be removed.
**Reprojection Error**
Tracks which have reprojection error higher than this value will be removed.
**Action**
Several actions can be performed for bad tracks.

**Select**
They can simply be selected.
**Delete Track**
The whole track can be deleted.
**Delete Segments**
Bad segments of tracked sequence can be removed.

Reference anchor: `bpy.ops.clip.filter_tracks`. ^rst-8708aec904173593

### Filter Tracks

Section anchor. ^rst-44b2763f71af8775

**UI reference**
:Mode:      Tracking
:Menu:      **Track → Clean Up → Filter Tracks**
This operator deletes obviously bad tracks (for example, the ones which are too short).
Additionally, it identifies tracks which have suspicious spikes in their motion and selects them.

Reference anchor: `bpy.ops.clip.delete_track`. ^rst-dbc751199e9f2935

## Delete Track

Section anchor. ^rst-3caf2e1445b8193f

**UI reference**
:Mode:      Tracking
:Menu:      **Track → Delete Track**
:Shortcut:  **X**
Delete all selected tracks.

Reference anchor: `bpy.ops.clip.delete_marker`. ^rst-ecc3c8b78b2e6371

## Delete Marker

Section anchor. ^rst-c8dd19fa869ad1a7

**UI reference**
:Mode:      Tracking
:Menu:      **Track → Delete Marker**
:Shortcut:  **Shift-X**
**Todo: Add this information.**

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/editing/track.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/movie_clip/tracking/clip/editing/track.html)
