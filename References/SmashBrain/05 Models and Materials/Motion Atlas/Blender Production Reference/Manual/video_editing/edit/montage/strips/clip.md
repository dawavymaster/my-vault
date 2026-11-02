---
title: "Clip Strip"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: video_editing/edit/montage/strips/clip.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/clip.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/clip.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.types.MovieClipStrip`. ^rst-7b57e1b0e00db011

# Clip Strip

Section anchor. ^rst-facfe7b5b853af1a

A Clip Strip references a [Movie Clip](../../../../movie_clip/movie_clips.md#^rst-96b0ca66117d9ab1) data-block
and allows it to be used within the Movie Clip Editor timeline.

The clip can be modified within the [Movie Clip Editor](../../../../editors/clip/index.md),
including tracking, stabilization, and lens distortion correction.

## Options

Section anchor. ^rst-3704ad8064961456

**UI reference**
:Panel:     **Sidebar region → Strip → Movie Clip**
Reference anchor: `bpy.types.MovieClipStrip.clip`. ^rst-43aa4576bf9bd0a1

**Movie Clip**
Used to select the Movie Clip data-block.
For data-block controls, see [ui-data-block](../../../../interface/controls/templates/data_block.md#^rst-00f0f25bd9d2ab5a).

Reference anchor: `bpy.types.MovieClipStrip.stabilize2d`. ^rst-d40ff2f3a534b950

**Use: 2D Stabilized Clip**
Displays the clip with 2D stabilization applied.
Stabilization settings are configured in the tracking tools.

Reference anchor: `bpy.types.MovieClipStrip.undistort`. ^rst-48447a428abe5f76

**Use: Undistorted Clip**
Displays the clip with lens distortion removed,
based on the solved camera data.

**Frame Range**
Displays the original start and end frames of the Movie Clip,
before any strip-level adjustments are applied.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/clip.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/video_editing/edit/montage/strips/clip.html)
