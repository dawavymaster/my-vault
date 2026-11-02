---
title: "Map UV Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/transform/map_uv.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/transform/map_uv.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/transform/map_uv.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Map UV
Reference anchor: `bpy.types.CompositorNodeMapUV`. ^rst-f9e2e3d8863c967c

# Map UV Node

Section anchor. ^rst-b37e811150dc61ec

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeMapUV.webp).
> Figure option: :align: right
> Figure option: :width: 220px
> Figure option: :alt: Map UV node.
Map a texture using UV coordinates, to apply a texture to objects in compositing.

May be used in combination with the [Cryptomatte Node](../mask/cryptomatte.md)
to only apply the texture to specific objects.

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

**Image**
The texture to distort.
**UV**
The UV coordinates at which to sample the texture. The UV coordinates can either come directly from the UV render
pass (Cycles only, see [Cycles render passes](../../../render/layers/passes.md)), or from the image coordinates
in which case the Z component must be manually set to 1 (see example below).

**Hint**
It's possible to store the UV information in a multi-layer OpenEXR file.

### Sampling

Section anchor. ^rst-1043eb6ff02d3b6a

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

Section anchor. ^rst-557910e2a907e745

**Image**
The distorted texture, which can then be overlaid on the render using e.g. the
[Alpha Over Node](../color/alpha_over.md).

## Examples

Section anchor. ^rst-c0bf561d5614de35

In the first example, we overlay a grid pattern on top of two Suzanne heads after they have
been rendered. To achieve this, we enable the UV pass in the
[Property Editor](../../../editors/properties_editor.md)'s
**View Layer → Passes** panel, use it to distort the grid image,
and combine the result with the rendered image using the Alpha Over Node.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_distort_map-uv_example-1.png).
> Figure option: :width: 700px
Overlaying a grid texture.

In the next example, we do the same thing with the Blender logo, using a cryptomatte
to ensure it only gets applied to one of the cubes.

It's here that the limitations of the Map UV node become apparent: the overlaid image is
really just "plastered on" and is not affected by the lighting and shadows in the scene.
At most, you can cheat a little by making the image translucent like in the previous example.

So, while this node can be handy for certain post-production effects or fixes,
it's generally not a replacement for including the image during rendering.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_distort_map-uv_example-2.png).
> Figure option: :width: 700px
Overlaying a logo.

The third example shows how an input image can be distorted using the Map UV node, where the image UV coordinates can
be extracted from the [Image Coordinates node](../input/image_coordinates.md#^rst-b1fe367ace5a1a53).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_distort_map-uv_example-3.png).
> Figure option: :width: 700px
Procedural distortion.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/transform/map_uv.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/transform/map_uv.html)
