---
title: "Hue/Saturation/Value Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/color/adjust/hue_saturation.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/hue_saturation.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/hue_saturation.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Hue/Saturation/Value
Reference anchor: `bpy.types.CompositorNodeHueSat`. ^rst-060ca701c5bf5b75

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/hue_saturation.rst#L3).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/hue_saturation.rst#L4).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/hue_saturation.rst#L5).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/hue_saturation.rst#L7).

# Hue/Saturation/Value Node

Section anchor. ^rst-9eed6bb4afd8feee

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeHueSat.webp).
> Figure option: :align: right
> Figure option: :alt: Hue/Saturation/Value Node.
The *Hue/Saturation/Value Node* applies a color transformation in the HSV [Color Model](../../../../glossary/index.md#^rst-8f08fd3ea27bdb65).

## Inputs

Section anchor. ^rst-5a5f0c955a473853

**Image/Color**
Standard color input.
**Hue**
The hue rotation offset, from 0 (-180°) to 1 (+180°). Note that
0 and 1 have the same result.
**Saturation**
A value of 0 removes color from the image, making it black-and-white.
A value greater than 1.0 increases saturation.
**Value**
The value shift. 0 makes the color black, 1 keeps it the same, and higher
values make it brighter.
**Factor**
The amount of influence the node exerts on the image.

## Outputs

Section anchor. ^rst-150843fd17d35476

**Image/Color**
Standard color output.

## Hue/Saturation Tips

Section anchor. ^rst-f8cb9fe2e9a99ea3

Some things to keep in mind that might help you use this node better:

**Hues are laid out on a circle**
If you apply a Hue offset of 1 (+180°) to a blue image, you get the diametrically opposite
color, which is yellow. If you apply a Hue offset of 1 to that yellow image, you get blue again.
**Grayscale images have no hue**
Trying to change the Hue or Saturation of a grayscale image has no effect. You can only brighten
or darken it by adjusting the Value. To add color, use the Mix node instead.
**Changing the effect over time**
The different values can be animated using a *Time Curve* node or by setting keyframes.

## HSV Example

Section anchor. ^rst-8fe902fe8799ba3b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_color_hue-saturation_example.jpg).
> Figure option: :width: 700px
A basic example.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_input_mask_example.png).
> Figure option: :width: 700px
An example of using the Factor input for masking.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/hue_saturation.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/color/adjust/hue_saturation.html)
