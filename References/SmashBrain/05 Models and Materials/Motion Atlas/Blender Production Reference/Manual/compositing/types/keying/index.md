---
title: "Keying Nodes"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/keying/index.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/keying/index.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/keying/index.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Keying Nodes

Section anchor. ^rst-e8b5044e483cec73

These nodes give you the essential tools for creating a [Matte](../../../glossary/index.md#^rst-f25763ea3092ab4a) for images
that do not already have their own [Alpha Channel](../../../glossary/index.md#^rst-d714d34d3fc1b4f7).
One usage scenario is blue-screen or green-screen footage,
where live action is shot in front of a blue or green backdrop for replacement by
a matte painting or virtual background.

In general, hook up these nodes to a viewer, set your Image Editor to show the Viewer node,
and play with the sliders in real-time using a sample image from the footage,
to get the settings right. In some cases,
small adjustments can eliminate artifacts or foreground image degradation.
Taking out too much green can result in foreground actors looking flat or bluish/purplish.

You can and should chain these nodes together,
improving your masking and color correction in successive refinements,
using each node's strengths to operate on the previous node's output.
[Keying Node](keying.md) is the closest to a "does-it-all" node
for green screens, but the best results stem from a combination of techniques.

**Note**
Garbage Matte is not a node, but a technique selecting what to
exclude from an image. It is a [Mask](../../../glossary/index.md#^rst-b2d3b08a0603bb6d) used to identify content to be
removed from an image that cannot be removed by an automatic process like
chroma keying. It is used either to select specific content to be removed, or
it is the inverse of a rough selection of the subject; removing everything else.

Some nodes accept a garbage matte directly. For those that don't, you can
still apply one by subtracting the garbage matte from the matte generated
by the node.

Simple garbage mattes can be created with
the [Box Mask](../mask/box_mask.md) or
the [Ellipse Mask](../mask/ellipse_mask.md).
More complicated matte shapes using
a [Double Edge Mask](../mask/double_edge_mask.md) or
using a [Mask](../input/mask.md).

**Contents**
> Contents option: :maxdepth: 1
- [Channel Key Node](channel_key.md)
- [Chroma Key Node](chroma_key.md)
- [Color Key Node](color_key.md)
- [Color Spill Node](color_spill.md)
- [Difference Key Node](difference_key.md)
- [Distance Key Node](distance_key.md)
- [Keying Node](keying.md)
- [Keying Screen Node](keying_screen.md)
- [Luminance Key Node](luminance_key.md)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/keying/index.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/keying/index.html)
