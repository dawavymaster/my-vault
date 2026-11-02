---
title: "Levels Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/utilities/levels.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/utilities/levels.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/utilities/levels.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Levels
Reference anchor: `bpy.types.CompositorNodeLevels`. ^rst-926b0d6cb4fa0cca

# Levels Node

Section anchor. ^rst-41c7dba7aa516867

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeLevels.webp).
> Figure option: :align: right
> Figure option: :alt: Levels Node.
The Levels Node reads the input color channels and outputs analytical values.
The output is one-dimensional meaning the visualization will be a uniform gray color.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Image**
Standard color input.
**Channel**
Selects which color values are used to calculate analytics.

- :Combined: Calculate values based on the red, green, and blue channels.
- :Red: Calculate values based on the red channel.
- :Green: Calculate values based on the green channel.
- :Blue: Calculate values based on the blue channel.
- :Luminance: Calculate values based on the [Luminance](../../../glossary/index.md#^rst-4cff2258f3ebd4a0) of the image.

## Outputs

Section anchor. ^rst-e06a9937a4631baf

**Mean**
The mean is the average value of all image pixels in specified channel.
It represents the overall brightness of the image and can be used as such
for setups that depend on how "bright" or "dark" the input is.
**Standard Deviation**
How much pixel values differ from the mean.
A low standard deviation indicates that the pixel values tend to be very close to the mean.
A high standard deviation indicates that the values are spread out over a large range of values.
**Minimum**
The lowest pixel value in the selected channel.
**Maximum**
The highest pixel value in the selected channel.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/utilities/levels.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/utilities/levels.html)
