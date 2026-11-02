---
title: "Relative To Pixel Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/utilities/relative_to_pixel.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/utilities/relative_to_pixel.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/utilities/relative_to_pixel.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Relative To Pixel
Reference anchor: `bpy.types.CompositorNodeRelativeToPixel`. ^rst-d649fc0910d253b0

# Relative To Pixel Node

Section anchor. ^rst-5cefdccd711c3175

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeRelativeToPixel.webp).
> Figure option: :align: right
> Figure option: :alt: Relative To Pixel Node.
The *Relative To Pixel* node converts values that are relative to the image size into values in pixel units.
This is useful when working with screen-space operations that require absolute pixel values,
such as blurring or positioning effects in the compositor.

## Inputs

Section anchor. ^rst-b5966dcc54711a53

**Value**
A float or vector value that is relative to the image size and should be converted to pixels.

**Image**
The image used to determine the resolution for the conversion. This defines the reference size
used for computing pixel values.

## Properties

Section anchor. ^rst-80ddd3af6ce5dede

**Data Type**
The type of data being converted.

- :Float: A single float value.
- :Vector: A vector (e.g. 2D) value.

**Reference Dimension**
Defines which part of the image's dimensions the relative value refers to.

- :Per Dimension: Each axis (X and Y) is scaled independently by the image width and height.
- :X: The value is scaled relative to the image width.
- :Y: The value is scaled relative to the image height.
- :Greater: The value is scaled relative to the larger of the image dimensions.
- :Smaller: The value is scaled relative to the smaller of the image dimensions.
- :Diagonal: The value is scaled relative to the diagonal length of the image.

## Outputs

Section anchor. ^rst-dd8fb767d710e375

**Value**
The input value converted from a relative scale to an absolute pixel scale.
The output type matches the selected *Data Type*.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/utilities/relative_to_pixel.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/utilities/relative_to_pixel.html)
