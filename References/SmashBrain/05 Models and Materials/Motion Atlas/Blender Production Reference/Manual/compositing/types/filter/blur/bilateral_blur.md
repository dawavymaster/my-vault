---
title: "Bilateral Blur Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/filter/blur/bilateral_blur.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/blur/bilateral_blur.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/blur/bilateral_blur.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Bilateral Blur
Reference anchor: `bpy.types.CompositorNodeBilateralblur`. ^rst-24ca00e34a0613f1

# Bilateral Blur Node

Section anchor. ^rst-753cd3890652f7b4

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeBilateralblur.webp).
> Figure option: :align: right
> Figure option: :alt: Bilateral Blur Node.
The Bilateral Blur node performs a high-quality adaptive blur, blurring
the image while retaining sharp edges.

It can be used for various purposes like: smoothing noisy render passes to avoid longer computation times
in example ray-traced ambient occlusion, blurry refractions/reflections, soft shadows,
or to make non-photorealistic compositing effects.

## Inputs

Section anchor. ^rst-5a5f0c955a473853

**Image**
Standard color input.
If only the image input is connected, the node blurs the image depending on the edges present in the source image.
**Determinator**
If connected, it serves as the source for defining edges/borders for the blur in the image.
This has great advantage in case the source image is too noisy,
but normals in combination with Z-buffer can still define exact borders/edges of objects.
**Size**
The size of the blur in pixels.
**Threshold**
Pixels are considered in the blur area if the average difference between their
determinator and the determinator of the center pixel is less than this threshold.

## Outputs

Section anchor. ^rst-cbd295bca3cd25dc

**Image**
Standard color output.

## Example

Section anchor. ^rst-a37ba6ac016c5cef

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_bilateral-blur_example-1.png).
> Figure option: :width: 600px
Bilateral smoothed Ambient Occlusion.
[blend-file example ](https://archive.blender.org/wiki/2015/uploads/2/2a/Bilateral_blur_example_01.blend)

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_bilateral-blur_example-1-render.jpg).
> Figure option: :width: 320px
Render result.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_bilateral-blur_example-1-composite.jpg).
> Figure option: :width: 320px
Composite.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/blur/bilateral_blur.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/filter/blur/bilateral_blur.html)
