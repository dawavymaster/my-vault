---
title: "Scale Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/transform/scale.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/transform/scale.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/transform/scale.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Scale
Reference anchor: `bpy.types.CompositorNodeScale`. ^rst-9dacbf7290b0fd6c

# Scale Node

Section anchor. ^rst-74f114fca8d82f66

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeScale.webp).
> Figure option: :align: right
> Figure option: :alt: Scale Node.
This node scales the size of an image.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Image**
Standard color input.
**Space**
Coordinate Space to scale relative to.

**:Relative:**
Percentage values relative to the dimensions of the image input.
**:Absolute:**
Size of an image by using absolute pixel values.
**:Scene Size:**
Sizes an image to the size of the final render resolution for the scene.
For example, rendering a scene at the standard 1080p resolution but setting the render percentage at 50%,
will produce a 1080p image with the scene scaled down 50% and leaving the rest of the image as alpha.
**:Render Size:**
Image dimensions set in the Render panel.
**Frame Type **Render Size****
How the image fits in the camera frame.

- :Stretch: Distorts the image so that it fits into the render size.
- :Fit: Scales the image until the bigger axis "fits" into the render size.
- :Crop: Cuts the image so that it is the same aspect ratio as the render size.
**X, Y**
Scale in the axis directions, only available if *Space* is set to *Relative* or *Absolute*.

### Sampling

Section anchor. ^rst-89ad86972b1e676b

**Interpolation**
Determines how pixel values are interpolated when scaling or transforming images.

**:Nearest:**
Uses the value of the closest pixel with no smoothing.
This is the fastest method and is well-suited for pixel art or low-resolution images
where sharp, blocky edges are desirable.
In animations, motion appears in single-pixel steps, which can cause visible jittering.
**:Bilinear:**
Averages the values of surrounding pixels to create a smoother result than *Nearest*.
Provides a good balance between performance and visual quality.
**:Bicubic:**
Computes a weighted average of a larger neighborhood of pixels for even smoother results.
Ideal for photographic images or gradients where preserving fine detail is important.
**:Anisotropic:**
Adjusts interpolation based on the direction and scale of the transformation.
Helps reduce blurring or aliasing when scaling at steep angles or uneven resolutions,
especially useful in textures viewed at oblique angles or in detailed 3D projections.

**Extension X/Y**
The extension mode applied to the X axis.

- :Clip: Areas outside of the image are filled with transparency.
- :Extend: Areas outside of the image are filled with the closest boundary pixel in the image.
- :Repeat: Areas outside of the image are filled with repetitions of the image.

## Outputs

Section anchor. ^rst-91f4bf2ca68486f1

**Image**
Standard color output.

## Examples

Section anchor. ^rst-ffacbcb552e674b2

For instance X: 0.5 and Y: 0.5 would produce an image which width and
height would be half of what they used to be.

Use this node to match image sizes.
Most nodes produce an image that is the same size as the image input into their top image socket.
To uniformly combine two images of different size,
the second image has to be scaled up to match the resolution of the first.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/transform/scale.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/transform/scale.html)
