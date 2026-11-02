---
title: "Solve"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: movie_clip/tracking/clip/toolbar/solve.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/toolbar/solve.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/toolbar/solve.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Solve

Section anchor. ^rst-d4eb8082bd8cd484

## Plane Track

Section anchor. ^rst-3152b6038e9adb8a

See [bpy.ops.clip.create_plane_track](../editing/track.md#^rst-e0fcbd97dc41c396).

## Solve

Section anchor. ^rst-9c98a009ba07c90a

Reference anchor: `bpy.types.MovieTrackingSettings.use_tripod_solver`. ^rst-91e946db03c4bfd4

**Tripod**
Tripod Motion can be used for footage where the camera does not move and only rotates.
Such footage can't be tracked with a generic solver approach, and
it is impossible to determine the actual feature points in space due to a lack of information.
So this solver will solve only the relative camera rotation and then reproject the feature points into a sphere,
with the same distance between feature and camera for all feature points.

**Note**
This is special type of camera solver and it behaves different from regular solver.
It means using more tracks doesn't imply more accurate solution.
Having 5-10 tracks on frame is likely what shall be commonly used for this kind of solver.

Reference anchor: `bpy.types.MovieTrackingSettings.use_keyframe_selection`. ^rst-076b29381098a27d

**Keyframe**
Automatically select keyframes for initial reconstruction.
This option enables complex algorithms which tries to find a keyframe pair
with minimal reconstruction error and best scene scale guess.

Reference anchor: `bpy.types.MovieTrackingObject.keyframe_a`. ^rst-c471b75be4daaab3

Reference anchor: `bpy.types.MovieTrackingObject.keyframe_b`. ^rst-681db2f1993e13c0

**Keyframe A/B**
Start (A) and End (B) frame of the range used for reconstruction.

**Refine**
Specifies which parameters should be refined during solve.
Such refining is useful when you are not sure about some camera intrinsics,
and solver should try to find the best parameter for those intrinsics.
But you still have to know approximate initial values --
it will fail to find correct values if they were set completely incorrectly initially.

Reference anchor: `bpy.types.MovieTrackingSettings.refine_intrinsics_focal_length`. ^rst-1a9ff14275c39176

**Focal Length**
Refine the camera's [Focal Length](../sidebar/track/camera.md#^rst-3323fa0f145dbebd).

Reference anchor: `bpy.types.MovieTrackingSettings.refine_intrinsics_principal_point`. ^rst-dc47be172b5d7f58

**Optical Center**
Refine the camera's [Optical Center](../sidebar/track/camera.md#^rst-3fcb982ad81edb86).

Reference anchor: `bpy.types.MovieTrackingSettings.refine_intrinsics_radial_distortion`. ^rst-3e64edbdf4ee0c13

**Radial Distortion**
Refine the camera's [Radial Distortion Parameters](../sidebar/track/camera.md#^rst-fdab13ab883bd4b3).

Reference anchor: `bpy.types.MovieTrackingSettings.refine_intrinsics_tangential_distortion`. ^rst-10137002e3d73026

**Tangential Distortion**
Refine the camera's [Tangential Distortion Parameters](../sidebar/track/camera.md#^rst-1cfb2c8795d33828).

Reference anchor: `editors-movie-clip-tracking-clip-solve-motion`. ^rst-63b2892a64011f26

**Solve Camera/Object Motion**
See [bpy.ops.clip.solve_camera](../editing/track.md#^rst-6e5f864e6778cad4).

## Cleanup

Section anchor. ^rst-5cadf30d27e0e8c5

This panel contains operators and their settings which are needed to clean up bad tracks:
tracks which are not tracked long enough or which failed to reconstruct accurately.

**Frames**
Tracks or tracked segments shorter than this number of frames will be removed.

**Error**
Tracks which have reprojection error higher than this value will be removed.

**Type**
Several actions can be performed for bad tracks:

- :Select: They can simply be selected.
- :Delete Track: The whole track can be deleted.
- :Delete Segments: Bad segments of tracked sequence can be removed.

**Clean Tracks**
See [bpy.ops.clip.clean_tracks](../editing/track.md#^rst-12e17b4fd839e788).
**Filter Tracks**
See [bpy.ops.clip.filter_tracks](../editing/track.md#^rst-8708aec904173593).

## Geometry

Section anchor. ^rst-cea3ee17b50a8777

3D Markers to Mesh
See [bpy.ops.clip.bundles_to_mesh](../editing/reconstruction.md#^rst-98cc8c18244d4ae3).
**Link Empty to Track**
See [bpy.ops.clip.track_to_empty](../editing/reconstruction.md#^rst-0b66a607cd545290).

## Orientation

Section anchor. ^rst-9af85486f31fc8ff

Scene orientation tools can be used for orienting object to bundles.

**Floor**
See [bpy.ops.clip.set_origin](../editing/reconstruction.md#^rst-8a21ed7a19ac657f).
**Wall**
See [bpy.ops.clip.set_plane](../editing/reconstruction.md#^rst-b9348bd8e41c84c1).
**Set Origin**
See [bpy.ops.clip.set_plane](../editing/reconstruction.md#^rst-b9348bd8e41c84c1).
**Set X, Y Axis**
See [bpy.ops.clip.set_axis](../editing/reconstruction.md#^rst-6fcb1a7764995583).
**Set Scale**
See [bpy.ops.clip.set_scale](../editing/reconstruction.md#^rst-0b359406cffa7cf2).
**Apply Scale**
See [bpy.ops.clip.apply_solution_scale](../editing/reconstruction.md#^rst-98655bfa224d7aca).

**Distance**
Distance in active scene units which is used by Set/Apply scale.

## Scene Setup

Section anchor. ^rst-9ad1d0a08b99e154

**Set as Background**
See [bpy.ops.clip.set_viewport_background](../editing/clip.md#^rst-7f1793b1554f8d23).
**Setup Tracking Scene**
See [bpy.ops.clip.setup_tracking_scene](../editing/clip.md#^rst-230e4fd633beecb2).

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/toolbar/solve.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/movie_clip/tracking/clip/toolbar/solve.html)
