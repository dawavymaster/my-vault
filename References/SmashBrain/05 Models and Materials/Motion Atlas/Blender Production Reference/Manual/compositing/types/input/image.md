---
title: "Image Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/input/image.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/image.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/image.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Image
Reference anchor: `bpy.types.CompositorNodeImage`. ^rst-ba3410308e4da936

# Image Node

Section anchor. ^rst-9060a2fa75d737a6

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeImage.webp).
> Figure option: :align: right
> Figure option: :alt: Image Node.
The *Image* node injects any image [format that is supported by Blender](../../../files/media/image_formats.md).

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

This node has no input sockets.

## Properties

Section anchor. ^rst-45bd17590ac71e61

**Image**
Selection of different types of media. For controls see [ui-data-block](../../../interface/controls/templates/data_block.md#^rst-00f0f25bd9d2ab5a).
For the options see [Image Settings](../../../editors/image/image_settings.md).

**Source**
Type of image (Single Image, Movie...). See [Image Settings](../../../editors/image/image_settings.md).

**Frames**
How many frames of the Movie-type image (video) to play. Past this point, the video will be paused
(unless *Cyclic* is enabled).

If you want to play the whole video, you can click
[Match Movie Length](../../../editors/image/image_settings.md#^rst-3f444627522b19a5) in the Image Editor's Sidebar,
then copy the *Frames* from there to the node.

**Start Frame**
Scene frame at which the video should start playing.

**Offset**
Number of frames to offset the video to an earlier point in time.
(Put differently: how many frames at the start of the video to skip.)

**Hint**
Blender plays video textures at the scene frame rate, not their original frame rate,
meaning they'll be faster or slower than intended if these frame rates don't match up.
You can put a [Driver](../../../animation/drivers/introduction.md) on the Offset to work
around this. Simply type the following into the field, replacing *StartFrame*,
*VideoFrameRate* and *SceneFrameRate* by their respective numbers:

#(frame - StartFrame) * (VideoFrameRate - SceneFrameRate) / SceneFrameRate

**Cyclic**
Start over after the last frame to create a continuous loop.

**Auto-Refresh**
Update the video texture in the 3D Viewport when moving through the timeline.

**Color Space**
The [Color Space](../../../glossary/index.md#^rst-cfa5ec2cb224adbe) the image file was saved in.
See [Image Settings](../../../editors/image/image_settings.md#^rst-8c00008f6943d5dc) for details.

**Alpha**
How the image uses its [Alpha Channel](../../../glossary/index.md#^rst-d714d34d3fc1b4f7).
See [Image Settings](../../../editors/image/image_settings.md#^rst-a356ad17fe25afee) for details.

## Outputs

Section anchor. ^rst-df9742ad447e772f

The first two sockets are the minimum.

**Image**
Standard color output.
**Alpha**
Separate Alpha value.

**Note: Multi-Layer Format**
When a multi-layer file format, like `EXR`, is loaded,
each layer is made available as a socket.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/image.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/input/image.html)
