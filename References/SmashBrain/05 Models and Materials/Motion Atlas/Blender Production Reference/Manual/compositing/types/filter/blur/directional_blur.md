---
title: "Directional Blur Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/filter/blur/directional_blur.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/blur/directional_blur.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/blur/directional_blur.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Directional Blur
Reference anchor: `bpy.types.CompositorNodeDBlur`. ^rst-b4cf48fc016cb537

# Directional Blur Node

Section anchor. ^rst-2956208a8e8703c2

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeDBlur.webp).
> Figure option: :align: right
> Figure option: :alt: Directional Blur Node.
Blurs an image along a specified direction. Can be used to fake motion blur.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Image**
Standard color input.
**Samples**
The number of samples used to compute the blur.
The more samples the smoother the result, but at the expense of more compute time.
The actual number of samples is two to the power of this input, so it increases exponentially.
**Center**
The position at which the transformations pivot around.
Defined in normalized coordinates, so 0 means lower left corner and 1 means upper right corner of the image.
**Rotation**
The amount of rotation that the blur spans.
**Scale**
The amount of scaling that the blur spans.

### Translation

Section anchor. ^rst-52de9946fc73cb2a

**Amount**
The amount of translation that the blur spans in the specified direction relative to the size of the image.
Negative values indicate translation in the opposite direction.
**Direction**
The angle that defines the direction of the translation.

## Outputs

Section anchor. ^rst-e4268064b94d3d13

**Image**
Standard color output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/blur/directional_blur.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/filter/blur/directional_blur.html)
