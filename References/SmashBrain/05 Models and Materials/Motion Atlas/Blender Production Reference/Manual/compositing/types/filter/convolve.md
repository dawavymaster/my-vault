---
title: "Convolve Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/filter/convolve.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/convolve.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/convolve.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Convolve
Reference anchor: `bpy.types.CompositorNodeConvolve`. ^rst-07334db284d22b05

# Convolve Node

Section anchor. ^rst-9906c21d1591ec1a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeConvolve.webp).
> Figure option: :align: right
> Figure option: :alt: Convolve Node
The *Convolve* node performs a 2D convolution operation on an image
using a custom [Image Kernel](../../image_kernels.md).
This allows for a wide range of effects such as blurring, sharpening,
and edge detection, depending on the kernel values provided.

The node multiplies a neighborhood of pixels around each image pixel by the kernel values
and sums the results to compute the output pixel color.
This process is often used in image processing to emphasize or suppress certain spatial features.

## Inputs

Section anchor. ^rst-45e3479462aab11c

**Image**
The image to be processed.

**Kernel**
The convolution kernel used to modify the image.
This can be provided as a constant value or an input image where pixel values define the kernel weights.

**Normalize Kernel**
A factor that determines whether the kernel values should be automatically normalized
(i.e., divided by their total sum) to maintain consistent brightness.

## Properties

Section anchor. ^rst-532d9d798f62bf99

**Kernel Data Type**
Determines how the kernel is defined:

- :Float: A numeric kernel defined by the *Kernel* input socket.
- :Image: A full image used as the kernel, allowing for more complex filtering patterns.

## Outputs

Section anchor. ^rst-b1d4c860aaae23f9

**Image**
The resulting image after applying the convolution operation.

## Usage

Section anchor. ^rst-fa002716db799187

The *Convolve* node can be used for a variety of image processing effects:

- **Blurring** -- Use a kernel with evenly weighted positive values.
- **Sharpening** -- Use a kernel with a high central value and negative surrounding values.
- **Edge Detection** -- Use kernels such as Sobel or Laplacian to enhance image edges.

**Tip**
When designing custom kernels, ensure the kernel size and values are balanced to avoid excessive brightening
or darkening. Enabling *Normalize Kernel* is often recommended to keep overall image brightness consistent.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/convolve.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/filter/convolve.html)
