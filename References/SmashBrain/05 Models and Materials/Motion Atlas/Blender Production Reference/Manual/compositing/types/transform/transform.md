---
title: "Transform Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/transform/transform.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/transform/transform.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/transform/transform.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Transform
Reference anchor: `bpy.types.CompositorNodeTransform`. ^rst-d5b3b1d0246b12d2

# Transform Node

Section anchor. ^rst-08c6517e40b371ab

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeTransform.webp).
> Figure option: :align: right
> Figure option: :alt: Transform Node.
This node combines the functionality of three other nodes: [Scale](scale.md),
[translate](translate.md),
and [rotate](rotate.md) nodes.

## Inputs

Section anchor. ^rst-b5966dcc54711a53

**Image**
Standard color input.
**X, Y**
Used to move the input image horizontally and vertically.
**Angle**
Used to rotate an image around its center.
Positive values rotate counter-clockwise and negative ones clockwise.
**Scale**
Used to resize the image. The scaling is relative, meaning a value of 0.5
gives half the size and a value of 2.0 gives twice the size of the original image.

### Sampling

Section anchor. ^rst-9ac2ff81efd2edb5

**Filter**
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

Section anchor. ^rst-57cd825442e82772

**Image**
Standard color output.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/transform/transform.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/transform/transform.html)
