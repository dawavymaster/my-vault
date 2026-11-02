---
title: "Corner Pin Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/transform/corner_pin.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/transform/corner_pin.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/transform/corner_pin.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Corner Pin
Reference anchor: `bpy.types.CompositorNodeCornerPin`. ^rst-87af0a513e6b4b70

# Corner Pin Node

Section anchor. ^rst-358c73c80f0d61ac

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeCornerPin.webp).
> Figure option: :align: right
> Figure option: :alt: Corner Pin Node.
The Corner Pin node uses explicit corner values for a plane warp transformation.
It works like the [Plane Track Deform](../tracking/plane_track_deform.md) node,
but without using "plane track" data from the Movie Clip Editor.

The transformation of the input Image is applied before distortion, this consequently means that
translations will introduce clipping.

## Inputs

Section anchor. ^rst-5a5f0c955a473853

**Image**
Standard color input.
**Corners**
Four vector inputs to define the plane warping.

### Sampling

Section anchor. ^rst-65899f32e35b2094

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

## Outputs

Section anchor. ^rst-43e488fb80f063ff

**Image**
Standard color output. (The image after distorting.)
**Plane**
A black-and-white alpha mask of the plane.

## Example

Section anchor. ^rst-f1fa2e31a387e610

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_distort_corner-pin_example.png).
An example of the Corner Pin node.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_distort_corner-pin_example-result.jpg).
An example of the distorted image.

In the example above, the image of the bird is distorted by the vectors specified by the Corner Pin node.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/transform/corner_pin.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/transform/corner_pin.html)
