---
title: "Chroma Key Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/keying/chroma_key.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/keying/chroma_key.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/keying/chroma_key.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Chroma Key
Reference anchor: `bpy.types.CompositorNodeChromaMatte`. ^rst-05c76cf5f83d6ab9

# Chroma Key Node

Section anchor. ^rst-1ad8866c21429e28

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeChromaMatte.webp).
> Figure option: :align: right
> Figure option: :alt: Chroma Key Node.
The *Chroma Key* node determines if a pixel is a foreground or background
(and thereby should be transparent) based on its chroma values.

Use this, for example, to composite images that have been shot in front of a green or blue screen.

## Inputs

Section anchor. ^rst-91a080332db7fa43

**Image**
Standard color input.
**Key Color**
The background color usually selected using the color picker and the original image.
**Minimum**
An angle on the color wheel that represents how tolerant the keying color is. Larger angles allow for larger
variation in the keying color to be considered background pixels.
**Maximum**
Controls the level that is considered the pure background. Higher cutoff levels mean more pixels will be
100% transparent if they are within the angle tolerance.
**Falloff**
Increase to make nearby pixels partially transparent producing a smoother blend along the edges.

## Outputs

Section anchor. ^rst-dd786ff9a6986d41

**Image**
Image with its alpha channel adjusted for the keyed selection.
**Matte**
A black-and-white alpha mask of the key.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/keying/chroma_key.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/keying/chroma_key.html)
