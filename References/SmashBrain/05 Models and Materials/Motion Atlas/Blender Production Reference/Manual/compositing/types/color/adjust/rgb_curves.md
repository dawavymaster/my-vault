---
title: "RGB Curves Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/color/adjust/rgb_curves.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/rgb_curves.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/rgb_curves.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; RGB Curves
Reference anchor: `bpy.types.CompositorNodeCurveRGB`. ^rst-123768a8339fa767

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/rgb_curves.rst#L4).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/rgb_curves.rst#L5).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/rgb_curves.rst#L6).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/rgb_curves.rst#L7).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/rgb_curves.rst#L9).

# RGB Curves Node

Section anchor. ^rst-ae86eec318486bcd

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeCurveRGB.webp).
> Figure option: :align: right
> Figure option: :alt: RGB Curves Node.
The *RGB Curves Node* performs level adjustments on each color channel.

## Inputs

Section anchor. ^rst-45e3479462aab11c

**Image/Color**
Standard color input.
**Factor**
Controls the amount of influence the node exerts on the image.
**Black Level **Compositor Only****
Defines the input color that should be mapped to black.
**White Level **Compositor Only****
Defines the input color that should be mapped to white.

> Source layout/condition: `container lead`. Content below is preserved without Sphinx layout/conditional evaluation.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/rgb_curves.rst#L36).

**Tip**
To define the black and white levels,
use the [eyedropper](../../../../interface/controls/buttons/eyedropper.md#^rst-6e0d811aeeb7f6c1) to select a color sample of a displayed image.

## Properties

Section anchor. ^rst-f99e1ea573546a0d

**Tone **Compositor Only****
- :Standard: The Combined curve is applied to each channel individually, which may result in a change of hue.
- :Filmlike: Keeps the hue constant.

**Channel**
The curve to show.

- :C: Combined
- :R: Red
- :G: Green
- :B: Blue

**Curve**
A Bézier curve that maps each input level (X axis) to an output level (Y axis).
For the curve controls, see [Curve widget](../../../../interface/controls/templates/curve.md#^rst-ead66f21540f0584).

## Outputs

Section anchor. ^rst-a76df83f5e9e73f0

**Image/Color**
Standard color output.

## Examples

Section anchor. ^rst-eb3fcd426850514c

Below are some common curves you can use to achieve desired effects.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_color_rgb-curves_example-common-use.png).
> Figure option: :width: 600px
From left to right: 1. Lighten shadows 2. Negative 3. Decrease contrast 4. Posterize.

### Color Correction using Curves

Section anchor. ^rst-9391662cd5fb57cc

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_color_rgb-curves_example-rgb.png).
> Figure option: :width: 600px
Color correction with curves.

In this example, the image has too much red in it,
so we run it through an *RGB Curves* node and reduce the Red channel.

The documentation for the [Mix Color](../mix_color.md) has an additional
example about fixing overexposure.

### Color Correction using Black/White Levels

Section anchor. ^rst-0a5f927ca93344bf

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_color_rgb-curves_black-white-levels.png).
> Figure option: :width: 600px
Color correction with Black/White Levels.

Manually adjusting the RGB curves for color correction can be difficult.
Another option for color correction is to use the Black and White Levels instead,
which really might be their main purpose.

In this example,
the White Level is set to the color of a bright spot of the sand in the background,
and the Black Level to the color in the center of the fish's eye.
To do this efficiently it is best to bring up the Image Editor showing the original input image.
You can then use the levels' color picker to easily choose
the appropriate colors from the input image, zooming into pixel level if necessary.
The result can be fine-tuned with the R, G, and B curves like in the previous example.

The curve for C is used to compensate for the increased contrast that is a side effect of
setting Black and White Levels.

### Effects

Section anchor. ^rst-c4d844b5b5c91371

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_color_rgb-curves_ex.png).
> Figure option: :width: 620px
Changing colors by inverting the red channel.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/rgb_curves.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/color/adjust/rgb_curves.html)
