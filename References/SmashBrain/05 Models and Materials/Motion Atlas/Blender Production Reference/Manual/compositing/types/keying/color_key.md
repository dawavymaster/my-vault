---
title: "Color Key Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/keying/color_key.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/keying/color_key.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/keying/color_key.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Color Key
Reference anchor: `bpy.types.CompositorNodeColorMatte`. ^rst-ecf9d54eedb4e7a9

# Color Key Node

Section anchor. ^rst-50e7b91c42f73990

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeColorMatte.webp).
> Figure option: :align: right
> Figure option: :alt: Color Key node.
The *Color Key* node is used for chroma keying—removing parts of an image based on color.
It is commonly used to remove backgrounds like green screens or blue screens from footage,
creating a matte where selected colors become transparent.

## Inputs

Section anchor. ^rst-b5966dcc54711a53

**Image**
Standard color input.
**Key Color**
The target color to be keyed out (made transparent).
This is typically the background color, such as pure green or blue.
**Hue**
The tolerance for hue difference from the key color.
A wider range will key out more colors with similar hues.
**Saturation**
The tolerance for saturation difference from the key color.
Helps avoid removing unintended desaturated areas like skin tones or clothing.
**Value**
The tolerance for brightness difference from the key color.
Useful when lighting is uneven or background luminance varies.

## Outputs

Section anchor. ^rst-20bbde20235969a4

**Image**
Image with its alpha channel adjusted for the keyed selection.
**Matte**
A black-and-white alpha mask of the key.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/keying/color_key.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/keying/color_key.html)
