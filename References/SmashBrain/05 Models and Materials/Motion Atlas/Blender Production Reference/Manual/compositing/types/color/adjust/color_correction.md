---
title: "Color Correction Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/color/adjust/color_correction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/color_correction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/color_correction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Color Correction
Reference anchor: `bpy.types.CompositorNodeColorCorrection`. ^rst-193b77afe087eb03

# Color Correction Node

Section anchor. ^rst-6acadc9c6b20d76f

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeColorCorrection.webp).
> Figure option: :alt: Color Correction Node.
The Color Correction node adjusts the color of an image, separately in several tonal ranges
(highlights, midtones and shadows).

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Image**
Standard color input.
**Mask**
Controls the amount of influence the node exerts on the output image.

### Master

Section anchor. ^rst-30f99c356ed93230

These settings target the entire tonal range.

**Saturation**
Adjusts the image's saturation.
**Contrast**
Adjust image contrast.
**Gamma**
Exponential gamma correction, affecting the midtones of the image. (Works like Power in the Color Balance node.)
**Gain**
Multiplier, stronger influence on the highlights. (Works like Slope in the Color Balance node.)
**Offset**
This value (can be negative) will be added (+), linear lightens or darkens the image.

### Highlights / Midtones / Shadows

Section anchor. ^rst-94b542522825cec6

These settings target specific brightness ranges of the image.

Each tonal range (Highlights, Midtones, Shadows) supports the same controls as Master.

### Tonal Ranges

Section anchor. ^rst-5eca255229773bea

**Midtones Start, Midtones End**
Defines the start and the end of midtones range, i.e.
values where the whole tonal range is divided into the highlights, midtones and shadows
(there is also a smooth transition between the ranges of width 0.2 units).

### Channels

Section anchor. ^rst-fafa35f47c433919

**Red, Green, Blue**
Specifies which RGB channels will be affected by the correction.

## Outputs

Section anchor. ^rst-7acfd95429516729

**Color**
Standard color output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/color_correction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/color/adjust/color_correction.html)
