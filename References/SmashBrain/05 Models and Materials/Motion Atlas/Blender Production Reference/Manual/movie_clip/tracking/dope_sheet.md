---
title: "Dope Sheet View"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: movie_clip/tracking/dope_sheet.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/dope_sheet.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/dope_sheet.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Dope Sheet View

Section anchor. ^rst-8ddc513a65d160b6

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/movie-clip_tracking_dope-sheet_example.png).
Dope Sheet View.

The Dope Sheet View is used to visualize motion tracking data,
it is implemented as separate view of the Movie Clip editor just like the Graph View.

It displays channels for selected tracks and each channel visualizes tracked
segments of tracks as dark bars and keyframed positions of tracks as small diamonds.

The background is highlighted depending on the number of tracks in a frame.
This means that if for a frame (or sequence of frames) there are less than eight tracks,
the background will turn red;
if there are from eight to sixteen tracks, the background will be yellow.

This is only a visual feedback, which doesn't mean that the camera motion will not
reconstruct with less than eight tracks. It only means that you should pay attention to those frames and
check if all possible good feature points are tracked there. Remember, if there are no good feature points in
the frame and there are less than 16 tracks in the frame, it doesn't mean the solution won't be accurate.
Rather, adding more tracks on bad feature points will reduce the accuracy of solution.

## Header

Section anchor. ^rst-95ffb2065af691c1

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/movie-clip_tracking_dope-sheet_sort.png).
> Figure option: :align: right
Sort order of the channels.

**[icon omitted: restrict_select_off] Only Show Selected**
Limits Dope Sheet channels to only information about selected tracks.
**[icon omitted: ghost_enabled] Display Hidden**
Includes information from hidden tracks.

Reference anchor: `bpy.types.MovieTrackingDopesheet.sort_method`. ^rst-c72c68fc713db725

**Dopesheet Sort Field**
Sort order of the tracks.

- :Name: Sort selected tracks in alphabetical order based on their names.
- :Longest: Sort tracks by longest tracked segment length.
- :Total: Sort tracks by overall amount of frames.
- :Average Error: Sort tracks by their average reprojection error after solving camera or object motion.
- :Start Frame: Sort channels by first frame number.
- :End Frame: Sort channels by last frame number.

Reference anchor: `bpy.types.MovieTrackingDopesheet.use_invert_sort`. ^rst-55dba9e5616513fd

**Invert**
To change the sort order from ascending to descending.

## Usage

Section anchor. ^rst-93603d7862dbe03a

The Dope Sheet View is for visualization and does not have any tools to actually edit data.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/dope_sheet.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/movie_clip/tracking/dope_sheet.html)
