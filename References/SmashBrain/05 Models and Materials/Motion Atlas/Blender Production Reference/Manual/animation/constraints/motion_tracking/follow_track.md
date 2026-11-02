---
title: "Follow Track Constraint"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/constraints/motion_tracking/follow_track.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/motion_tracking/follow_track.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/motion_tracking/follow_track.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Object Constraints; Follow Track Constraint
Reference anchor: `bpy.types.FollowTrackConstraint`. ^rst-8888e632d0e9eab8

# Follow Track Constraint

Section anchor. ^rst-367a4fd3c9574ae9

The *Follow Track* constraint makes an object imitate the movement of a
[motion tracking marker](../../../movie_clip/tracking/clip/marker.md). This makes the object appear at the
same position in the render as where the marker appears in the motion-tracked video.

By default, the object follows the 2D motion of the marker in the video on a plane in the 3D world.
However, it's also possible to make the object follow the reconstructed 3D position of the marker.
The latter requires setting up at least eight markers and clicking [bpy.ops.clip.solve_camera](../../../movie_clip/tracking/clip/editing/track.md#^rst-6e5f864e6778cad4).

**See also**
The [bpy.ops.clip.track_to_empty](../../../movie_clip/tracking/clip/editing/reconstruction.md#^rst-0b66a607cd545290) button in the Movie Clip Editor creates an
[Empty](../../../modeling/empties.md) and assigns it this constraint in one click.

## Options

Section anchor. ^rst-f32aef9289545e41

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_motion-tracking_follow-track_panel.png).
Follow Track constraint.

**Active Clip**
Whether the tracking marker is in the scene's [Active Clip](../../../scene_layout/scene/properties.md#^rst-c354d849f72075d8).
If unchecked, a selector appears for choosing another clip.

3D Position
Whether to use the tracking marker's reconstructed world position (instead of its position
in the flat video).

**Undistort**
Whether to use the tracking marker's video position after compensating for lens distortion
(see [Lens settings](../../../movie_clip/tracking/clip/sidebar/track/camera.md#^rst-56649c5d4b4cdded)).
Not available when *3D Position* is checked.

**Frame Method**
How to handle a difference in aspect ratio between the tracked video footage and the rendered image.

**:Stretch:**
The object is positioned as though the video were stretched to exactly match the size of the
rendered image.
**:Fit:**
The object is positioned as though the video were made as large as possible while still keeping
its original aspect ratio and fitting inside the rendered image along both axes.
**:Crop:**
The object is positioned as though the video were made as large as possible while still keeping
its original aspect ratio and fitting inside the rendered image along one axis.

**See also**
The [bpy.ops.clip.set_viewport_background](../../../movie_clip/tracking/clip/editing/clip.md#^rst-7f1793b1554f8d23) button in the Movie Clip Editor sets the video
as the background for the camera. This background can then be resized by setting the same
*Frame Method* in the [bpy.types.CameraBackgroundImage](../../../render/cameras.md#^rst-7a8b559ce6adad3c) panel of the camera's properties.

**Object**
The physical object containing the tracking marker to follow. See the
[Objects Panel](../../../movie_clip/tracking/clip/sidebar/track/objects.md) in the Movie Clip Editor.
If left empty, *Track* will list the markers used to reconstruct the physical camera.

**Track**
The tracking marker to follow.

**Camera**
The Blender camera in whose field of view the constrained object should appear.
If left empty, the scene's [active camera](../../../scene_layout/scene/properties.md#^rst-a94d225794a0e35d) is used.

**Depth Object**
If this object is set, the constrained object will be projected onto its surface.
This can be used to create a facial makeup effect, for example.
Not available when *3D Position* is checked.

**Constraint to F-Curve**
Replaces the constraint by a set of equivalent [keyframes](../../keyframes/introduction.md).

**[bpy.types.constraint.influence](../interface/common.md#^rst-e330c41721f9e171)**
How strongly the constraint affects its owner.

## Example

Section anchor. ^rst-b6e7a246004300be

[Follow Track Example Video ](https://www.youtube.com/watch?v=KZalGrjGKSA)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/motion_tracking/follow_track.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/constraints/motion_tracking/follow_track.html)
