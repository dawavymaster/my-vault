---
title: "Split Toning Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/creative/split_toning.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/creative/split_toning.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/creative/split_toning.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Split Toning
# Split Toning Node

Section anchor. ^rst-e65f42ed96d99e5b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeSplitToning.webp).
> Figure option: :align: right
> Figure option: :alt: Split Toning Node.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/creative/split_toning.rst#L11).

*Split Toning* applies different color tints to the highlights and shadows of an image.
This technique is widely used in photography and color grading to create mood, enhance contrast,
or stylize an image by giving distinct color tones to bright and dark regions.

For example, warm highlights and cool shadows can evoke a cinematic or nostalgic look,
while complementary tones can create stylized or dramatic effects.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/creative/split_toning.rst#L20).

## Inputs

Section anchor. ^rst-d289e2f817e758e0

**Image**
Standard color input image.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/creative/split_toning.rst#L29).

**Highlights**
The color tint applied to the bright areas of the image.

**Factor Highlights**
Controls how strongly the *Highlights* color affects the bright regions.
A value of 0 disables the effect, while 1 applies it fully.

**Shadows**
The color tint applied to the darker areas of the image.

**Factor Shadows**
Controls the strength of the *Shadows* tint.

### Transition

Section anchor. ^rst-1a31ef2c9640572c

**Balance**
Shifts the midpoint that defines what parts of the image are considered highlights or shadows.
Increasing this value favors the highlight color; decreasing it favors the shadow color.

**Smoothness**
Adjusts how gradually the image transitions between tinted shadows and highlights.
Higher values create a smooth, natural blend; lower values make the transition more abrupt.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/creative/split_toning.rst#L56).

## Outputs

Section anchor. ^rst-17883f0f15f40024

**Image**
The input image with the split toning effect applied.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/creative/split_toning.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/creative/split_toning.html)
