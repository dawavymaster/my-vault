---
title: "Track"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: movie_clip/tracking/clip/toolbar/track.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/toolbar/track.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/toolbar/track.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Track

Section anchor. ^rst-effd5282b9760ba7

## Clip

Section anchor. ^rst-ee3f466c96d5884a

**Set Scene Frames**
See [bpy.ops.clip.set_scene_frames](../editing/clip.md#^rst-683d0b35b389ec81).
**Prefetch**
See [bpy.ops.clip.prefetch](../editing/clip.md#^rst-8fea6aaae2755623).
**Reload**
See [bpy.ops.clip.reload](../editing/clip.md#^rst-e66666ba4d32ff2b).

## Marker

Section anchor. ^rst-c2286bb60b065228

**Add**
See [bpy.ops.clip.add_marker_move](../editing/track.md#^rst-e148cd34e5ad0779).
**Delete**
See [bpy.ops.clip.delete_track](../editing/track.md#^rst-dbc751199e9f2935).
**Detect Features**
See [bpy.ops.clip.detect_features](../editing/track.md#^rst-dc54b18785de578d).

Reference anchor: `clip-tracking-settings`. ^rst-bf0841041648fdb8

## Tracking Settings

Section anchor. ^rst-507fb84193851c19

This panel contains all settings for the 2D tracking algorithms.
Preset tracking settings can be configured in the panel header.
These presets are based on tracking experience of real footage and
provides good start values to begin working with a specific footage.

**Pattern Size, Search Size**
Defines size of a newly created tracks.

**Motion Model**
Defines which possible motions tracking feature has. This option should be set depending on
which motion a particular feature has and it will make tracking most accurate for such a motion.

Location, Location & Rotation, Location & Scale, Location, Rotation & Scale, Affine

**Perspective**
Is usually used to track a planar feature,
but often *Affine* is a good enough approximation and may have more stable tracks.

**Match**
Controls which patterns get tracked; to be more precise,
the pattern from which frame is getting tracked. Here is an example which should make things clearer.

The tracker algorithm receives two images inside the search area and the position of a point
to be tracked in the first image.
The tracker tries to find the position of that point from the first image in the second image.

Now, this is how tracking of the sequence happens.
The second image is always from a frame at which the position of marker is not known
(next tracking frame). But a different first image
(instead of the one that immediately precedes the second image in the footage)
can be sent to the tracker.

**Keyframe**
An image created from a frame on which the track was keyframed.
This configuration prevents sliding from the original position
(because the position which best corresponds to the original pattern is returned by the tracker),
but it can lead to small jumps and can lead to failures when the feature point is deformed due to camera motion
(perspective transformation, for example).
**Previous Frame**
Keyframes for tracks are creating every frames,
and tracking between keyframed image and next image is used.
In this configuration the pattern is tracking between two neighboring frames.
It allows dealing with cases of large transformations of the feature point
but can lead to sliding from the original position, so it should be controlled.

**Prepass**
Enables a two pass tracking, where the first pass is a brute force tracking of location only, and
the second pass will use tracking of the full motion model refining the first pass.

**Normalize**
Means patterns will be normalized by their average intensity while tracking,
to make them invariant to illumination changes. An example where this is useful is a scene where
a marker moves in the shadow of an object.

**R, G, B**
Defines color channels which will be used by a tracking algorithm.
Disabling some colors might increase the contrast to enhance the feature detection.

**Copy from Active Track**
Copies all settings from active track. Allows to ease creation of new tracks with the same setting.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/toolbar/track.rst#L94).

### Tracking Extra Settings

Section anchor. ^rst-8024d5f40cd1352d

**Weight**
See Track [Weight](../sidebar/track/track.md#^rst-eb62af372d8f4423).

**Correlation**
This value defines the minimal correlation between
a matched pattern and a reference to be considered a successful tracking.
If the tracker is stops too early, decrease this value, or if the track is slipping too much
when it should stop sooner, increase this value.

**Margin**
Can be used to disable tracks when they become too close to the image boundary.
This slider sets "too close" in pixels.

**Use Mask**
Allows to use annotation tool to mask part of a pattern, narrowing down what the tracker algorithm is
attempting to match across frames.

**Frames Limit**
Controls how many frames can be tracked when the Track Sequence operator is called.
So, each Track Sequence operation would track maximum *Frames Limit* frames.
This also helps to notice a slide-off of tracks and correct them.

**Speed**
Marker settings only -- Can be used to control the speed of sequence tracking.
This option does not affect the quality of tracking; it just helps to control if tracking happens accurately.
In most cases tracking happens much faster than real-time, and it is difficult to notice when a track began
to slide out of position. In such cases *Speed* can be set to Double or Half to add some delay between
tracking two frames, so a slide-off would be noticed earlier and the tracking process can be canceled to
adjust positions of tracks.

## Track

Section anchor. ^rst-ca3a156e8f1c9e22

**Track**
See [bpy.ops.clip.track_markers](../editing/track.md#^rst-152491ecbbe64230).
**Clear**
See [bpy.ops.clip.clear_track_path](../editing/track.md#^rst-ec255f4b3f59134f).
**Refine**
See [bpy.ops.clip.refine_markers](../editing/track.md#^rst-2ca4e1c56e55bca8).
**Merge**
**Join Tracks**
See [bpy.ops.clip.join_tracks](../editing/track.md#^rst-068c5e060291a1de).

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/toolbar/track.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/movie_clip/tracking/clip/toolbar/track.html)
