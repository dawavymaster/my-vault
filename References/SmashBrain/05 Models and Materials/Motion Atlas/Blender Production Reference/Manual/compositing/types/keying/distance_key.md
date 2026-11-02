---
title: "Distance Key Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/keying/distance_key.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/keying/distance_key.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/keying/distance_key.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Distance Key
Reference anchor: `bpy.types.CompositorNodeDistanceMatte`. ^rst-b855d641b791d129

# Distance Key Node

Section anchor. ^rst-9d02ac0bedbf1412

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeDistanceMatte.webp).
> Figure option: :align: right
> Figure option: :alt: Distance Key Node.
The Distance Key node determines a pixel's alpha value based on the three-dimensional
distance between the image pixel color and the key color in a 3D color space.

This key works well when trying to single out a specific color in a background
(not necessarily green).

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

**Image**
Standard color input.
**Key Color**
The color that is to be keyed.
**Color Space**
It is also possible to work with YCbCr color space,
but only the Cb and Cr channels are taken into consideration
for determining the distance between the foreground and background pixels.

RGB, YCC
**Tolerance**
A threshold what the node considers a match between the key color and the foreground pixel.
The tolerance affects how close a pixel needs to be to the background pixel
to be considered an absolute match.
**Falloff**
When the Falloff value is high, pixels that are close to the Key Color are more
transparent than pixels that are not as close to the Key Color
(but still considered close enough to be keyed).
When the Falloff value is low, it does not matter how close
the pixel color (Image) is to the Key Color, it is transparent.

## Outputs

Section anchor. ^rst-1883225af93a1162

**Image**
The image with an alpha channel adjusted for the keyed selection.
**Matte**
A black-and-white alpha mask of the key.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/keying/distance_key.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/keying/distance_key.html)
