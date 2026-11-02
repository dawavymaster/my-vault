---
title: "Chromatic Aberration Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/camera_lens_effects/chromatic_aberration.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/camera_lens_effects/chromatic_aberration.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/camera_lens_effects/chromatic_aberration.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Chromatic Aberration
# Chromatic Aberration Node

Section anchor. ^rst-c39e28093bbc3b04

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeChromaticAberration.webp).
> Figure option: :align: right
> Figure option: :alt: Chromatic Aberration Node.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/camera_lens_effects/chromatic_aberration.rst#L11).

*Chromatic Aberration* simulates the dispersion of light caused by a camera lens,
where different wavelengths (colors) of light are refracted by slightly different amounts.
This effect produces subtle color fringing near edges or high-contrast transitions
and can be used for both realistic lens simulation and stylistic distortion effects.

It can also be combined with other post-processing effects such as
[Vignette](vignette.md) or [Lens Distortion](../transform/lens_distortion.md)
to create convincing camera imperfections.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/camera_lens_effects/chromatic_aberration.rst#L22).

## Inputs

Section anchor. ^rst-e74ada6439f09ea8

**Image**
Standard color input image.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/camera_lens_effects/chromatic_aberration.rst#L31).

**Type**
Defines the method used to generate the chromatic aberration effect.

**:Offset:**
Offsets individual color channels along the X or Y axis.
A simple and fast way to create horizontal or vertical color fringing.
**:Scale:**
Scales each color channel differently from the image center,
creating a radial dispersion effect.
**:Directional Blur:**
Blurs color channels along a specific direction to simulate motion-like chromatic smearing.
**:Lens Dispersion:**
Simulates wavelength-dependent refraction through a lens,
creating realistic radial rainbow edges near the image borders.

**Axis **Offset****
Determines the axis along which channel offsets occur.

**:Vertical:**
Applies offsets vertically.
**:Horizontal:**
Applies offsets horizontally.

**Factor**
Controls the intensity of the aberration.
Higher values increase the separation between color channels and make the effect more visible.

**Center **Directional Blur****
The pivot point around which directional transformations occur.
Defined in normalized coordinates (0.0-1.0 across the image).

**Samples **Directional Blur****
Sets the number of samples used to compute the directional blur.
More samples produce a smoother result but increase computation time.
The number of samples is *2ⁿ*, growing exponentially with this input.

**Fit **Lens Dispersion****
Scales the resulting image to fit entirely within the frame,
avoiding empty borders caused by radial dispersion.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/camera_lens_effects/chromatic_aberration.rst#L73).

## Outputs

Section anchor. ^rst-3b5f9b48b89df7c5

**Image**
The resulting image with chromatic aberration applied.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/camera_lens_effects/chromatic_aberration.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/camera_lens_effects/chromatic_aberration.html)
