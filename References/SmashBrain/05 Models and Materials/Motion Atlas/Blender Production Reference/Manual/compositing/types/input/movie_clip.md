---
title: "Movie Clip Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/input/movie_clip.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/movie_clip.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/movie_clip.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Movie Clip
Reference anchor: `bpy.types.CompositorNodeMovieClip`. ^rst-8217afa01741b336

# Movie Clip Node

Section anchor. ^rst-d2e906b4b3922e42

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeMovieClip.webp).
> Figure option: :align: right
> Figure option: :alt: Movie Clip node.
This node is a special node that uses some of the values taken from
footage cameras and trackings and links them to the output.
It is possible to load image sequences, but only Image and Alpha values
will be available, because the other outputs will not have any values
associated with them.
When a tracked clip is chosen, Blender will fulfill the outputs using
internal values taken from the tracking. So the controls for
start and end frames will be defined in the Movie Clip editor.

## Inputs

Section anchor. ^rst-45e3479462aab11c

This node has no input sockets.

## Properties

Section anchor. ^rst-80ddd3af6ce5dede

**Movie Clip**
Used to select the [movie clip](../../../movie_clip/movie_clips.md#^rst-96b0ca66117d9ab1).
For controls see [ui-data-block](../../../interface/controls/templates/data_block.md#^rst-00f0f25bd9d2ab5a).

## Outputs

Section anchor. ^rst-20bbde20235969a4

The first two sockets are the minimum output.

**Image**
Outputs the entire image in the specified color space.
**Alpha**
The alpha value taken from the movie or image.
**Offset X**
The X offset value from the footage camera or tracking.
**Offset Y**
The Y offset value from the footage camera or tracking.
**Scale**
The scale of the image taken from the footage camera or tracking.
**Angle**
The lens angle taken from the footage camera or tracking.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/movie_clip.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/input/movie_clip.html)
