---
title: "Tune Image Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/creative/tune_image.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/creative/tune_image.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/creative/tune_image.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Tune Image
# Tune Image Node

Section anchor. ^rst-622df1c9d5a4bc83

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeTuneImage.webp).
> Figure option: :align: right
> Figure option: :alt: Tune Image Node.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/creative/tune_image.rst#L11).

*Tune Image* provides a quick and intuitive way to enhance an image's overall appearance
by adjusting key visual parameters such as contrast, clarity, and sharpness.
It is designed as a compact, all-in-one correction tool for fine-tuning rendered or composited images
without requiring multiple separate nodes.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/creative/tune_image.rst#L18).

## Inputs

Section anchor. ^rst-4625dd8b214bedbb

**Image**
Standard color input image.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/creative/tune_image.rst#L27).

**Contrast**
Adjusts the difference between light and dark areas.
Increasing contrast deepens shadows and brightens highlights,
while decreasing it flattens the image's tonal range.

**Color Boost**
Enhances the intensity of colors without oversaturating them.
Useful for enriching dull or washed-out images.

**Clarity**
Emphasizes midtone contrast and local details,
improving the sense of depth and definition.

**Detail**
Adjusts the visibility of small-scale texture information.
Higher values bring out fine details; lower values smooth them.

**Sharpen**
Increases edge definition by enhancing high-frequency detail.
Useful for counteracting blur from downsampling or lens effects.

**Preserve Colors**
Maintains natural color balance when applying tonal adjustments.
When disabled, contrast and clarity may shift the color hue or saturation.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/creative/tune_image.rst#L54).

## Outputs

Section anchor. ^rst-7bb5cd4d1df8b1e3

**Image**
The adjusted image with the applied tuning enhancements.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/creative/tune_image.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/creative/tune_image.html)
