---
title: "Blur Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/filter/blur/blur.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/blur/blur.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/blur/blur.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Blur
Reference anchor: `bpy.types.CompositorNodeBlur`. ^rst-361408c0670ac55f

# Blur Node

Section anchor. ^rst-57b32fb0be9a885e

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeBlur.webp).
> Figure option: :align: right
> Figure option: :alt: Blur Node.
The Blur node blurs an image, providing several blur modes.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Image**
Standard color input.
**Size**
The horizontal and vertical blur radius, in pixels.
It also accepts a value image, to control the blur radius with a mask.
**Type**
The difference between the types is in the way they handle sharp edges,
smooth gradients and preserve the highs and the lows.

- :Flat: Simply blurs everything uniformly.
- :Tent: Preserves the high and the lows better by making a linear falloff.
- :Quadratic: Looks similar to *Gaussian* but can be a little faster but slightly worse looking.
- :Cubic: Preserve the highs, but give an almost out-of-focus blur while smoothing sharp edges.
- :Gaussian: Gives the best looking results but tends to be the slowest.
- :Fast Gaussian: An approximation of the Gaussian.
- :Catmull-Rom: Catmull-Rom keeps sharp contrast edges crisp.
- :Mitch: Preserve the highs, but give an almost out-of-focus blur while smoothing sharp edges.
**Extend Bounds**
Allows the image, that is being blurred, to extend past its original dimension.
**Separable**
Use faster approximation by blurring along the horizontal and vertical directions independently.

## Outputs

Section anchor. ^rst-6f890506f1209385

**Image**
Standard color output.

## Example

Section anchor. ^rst-72ef3310ccb55d46

**Table: Blur node blur modes using 20% of image size as XY, no Bokeh/Gamma. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_blur-node_example-1-original.png).
Original image.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_blur-node_example-2-flat.png).
Flat.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_blur-node_example-3-tent.png).
Tent.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_blur-node_example-4-quadratic.png).
Quadratic.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_blur-node_example-5-cubic.png).
Cubic.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_blur-node_example-6-gaussian.png).
Gaussian.

**Row 3**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_blur-node_example-7-fast-gaussian.png).
Fast Gaussian.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_blur-node_example-8-catmull-rom.png).
Catmull-Rom.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_blur-node_example-9-mitch.png).
Mitch.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/blur/blur.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/filter/blur/blur.html)
