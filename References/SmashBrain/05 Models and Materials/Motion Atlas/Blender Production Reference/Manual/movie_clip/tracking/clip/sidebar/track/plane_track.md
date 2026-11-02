---
title: "Plane Track"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: movie_clip/tracking/clip/sidebar/track/plane_track.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/sidebar/track/plane_track.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/sidebar/track/plane_track.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

# Plane Track

Section anchor. ^rst-18bb8b7587d7f574

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/movie-clip_tracking_clip_sidebar_track_plane-track_panel.png).
> Figure option: :align: right
> Figure option: :width: 195px
Plane Track panel.

Its properties are shown only when a plane track is selected.

Reference anchor: `bpy.types.MovieTrackingPlaneTrack.name`. ^rst-84d82cae98788eab

**Name**
The name of the selected plane track is shown. It can also be changed from here.

Reference anchor: `bpy.types.MovieTrackingPlaneTrack.use_auto_keying`. ^rst-84e1f0519ed2c1a1

**Auto Keyframe**
Toggles the auto-keyframing for corners of the plane track.
With this enabled, keyframes will automatically get inserted when any corner is moved.

**Image**
Field to select or create an image which will be displayed inside the plane track.
This image is for preview purposes in the Movie Clip editor only.
To include it in your final render,
see [Plane Track Deform node](../../../../../compositing/types/tracking/plane_track_deform.md).

**New Image from Plane Track**
Creates an image from the pixels of the Movie Clip that the plane marker "sees" at the current frame.
This allows to create an unwarped texture of any flat surface in the footage.
The resulting image can then be used for editing and retouching, for example to paint out certain parts
of the footage.
**Update Image from Plane Track**
Updates the pixels of the active Plane Track's image.

Reference anchor: `bpy.types.MovieTrackingPlaneTrack.image_opacity`. ^rst-034865cd2ac605b9

**Opacity**
Used to set the opacity of this image. Again,
this is for display purposes only, and will not affect your final render.

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/sidebar/track/plane_track.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/movie_clip/tracking/clip/sidebar/track/plane_track.html)
