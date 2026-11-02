---
title: "Hue Correct Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/color/adjust/hue_correct.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/hue_correct.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/hue_correct.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Hue Correct
Reference anchor: `bpy.types.CompositorNodeHueCorrect`. ^rst-5f82d954d963e8cc

# Hue Correct Node

Section anchor. ^rst-1c8c8eaf3c8c6d3c

The *Hue Correct Node* adjusts the hue, saturation, and value of an image,
with an input curve.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeHueCorrect.webp).
> Figure option: :alt: Hue Correct Node.
## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Image**
Standard color input.
**Factor**
Controls the amount of influence the node exerts on the output image.

## Properties

Section anchor. ^rst-709d0741c5c86e1e

**Level**
H (Hue), S (Saturation), V (Value)
**Curve**
For the curve controls see: [Curve widget](../../../../interface/controls/templates/curve.md#^rst-ead66f21540f0584).
By default, the curve is a straight line, meaning there is no change.
The spectrum allows you to raise or lower HSV levels for each range of pixel colors.
To change an H, S, or V level, move the curve points up or down. Pixels with hue values each
point in the horizontal position of the graph will be changed depending on the shape of the curve.

## Outputs

Section anchor. ^rst-cbd295bca3cd25dc

**Image**
Standard color output.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/hue_correct.rst#L43).

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/hue_correct.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/color/adjust/hue_correct.html)
