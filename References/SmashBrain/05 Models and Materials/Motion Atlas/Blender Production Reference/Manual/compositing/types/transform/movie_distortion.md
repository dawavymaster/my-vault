---
title: "Movie Distortion Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/transform/movie_distortion.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/transform/movie_distortion.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/transform/movie_distortion.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Movie Distortion
Reference anchor: `bpy.types.CompositorNodeMovieDistortion`. ^rst-9386068c1f72f3a6

# Movie Distortion Node

Section anchor. ^rst-21f9982c3fb3d01c

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeMovieDistortion.webp).
> Figure option: :align: right
> Figure option: :alt: Movie Distortion Node.
In the real world, all camera lenses produce some or the other sort of lens distortion.
But, whatever we render has got no distortion. So, this node helps in removing distortion from movies
or adding distortion to render to make our render blend in with the movie clip.

Usually, it is used while motion tracking.

## Calculating Distortion

Section anchor. ^rst-1b904c45e45e98a8

Before using this node, one has to calculate the lens distortion of the clip. This can be done by adjusting
K1, K2 and K3 values in **Movie Clip Editor → Properties → Lens**.
For more information on how to edit those values,
[check this out ](https://blender.stackexchange.com/questions/15620).

## Inputs

Section anchor. ^rst-d333af2103d4d175

**Image**
Standard color input.
**Type**
**:Undistort:**
Used to undistort the image received, and is usually used for the raw distorted movie clip.
**:Distort:**
Used to distort the image received, and is usually used for rendered images.

## Properties

Section anchor. ^rst-c3923c1d988caced

**Movie Clip**
Used to select the [movie clip](../../../movie_clip/movie_clips.md#^rst-96b0ca66117d9ab1) whose distortion is to be used.
This can be useful if more than one movie clips are present, each having a different distortion setting.
For controls see [ui-data-block](../../../interface/controls/templates/data_block.md#^rst-00f0f25bd9d2ab5a).

## Outputs

Section anchor. ^rst-44e71bb7d40a89ed

**Image**
The image after distorting/undistorting.

## Distortion vs Undistortion

Section anchor. ^rst-645f7f70698d2082

Although, both, distortion of render and undistortion of movie clip are possible, and produce similar results,
there is a difference between these two methods.

There are two kinds of lens distortion possible and, in simple terms, they can be said as:

1. When the movie clip is bulging out.
1. When the movie clip is bulging in.

For the first case, it is recommended to distort the render and leave the movie clip as it is, because,
undistorting the movie clip will require extra pixel information, which is not available to Blender.
Similarly, in the second case, it is recommended to undistort the movie clip and leave the render as it is,
because, distorting the render will require those extra unavailable pixels.
Doing the wrong method in the wrong case can create weird results around the edges, such as in the image shown.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_distort_movie-distortion_problems.jpg).
Problems (notice the edges?)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/transform/movie_distortion.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/transform/movie_distortion.html)
