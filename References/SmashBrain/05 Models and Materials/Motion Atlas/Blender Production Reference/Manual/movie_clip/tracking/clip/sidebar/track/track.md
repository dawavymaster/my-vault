---
title: "Track"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: movie_clip/tracking/clip/sidebar/track/track.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/sidebar/track/track.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/sidebar/track/track.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

# Track

Section anchor. ^rst-7cb5f5618d67a227

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/movie-clip_tracking_clip_sidebar_track_track_panel.png).
> Figure option: :align: right
> Figure option: :width: 195px
Track panel.

Reference anchor: `bpy.types.MovieTrackingTrack.name`. ^rst-b41fd35a9999f912

**Name**
The track name can be changed with this field.
Track names are used for linking tracking data to other areas, like a Follow Track constraint.

**[icon omitted: hide_off] Enable**
This toggle controls if the marker is enabled.
If a marker is disabled, its position is not used either by solver nor by constraints.

Reference anchor: `bpy.types.MovieTrackingTrack.lock`. ^rst-1d3255b2932d9e96

**[icon omitted: unlocked] / [icon omitted: locked] Lock**
The toggle controls whether the track is locked. Locked tracks cannot be edited at all.
This helps to prevent accidental changes to tracks which are "finished"
(tracked accurate along the whole footage).

## Track Preview Widget

Section anchor. ^rst-84cfab13a049a726

The widget in this panel is called "Track Preview" and it displays the content of the pattern area.
This helps to check how accurately the feature is being tracked
(controlling that there is no sliding off original position)
and also helps to move the track back to the correct position.
The track can be moved directly using this widget by mouse dragging.

If an anchor is used
(the position in the image which is tracking is different from the position which is used for parenting),
a preview widget will display the area around the anchor position.
This configuration helps in masking some things when there is no good feature at position where
the mask corner should be placed. Details of this technique will be written later.

There is small area below the preview widget which can be used to enlarge the vertical size of
preview widget (the area is highlighted with two horizontal lines).

## Further Options

Section anchor. ^rst-17f53360989ef1db

Reference anchor: `bpy.types.MovieTrackingTrack.use_red_channel`. ^rst-d28036b734515b0c

Reference anchor: `bpy.types.MovieTrackingTrack.use_green_channel`. ^rst-923a9490594a322c

Reference anchor: `bpy.types.MovieTrackingTrack.use_blue_channel`. ^rst-8191a3076344c94c

**R, G, B**
Tracking happens in gray-scale space, so a high contrast between the feature and
its background yields more accurate tracking.
In such cases disabling some color channels can help.

Reference anchor: `bpy.types.MovieTrackingTrack.use_grayscale_preview`. ^rst-daaf8c6da51a52c8

**Grayscale Preview (B/W)**
Display the preview image as gray-scale even if all channels are enabled.

Reference anchor: `bpy.types.MovieTrackingTrack.use_alpha_preview`. ^rst-4e5006e1103b69aa

**[icon omitted: image_alpha] Alpha**
Applies mask defined by an annotation tool in the preview widget.

Reference anchor: `bpy.types.MovieTrackingTrack.weight`. ^rst-eb62af372d8f4423

**Weight**
When several tracks are used for 3D camera reconstruction, it is possible to assign
a reduced weight to some tracks to control their influence on the solution result.
This parameter can (and often need to) be animated.

Altering the weights of problem tracking markers can correct or greatly reduce undesirable jumps
as feature disappear or become difficult to track.

Another use of Track Weights is when you want to reconstruct a scene from your camera solution.
In that case you can first carefully track and solve your scene, and once you are done,
lock all your markers with **Ctrl-L**, set the tracker weight in the Extra Settings of
the tracker settings to zero and use the feature detection to quickly add lots of markers.
Now track them and solve the scene again. Since their weight is zero
they will not influence your solution at all, but you will have lots of good reference points in your scene.

Reference anchor: `bpy.types.MovieTrackingTrack.weight_stab`. ^rst-02b7b448b7f754c4

**Stabilization Weight**
While *Weight* parameter is used for 3D reconstruction,
the *Stabilization Weight* is used to control 2D stabilization.

Reference anchor: `bpy.ops.clip.track_copy_color`. ^rst-d6c2f1f211884e1b

Reference anchor: `bpy.types.MovieTrackingTrack.use_custom_color`. ^rst-ea4cab9502aad09e

**Custom Color Presets**
The preset for the *Custom Color*.

Reference anchor: `bpy.types.MovieTrackingTrack.color`. ^rst-f01dc6dd8a799ffb

**Custom Color**
This setting overrides the default marker color used in the Clip editor and 3D Viewport,
and it helps to distinguish different type of features
(for example, features in the background vs. foreground and so on).
Color also can be used for "grouping" tracks so a whole group of tracks can be selected by
color using the Select Grouped operator.

**Tip**
To select good points for tracking, use points in the middle of the footage timeline
and track backwards and forwards from there.
This will provide a greater chance of the marker and point staying in the camera shot.

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/sidebar/track/track.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/movie_clip/tracking/clip/sidebar/track/track.html)
