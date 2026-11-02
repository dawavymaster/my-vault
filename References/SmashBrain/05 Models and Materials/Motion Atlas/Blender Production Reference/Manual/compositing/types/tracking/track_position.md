---
title: "Track Position Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/tracking/track_position.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/tracking/track_position.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/tracking/track_position.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Track Position
Reference anchor: `bpy.types.CompositorNodeTrackPos`. ^rst-a26229255232e5a3

# Track Position Node

Section anchor. ^rst-6e28df10c63e949b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeTrackPos.webp).
> Figure option: :align: right
> Figure option: :alt: Track Position Node.
The *Track Position node* is used to return information about a tracking marker to the Compositor.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Mode**
Which marker position to use for output.

- :Absolute: Outputs an absolute position of a marker.
- :Relative Start: Outputs the positions of a marker relative to the first marker of a track.
- :Relative Frame: Outputs the positions of a marker relative to the markers of the given *Frame*.
- :Absolute Frame: Outputs the absolute positions of a marker at the given *Frame*.

## Properties

Section anchor. ^rst-a02d65067e7aa069

**Movie Clip**
Used to select a [movie clip](../../../movie_clip/movie_clips.md#^rst-96b0ca66117d9ab1) to use, for controls see [ui-data-block](../../../interface/controls/templates/data_block.md#^rst-00f0f25bd9d2ab5a).

**Tracking Object**
Camera object to get track information from.

**Track**
The name of the track to get track information from.

## Outputs

Section anchor. ^rst-e1c65d5e7fad5950

**X/Y**
The marker's X and Y location.
**Speed**
The velocity of the marker, measured in pixels per frame.
This could be used to fake effects like motion blur by connecting it to the Vector Blur Node.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/tracking/track_position.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/tracking/track_position.html)
