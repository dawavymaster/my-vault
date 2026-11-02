---
title: "Displace Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/transform/displace.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/transform/displace.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/transform/displace.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Displace
Reference anchor: `bpy.types.CompositorNodeDisplace`. ^rst-9aa97db999451714

# Displace Node

Section anchor. ^rst-fff0d7dbe18a19dc

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeDisplace.webp).
> Figure option: :align: right
> Figure option: :alt: Displace Node.
The *Displace Node* displaces the pixel position based on an input vector.

This node could be used to model phenomena, like hot air distortion,
refractions of uneven glass or for surreal video effects.

## Inputs

Section anchor. ^rst-91a080332db7fa43

**Image**
Standard color input.
**Displacement**
Input of the displacement map.
If the input is color it's implicitly converted in the vector input,
the first channel (red) value determines displacement along X axis.
The second channel (green) the displacement along Y axis.
If the input is a grayscale image, where both the channel values are equal,
the input image will be displaced equally in both X and Y directions.

### Sampling

Section anchor. ^rst-9ac2ff81efd2edb5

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

**Note**
This option is not available for the *Anisotropic* *Interpolation* mode.

## Outputs

Section anchor. ^rst-d01e6d22f2c32488

**Image**
Standard color output.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/transform/displace.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/transform/displace.html)
