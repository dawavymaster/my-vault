---
title: "Unsharp Mask Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/creative/unsharp_mask.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/creative/unsharp_mask.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/creative/unsharp_mask.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Unsharp Mask
# Unsharp Mask Node

Section anchor. ^rst-9861d8e202467286

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeUnsharpMask.webp).
> Figure option: :align: right
> Figure option: :alt: Unsharp Mask Node.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/creative/unsharp_mask.rst#L11).

*Unsharp Mask* enhances the apparent sharpness of an image by increasing edge contrast.
Despite its name, it does not blur the image; instead, it sharpens details by subtracting a
blurred (unsharp) version of the image from the original and emphasizing the resulting edges.

This technique is commonly used in photography, printing, and digital compositing
to improve clarity and definition.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/creative/unsharp_mask.rst#L20).

## Inputs

Section anchor. ^rst-d289e2f817e758e0

**Image**
Standard color input image.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/creative/unsharp_mask.rst#L29).

**Radius**
Controls how much surrounding area is sampled when detecting edges.
Larger values affect broader regions and can enhance larger features,
while smaller values focus on fine detail.

**Factor**
Controls the intensity of the sharpening effect.
Higher values produce stronger edge contrast but can lead to halos or artifacts if overused.

**Threshold**
Defines how different a pixel must be from its surrounding area before sharpening is applied.
Higher values limit sharpening to more distinct edges, reducing noise enhancement.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/creative/unsharp_mask.rst#L44).

## Outputs

Section anchor. ^rst-b1d4c860aaae23f9

**Result**
The sharpened image with enhanced edge contrast.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/creative/unsharp_mask.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/creative/unsharp_mask.html)
