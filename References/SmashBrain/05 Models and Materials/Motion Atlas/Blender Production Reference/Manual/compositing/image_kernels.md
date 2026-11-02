---
title: "Image Kernels"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/image_kernels.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/image_kernels.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/image_kernels.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

# Image Kernels

Section anchor. ^rst-c51d08405bd7fef8

An *image kernel* is a small matrix of numeric values used to process an image by applying a
mathematical operation known as *convolution*.
Each value in the kernel defines how much neighboring pixels contribute to the output pixel's value.

Kernels are a fundamental concept in image processing and are used to perform operations such as
blurring, sharpening, and edge detection.
They determine how pixel neighborhoods are weighted and combined to produce new image details.

## Concept

Section anchor. ^rst-dd61edbba99e5953

When an image is convolved with a kernel, the kernel is centered over each pixel in the image.
Each pixel in the neighborhood is multiplied by the corresponding kernel value, and the results
are summed to form the output pixel color.
The process repeats for every pixel in the image.

The kernel values can be positive, negative, or fractional,
and their pattern determines the effect produced.

## Common Examples

Section anchor. ^rst-83c8fe476fff9420

Below are a few common kernels and their uses:

### Blur

Section anchor. ^rst-896cf64699dc9594

A simple blur can be achieved with evenly weighted positive values.
For example, a 3x3 average blur kernel:

:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/image_kernels.rst#L39).

This softens the image by averaging neighboring pixels.

### Sharpen

Section anchor. ^rst-8923798c658eae8a

A sharpening kernel enhances contrast at edges by emphasizing differences
between the center pixel and its neighbors:

:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/image_kernels.rst#L54).

### Edge Detection

Section anchor. ^rst-af4b5bbdcdfdcd9c

Edge detection kernels highlight transitions in brightness by measuring differences between
adjacent pixels.
For example, the *Laplacian* kernel:

:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/image_kernels.rst#L68).

Or the *Sobel* kernel (horizontal edges):

:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/image_kernels.rst#L76).

## Normalization

Section anchor. ^rst-8c8ec769e6d5650e

Often, kernels are normalized so that the sum of all values equals 1.
This prevents overall brightening or darkening of the image.
For example, dividing each element of a blur kernel by the total sum of all values ensures
consistent brightness after convolution.

## Creating a Kernel in the Compositor

Section anchor. ^rst-56b9d71f91bd3b71

Kernels can be created directly inside the compositor using Blender's existing nodes,
without the need for an external image.

This approach is useful for designing procedural or parameterized filters, blurs,
and glare patterns that can be modified interactively.

1. **Start with a Constant Image**
    Use an [Image Node](types/input/image.md) set to a small resolution,
    such as 9x9 or 15x15 pixels.
    Alternatively, generate a solid color using a [RGB](types/input/constant/rgb.md) node.
1. **Shape the Kernel**
    Modify the pixel values to define the kernel weights:

    - Use the [Ellipse Mask](types/mask/ellipse_mask.md) or
    [Blur](types/filter/blur/blur.md) nodes to create soft, circular falloffs.
    - Combine multiple masks with [Mix](types/color/mix_color.md) nodes to form
    complex or directional shapes (for example, a star or streak pattern).

    Scale the overall strength using a [Math](types/utilities/math/math.md) node
    in *Multiply* mode, or normalize the kernel values by dividing by their total sum.
1. **Feed into the Convolve Node**
    Connect the resulting procedural image to the *Kernel* input of the
    [Convolve Node](types/filter/convolve.md).
    The pattern and brightness of this image directly control the convolution effect.

### Tips

Section anchor. ^rst-83712ad19a451221

- Small images (under 20x20 pixels) produce efficient, responsive kernels.
- Use *Normalize Kernel* in the *Convolve* node to maintain brightness balance automatically.
- Animated masks or procedural noise patterns can be used to create dynamic or flickering filter effects.
- Kernels with positive and negative values can be used to emphasize edges or textures.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/image_kernels.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/image_kernels.html)
