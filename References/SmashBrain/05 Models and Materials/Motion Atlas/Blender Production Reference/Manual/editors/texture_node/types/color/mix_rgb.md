---
title: "Mix Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/texture_node/types/color/mix_rgb.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/texture_node/types/color/mix_rgb.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/texture_node/types/color/mix_rgb.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.types.TextureNodeMixRGB`. ^rst-02e110d5ed1b691d

# Mix Node

Section anchor. ^rst-eafc1239eb6529cc

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeMixRGB.webp).
> Figure option: :align: right
> Figure option: :alt: Mix Node.
Blends two images together, much like how an image editing program blends two layers.

## Inputs

Section anchor. ^rst-17811d4e6e40dd4f

**Factor**
The opacity of the foreground image.
**A**
The background image. Determines the dimensions of the output.
**B**
The foreground image.

Keep in mind that, unlike image editing programs where the foreground layer is on top,
the foreground slot in Blender is on the bottom.

## Properties

Section anchor. ^rst-80ddd3af6ce5dede

**Blending Mode**
The [blending mode](../../../../glossary/index.md#^rst-7db04645b0aabb8d) to use.

**Mix**
Regular alpha blending. Typically called *Normal* in image editing programs.
**[Darken ](https://docs.krita.org/en/reference_manual/blending_modes/darken.html#bm-darken)**
For each color component, takes the smallest of the two values being blended.
**[Multiply ](https://docs.krita.org/en/reference_manual/blending_modes/arithmetic.html#bm-multiply)**
Multiplies the colors component by component. Blending with a white pixel
(value 1.0) has no effect, while blending with a black one (0.0) always
results in black.
**[Color Burn ](https://docs.krita.org/en/reference_manual/blending_modes/darken.html#bm-color-burn)**
Inverts the background color, divides it by the foreground color, and inverts the result.
**[Lighten ](https://docs.krita.org/en/reference_manual/blending_modes/lighten.html#bm-lighten)**
For each color component, takes the largest of the two values being blended.
**[Screen ](https://docs.krita.org/en/reference_manual/blending_modes/lighten.html#bm-screen)**
Inverts both colors, multiplies them, and inverts the result.
**[Color Dodge ](https://docs.krita.org/en/reference_manual/blending_modes/lighten.html#bm-color-dodge)**
Divides the background color by the inverted foreground color.
**[Add ](https://docs.krita.org/en/reference_manual/blending_modes/arithmetic.html#addition)**
Adds the two colors together.
**[Overlay ](https://docs.krita.org/en/reference_manual/blending_modes/mix.html#overlay)**
Applies Multiply blending if the foreground color's lightness is below 0.5,
or Screen blending if it's above.
**[Soft Light ](https://docs.krita.org/en/reference_manual/blending_modes/lighten.html#bm-soft-light)**
Like Overlay, but more subtle.
**[Linear Light ](https://docs.krita.org/en/reference_manual/blending_modes/lighten.html#bm-linear-light)**
Applies Linear Burn blending (background + foreground - 1) if the foreground color's lightness
is below 0.5, or Linear Dodge (background + foreground) if it's above.
**[Difference ](https://docs.krita.org/en/reference_manual/blending_modes/negative.html#bm-difference)**
For each component, subtracts the lower value from the higher value.
**[Exclusion ](https://docs.krita.org/en/reference_manual/blending_modes/negative.html#bm-exclusion)**
Adds the two colors, then subtracts their multiple twice.
**[Subtract ](https://docs.krita.org/en/reference_manual/blending_modes/arithmetic.html#subtract)**
Subtracts the foreground color from the background color.
**[Divide ](https://docs.krita.org/en/reference_manual/blending_modes/arithmetic.html#divide)**
Divides the background color by the foreground color.
**[Hue ](https://docs.krita.org/en/reference_manual/blending_modes/hsx.html#bm-hue)**
Combines the saturation and value of the background color with the hue of the foreground color.
**[Saturation ](https://docs.krita.org/en/reference_manual/blending_modes/hsx.html#bm-saturation)**
Combines the hue and value of the background color with the saturation of the foreground color.
**[Color ](https://docs.krita.org/en/reference_manual/blending_modes/hsx.html#bm-color)**
Combines the value of the background color with the hue and saturation of the foreground color.
**[Value ](https://docs.krita.org/en/reference_manual/blending_modes/hsx.html#bm-luminosity)**
Combines the hue and saturation of the background color with the value of the foreground color.

**Use Alpha**
Whether to use the alpha channel of the foreground image during mixing.
The alpha channel of the background image is always used.

**Clamp**
Clamp the output value to the [0.0, 1.0] range.

## Outputs

Section anchor. ^rst-2d0dac11f1bea76d

**Image**
The result of the mixing operation.

## Examples

Section anchor. ^rst-2718195a9ae2f61c

Below are examples of blending modes, as well as some practical use cases.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_color_mix_blend-modes.png).
> Figure option: :width: 700px
Blending a colored pattern with a flat color (top row) and a circular mask (bottom row).

### Fixing overexposure

Section anchor. ^rst-9c5bd2de94aa2f60

The Compositing setup below shows how to fix an overexposed render by
darkening it and increasing contrast.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_color_mix_contrast-enhancement.png).
> Figure option: :width: 700px
Example node setup showing two RGB Curves nodes and a Mix node for composition.

The top [RGB Curves Node](../../../../compositing/types/color/adjust/rgb_curves.md) darkens the image by linearly scaling each
color value to a smaller one.

The bottom curve node increases contrast by making small values smaller and large values larger.

Finally, the Mix node blends the two together.

### Watermark Images

Section anchor. ^rst-91e41fac98dd7361

In the old days, a pattern was pressed into the paper mush as it dried,
creating a mark that identified who made the paper and where it came from.
The mark was barely perceptible except in just the right light.
Probably the first form of subliminal advertising.

Nowadays, people watermark their images to identify them as personal intellectual property,
for subliminal advertising of the author or hosting service,
or simply to track their image's proliferation throughout the web.

Blender provides a complete set of tools for you to both encode your watermark
and to tell if an image has your watermark.

#### Encoding your Watermark in an Image

Section anchor. ^rst-f24d2a18d990d27d

First, construct your own personal watermark.
You can use your name, a word, or a shape or image not easily replicated.
While neutral gray works best using the encoding method suggested,
you are free to use other colors or patterns.
It can be a single pixel or a whole gradient; it is up to you.

In the example below, we are encoding the watermark in a specific location
in the image using the *Translate* node;
this helps later because we only have to look at a specific location for the mark.
We then use the *RGB to BW node* to convert the color image to grayscale numbers,
which we then feed into the *Map Range* node to reduce the mark to one-tenth of
its original intensity.

The *Add* node (*Mix* node with blending mode *Add*) adds the corresponding pixels,
making the ones containing the mark ever-so-slightly brighter.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_color_mix_watermark-encode.png).
> Figure option: :width: 700px
Embedding a watermark in an image.

Of course, if you *want* people to notice your mark, do not scale it so much,
or make it a contrasting color. There are also many other ways,
using other mix settings and fancier rigs. Feel free to experiment!

#### Decoding an Image for your Watermark

Section anchor. ^rst-2582b041210ff851

When you see an image that you think might be yours,
use the node tree below to compare it to your stock image (non-watermarked original).
In this tree, the *Mix* node is set to Difference,
and the *Map Value* node amplifies any difference.
You can see how the original mark clearly stands out.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_color_mix_watermark-decode.png).
> Figure option: :width: 700px
Checking an image for your watermark.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/texture_node/types/color/mix_rgb.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/texture_node/types/color/mix_rgb.html)
