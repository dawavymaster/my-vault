---
title: "Denoise Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/filter/denoise.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/denoise.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/denoise.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Denoise
Reference anchor: `bpy.types.CompositorNodeDenoise`. ^rst-d176c8f510eefb4b

# Denoise Node

Section anchor. ^rst-0a58c69686c4f57f

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeDenoise.webp).
> Figure option: :align: right
> Figure option: :alt: Denoise Node.
The Denoise node is used to denoise renders from [Cycles](../../../render/cycles/index.md)
and other ray tracing renderers. This helps to significantly reduce render time by
rendering with fewer samples.

It uses [Open Image Denoise ](https://www.openimagedenoise.org/),
which transforms noisy images into clean images with machine learning.

## Inputs

Section anchor. ^rst-5a5f0c955a473853

**Image**
Noisy image input.
**Albedo**
Optional albedo render pass to better preserve detail.

For Cycles, use the *Denoising Albedo* render pass
(available when enabling [Denoising Data](../../../render/layers/passes.md#^rst-ba860778e9725d05) pass).
**Normal**
Optional normal render pass to better preserve detail.

For Cycles, use the *Denoising Normal* render pass
(available when enabling [Denoising Data](../../../render/layers/passes.md#^rst-ba860778e9725d05) pass).
**HDR**
Preserve colors outside the 0 to 1 range.
**Prefilter**
**:None:**
Does not apply any prefiltering to the input passes. This option retains the most detail and
is the fastest, but assumes the input passes are noise free which may require a high sample
count. If the input passes are not noise free, then noise will remain in the image after denoising.
**:Fast:**
Assumes the input passes are not noise free, yet does not apply prefiltering to the input passes.
This option is faster than *Accurate* but produces a blurrier result.
**:Accurate:**
Prefilters the input passes before denoising to reduce noise. This option usually produces
more detailed results than *Fast* with increased processing time.
**Quality**
**:Follow Scene:**
Use the [scene's quality setting](../../../render/eevee/render_settings/performance.md#^rst-0ed97df216394b75).
**:High:**
Produces the highest quality output at the cost of long processing times.
**:Balanced:**
Balanced between performance and quality, typically processing in half the time as *High*,
while retaining most of the quality.
**:Fast:**
Produces an output quickly at a noticeable cost of quality.

## Outputs

Section anchor. ^rst-0a6eec4d4c5a56f0

**Image**
Denoised image output.

## Workflow

Section anchor. ^rst-31088e8135351971

When using the Denoise node with Cycles, additional render passes should be enabled
to achieve the best results.

1. Enable [Denoising Data](../../../render/layers/passes.md#^rst-ba860778e9725d05)
    in the *View Layer* properties.

1. Render the image. This will generate the following passes:

    - *Noisy Image*
    - *Denoising Albedo*
    - *Denoising Normal*
    - (and other auxiliary passes)

1. In the Compositor:

    - Connect the *Noisy Image* output to the node's *Image* input.
    - Connect *Denoising Albedo* to the *Albedo* input.
    - Connect *Denoising Normal* to the *Normal* input.

Providing these passes allows the denoiser to better preserve edges,
textures, and fine details.

The node can still be used without these additional inputs,
but the result may appear softer or lose detail.

## Examples

Section anchor. ^rst-ffe558598372645b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_denoise_example.jpg).
Render before and after denoising, with a very low number of samples as input.
As more samples are used, the denoiser will be able to better preserve detail.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/denoise.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/filter/denoise.html)
