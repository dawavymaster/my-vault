---
title: "Sensor Noise Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/camera_lens_effects/sensor_noise.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/camera_lens_effects/sensor_noise.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/camera_lens_effects/sensor_noise.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Sensor Noise
# Sensor Noise Node

Section anchor. ^rst-afc27ff10086bc48

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeSensorNoise.webp).
> Figure option: :align: right
> Figure option: :alt: Sensor Noise Node.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/camera_lens_effects/sensor_noise.rst#L11).

The *Sensor Noise* simulates the random noise patterns produced by digital camera sensors.
This can be used to match real footage, add realism to rendered images, or stylistically mimic
the imperfections of digital imaging systems.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/camera_lens_effects/sensor_noise.rst#L17).

## Inputs

Section anchor. ^rst-5a5f0c955a473853

**Image**
Standard color input image.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/camera_lens_effects/sensor_noise.rst#L26).

**Luminance Noise**
Controls the amount of brightness variation (value noise) applied to the image.
Higher values create stronger light and dark fluctuations, similar to high ISO noise.

**Chroma Noise**
Controls the amount of color noise added to the image.
Higher values introduce visible color speckling, typical of low-light digital images.

**Animated**
When enabled, generates a new noise pattern on each frame, mimicking real sensor noise.
When disabled, the noise remains static across frames.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/camera_lens_effects/sensor_noise.rst#L40).

## Outputs

Section anchor. ^rst-e4268064b94d3d13

**Image**
The input image with sensor noise applied.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/camera_lens_effects/sensor_noise.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/camera_lens_effects/sensor_noise.html)
