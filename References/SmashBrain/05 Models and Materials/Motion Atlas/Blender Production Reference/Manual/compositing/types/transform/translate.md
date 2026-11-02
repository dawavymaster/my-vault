---
title: "Translate Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/transform/translate.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/transform/translate.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/transform/translate.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Translate
Reference anchor: `bpy.types.CompositorNodeTranslate`. ^rst-8e15bc879f49d88e

# Translate Node

Section anchor. ^rst-6c9604077ca64e26

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeTranslate.webp).
> Figure option: :align: right
> Figure option: :alt: Translate Node.
The Translate node moves an image.

Could also be used to add a 2D camera shake.

## Inputs

Section anchor. ^rst-b5966dcc54711a53

**Image**
Standard color input.
**X, Y**
Used to move the input image horizontally and vertically.

### Sampling

Section anchor. ^rst-98fcd11cb6332137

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

Section anchor. ^rst-e6899a0e2436ac9b

**Image**
Standard color output.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/transform/translate.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/transform/translate.html)
