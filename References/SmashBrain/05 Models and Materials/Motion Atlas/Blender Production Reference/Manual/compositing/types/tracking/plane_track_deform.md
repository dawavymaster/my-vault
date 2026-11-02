---
title: "Plane Track Deform Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/tracking/plane_track_deform.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/tracking/plane_track_deform.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/tracking/plane_track_deform.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Plane Track Deform
Reference anchor: `bpy.types.CompositorNodePlaneTrackDeform`. ^rst-bc6788a0cdc4147b

# Plane Track Deform Node

Section anchor. ^rst-58e461ac591aa3f6

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodePlaneTrackDeform.webp).
> Figure option: :align: right
> Figure option: :alt: Plane Track Deform Node.
The Plane Track Deform Node is used to replace flat planes in footage by another image,
using plane tracks from motion tracking.

## Plane Track

Section anchor. ^rst-3a32865e7d43891b

Before using this node, [plane track](../../../movie_clip/tracking/clip/editing/track.md#^rst-5f2a2313a0d6e282) for the footage
should be made in the *Movie Clip Editor*.

## Inputs

Section anchor. ^rst-d289e2f817e758e0

**Image**
Image to put in place of the plane track, and thus, override that area in the movie clip.

### Motion Blur

Section anchor. ^rst-bc33946b8c6eeb81

Specify whether to use blur caused by motion of the plane track or not.

**Samples**
Set the number of samples to take for each frame.
The higher this number, the smoother the blur effect,
but the longer the render, as each virtual intermediate frame has to be rendered.

**Note**
Samples are taken only from the *next* frame, not the previous one.
Therefore the blurred object will appear to be slightly ahead of how it would look without motion blur.

**Shutter**
Time (in frames) the shutter is open.
If you are rendering at 24 fps, and the Shutter is set to 0.5,
the time in between frames is 41.67 ms,
so the shutter is open for half that, 20.83 ms.

## Properties

Section anchor. ^rst-aeeda93eecf3a99b

**Movie Clip**
Used to select the movie clip whose plane track to use.
For controls see [ui-data-block](../../../interface/controls/templates/data_block.md#^rst-00f0f25bd9d2ab5a).
**Object**
Used to select the object to which the plane track is linked.
**Track**
Used to select the plane track to use.

## Outputs

Section anchor. ^rst-b5805987aaa322bd

**Image**
The output by perspective wrapping the image to that plane track.
**Plane**
Produces a black-and-white mask of the plane track.

## Examples

Section anchor. ^rst-1adef0adb258251c

### Using Image Output

Section anchor. ^rst-91e04924092bb172

This can simply be achieved by using the Alpha Over node.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_distort_plane-track-deform_example-image-output.png).
Image output.

### Using Plane Output

Section anchor. ^rst-32c0e587cf843464

This can be achieved by mixing the movie clip and the image by using the plane output as the factor.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_distort_plane-track-deform_example-plane-output.png).
Plane output.

## Using Image Output vs Using Original Image

Section anchor. ^rst-d71ca76612d7a19a

Using Image output scales, moves, and skews the input image according to the track
while using the original image and mixing it with the movie clip using Plane output as factor
will display the part of the image that lies inside that mask. This image shows the difference:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_distort_plane-track-deform_output-comparison.png).
Comparison between image output and original image (see Viewer nodes carefully).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/tracking/plane_track_deform.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/tracking/plane_track_deform.html)
