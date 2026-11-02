---
title: "Combine Color Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/color/combine_color.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/combine_color.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/combine_color.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Combine Color
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/combine_color.rst#L2).

Reference anchor: `bpy.types.CompositorNodeCombineColor`. ^rst-ccd86ad628b61bd2

# Combine Color Node

Section anchor. ^rst-5f84d8c0c0337f01

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_FunctionNodeCombineColor.webp).
> Figure option: :align: right
> Figure option: :alt: Combine Color Node.
The *Combine Color Node* combines an image from its composite color channels.
The node can combine multiple [Color Models](../../../glossary/index.md#^rst-8f08fd3ea27bdb65) depending on the Mode property.

## Inputs

Section anchor. ^rst-b5966dcc54711a53

The outputs of this node depend on the Mode property (see below).

**Alpha**
The color channel that is responsible for the image's transparency.

## Properties

Section anchor. ^rst-d6a311b102b2073b

**Mode**
The color model to output.

- :RGB: Combine the three inputs: Red, Green, and Blue color channels into a single image.
- :HSV: Combine the three inputs: Hue, Saturation, and Value color channels into a single image.
- :HSL: Combine the three inputs: Hue, Saturation, and Lightness color channels into a single image.
**:YCbCr:**
Combine the three inputs: Luminance, Chrominance Blue, and Chrominance Red color channels into a single image.

**Color Space**
ITU 601, ITU 709, JPEG
- :YUV: Combine the three inputs: Luminance, U chrominance, and V chrominance color channels into a single image.

## Output

Section anchor. ^rst-d5b137b0b5719344

**Image**
Standard image output.

## Examples

Section anchor. ^rst-eb6282e6be431038

### Blur Alpha

Section anchor. ^rst-4376108997bac681

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_converter_combine-separate_example-combine-rgba.png).
> Figure option: :width: 640px
An example of blurring the alpha channel.

In this first example, we take the Alpha channel and blur it,
and then combine it back with the colors. When placed in a scene,
the edges of it will blend in, instead of having a hard edge.
This is almost like [Anti-Aliasing](../../../glossary/index.md#^rst-405bd1c1aae40c90) but in a three-dimensional sense.
Use this node setup, when adding CG elements to live action to remove any hard edges.
Animating this effect on a broader scale will make the object appear to "phase" in and out,
as an "out-of-phase" time-traveling sync effect.

### Increase Luminance

Section anchor. ^rst-fcc242ef35ca37e2

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_converter_math_multiply.png).
An example of scaling the Luminance channel.

This example has a *Math (Multiply)* node increasing the luminance channel (Y)
of the image to make it brighter.

**Tip**
If running these channels through a *Color Ramp* node to adjust value,
use the Cardinal scale for accurate representation.
Using the Exponential scale on the luminance channel gives a high-contrast effect.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/combine_color.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/color/combine_color.html)
