---
title: "2D Stabilization Panel"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: movie_clip/tracking/clip/sidebar/stabilization/panel.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/sidebar/stabilization/panel.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/sidebar/stabilization/panel.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/sidebar/stabilization/panel.rst#L1).

# 2D Stabilization Panel

Section anchor. ^rst-8f46a85f461f5d3c

The purpose of 2D stabilization is to smooth out jerky camera handling on existing real-world footage.
To activate the 2D stabilizer, you need to set the toggle in the panel, and additionally you need to enable
*Show Stable* in the Clip Display pop-over.
Then you'll need to set up some tracking points to detect the image movements.

The 2D Stabilization panel is used to define the data used for 2D stabilization of the shot.
Several options are available in this panel: you may add a list of tracks to determine lateral image shifts
and another list of tracks to determine tilting and zooming movements.
Based on the average contribution of these tracks,
a compensating movement is calculated and applied to each frame.

When the footage includes panning and traveling movements,
the stabilizer tends to push the image out of the visible area.
This can be compensated by animating the parameters for the intentional,
"expected" camera movement.

**Note**
To *activate* the 2D stabilizer, you need to set the toggle in the panel,
and additionally you need to enable *Show Stable* in the *Clip Display* pop-over.

Reference anchor: `bpy.types.MovieTrackingStabilization.use_2d_stabilization`. ^rst-9d005efc6c359f55

## Options

Section anchor. ^rst-af0849c265b22b8f

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/movie-clip_tracking_clip_sidebar_stabilization_panel_panel.png).
> Figure option: :align: right
> Figure option: :width: 213px
2D Stabilization panel.

**Anchor Frame**
Reference point to anchor stabilization:
other frames will be adjusted relative to this frame's position, orientation and scale.
You might want to select a frame number where your main subject is featured in an optimal way.

**Stabilization Type**
**Rotation**
In addition to location, stabilizes detected rotation around the *rotation pivot point*,
which is the weighted average of all location tracking points.

**Scale**
Compensates any scale changes relative to center of rotation.

**Tracks for Stabilization**
**Location**
List of tracks to be used to compensate for camera jumps, or location movement.

**Rotation/Scale**
List of tracks to be used to compensate for camera tilts and scale changes.

**Autoscale**
Finds smallest scale factor which, when applied to the footage,
would eliminate all empty black borders near the image boundaries.

**Max**
Limits the amount of automatic scaling.

**Expected Position X/Y**
Known relative offset of original shot, will be subtracted, e.g. for panning shots.
**Expected Rotation**
Rotation present on original shot, will be compensated, e.g. for deliberate tilting.
**Expected Zoom**
Explicitly scale resulting frame to compensate zoom of original shot.

**Influence**
The amount of transformation applied to the footage can be controlled.
In some cases it is not necessary to fully compensate camera jumps.
The amount of stabilization applied to the footage can be controlled.
In some cases you may not want to fully compensate some of the camera's jumps.
Please note that these "\* *Influence*" parameters do control only the *compensation movements*
calculated by the stabilizer, not the deliberate movements added through the "*Expected* \*"-parameters.

**Interpolate**
The stabilizer calculates compensation movements with sub-pixel accuracy.
Consequently, a resulting image pixel needs to be derived from several adjacent source footage pixels.
Unfortunately, any interpolation causes some minor degree of softening and loss of image quality.

**Nearest**
No interpolation, uses nearest neighboring pixel.
This setting basically retains the original image's sharpness.
The downside is we also retain residual movement below the size of one pixel,
and compensation movements are done in 1 pixel steps, which might be noticeable as irregular jumps.
**Bilinear**
Simple linear interpolation between adjacent pixels.
**Bicubic**
Highest quality interpolation, most expensive to calculate.

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/sidebar/stabilization/panel.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/movie_clip/tracking/clip/sidebar/stabilization/panel.html)
