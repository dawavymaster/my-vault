---
title: "Stabilize 2D Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/tracking/stabilize_2d.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/tracking/stabilize_2d.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/tracking/stabilize_2d.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Stabilize 2D
Reference anchor: `bpy.types.CompositorNodeStabilize`. ^rst-6e9fd98b1057e185

# Stabilize 2D Node

Section anchor. ^rst-b19b5cd126f33b71

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeStabilize.webp).
> Figure option: :align: right
> Figure option: :alt: Stabilize 2D Node.
Stabilizes the footage according to the settings set in
**Movie Clip Editor → Properties → Stabilization → 2D Stabilization**.
For more information,
see [2D Stabilization](../../../movie_clip/tracking/clip/sidebar/stabilization/index.md).

## Inputs

Section anchor. ^rst-91a080332db7fa43

**Image**
Standard color input.
**Frame**
Frame from which to evaluate the stabilization data.

By default, this uses the current scene frame, but it can be driven
independently when the image is time-remapped, offset in time, or
otherwise evaluated at a different frame than the scene.
**Invert**
Invert the stabilization. If the stabilization calculated is to move the movie clip up by 5 units,
this will move the movie clip down by 5 units.

### Sampling

Section anchor. ^rst-1043eb6ff02d3b6a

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

## Properties

Section anchor. ^rst-8e4be3021437ed6f

**Movie Clip**
The [movie clip](../../../movie_clip/movie_clips.md#^rst-96b0ca66117d9ab1) whose stabilization to use.

## Outputs

Section anchor. ^rst-a76df83f5e9e73f0

**Image**
Standard color input.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/tracking/stabilize_2d.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/tracking/stabilize_2d.html)
