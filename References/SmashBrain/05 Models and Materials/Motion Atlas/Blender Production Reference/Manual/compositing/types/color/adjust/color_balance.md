---
title: "Color Balance Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/color/adjust/color_balance.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/color_balance.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/color_balance.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Color Balance
Reference anchor: `bpy.types.CompositorNodeColorBalance`. ^rst-17149fdd6c012f9f

# Color Balance Node

Section anchor. ^rst-86287df4004b05bd

The Color Balance node adjusts the color and values of an image.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeColorBalance.webp).
> Figure option: :alt: Color Balance Node.
## Inputs

Section anchor. ^rst-17811d4e6e40dd4f

**Image**
Standard color input.
**Factor**
Controls the amount of influence the node exerts on the output image.
**Type**
The mathematical method to adjust the image's colors.

**:Lift/Gamma/Gain:**
Adjusts the colors and tonal range of an image by controlling the shadows, midtones, and highlights separately.
**:Offset/Power/Slope (ASC-CDL):**
A standardized model for adjusting the colors and tonal range of an image.
This allows the same values to be used across different application to yield the same result.
See [Advanced](color_balance.md#^rst-9c76b997d1de8979) for more details on the underlying implementation.
**:White Point:**
Adjusts the color that should be considered white.
The white point is specified as setting the inputs color temperature and then the desired output temperature.

### Lift/Gamma/Gain
**Lift**
Adjusts the darkest areas of the image (the shadows).
**Gamma**
Primarily affects the midtones, the middle range of brightness in the image.
**Gain**
Controls the brightest parts of the image (the highlights).

### Offset/Power/Slope (ASC-CDL)
**Offset**
Adjusts the darkest areas of the image (the shadows).
**Basis**
Additional offset, allows to specify a negative offset value.
**Power**
Primarily affects the midtones, the middle range of brightness in the image.
**Slope**
Controls the brightest parts of the image (the highlights).

### Input

Section anchor. ^rst-fc287be6bf0c0b68

**Temperature**
The blackbody temperature of the input's primary illuminant. By default a D65 white point is used.
**Tint**
The amount of green/magenta shift of the input's white point (the default of 10 matches daylight)

### Output

Section anchor. ^rst-d3b78df30a492ba0

**Temperature**
The blackbody temperature of the output's primary illuminant. By default a D65 white point is used.
**Tint**
The amount of green/magenta shift of the output's white point (the default of 10 matches daylight)

## Outputs

Section anchor. ^rst-91f4bf2ca68486f1

**Image**
Standard output image.

## Advanced

Section anchor. ^rst-9c76b997d1de8979

### The Offset/Power/Slope Formula

Section anchor. ^rst-0433fe4317538615

$\text{out} = (i \times s + o)^p$

where:

- *out*: The color graded pixel code value.
- *i*: The input pixel code value (0 to 1) (black to white).
- *s*: Slope (any number 0 or greater, nominal value is 1.0).
- *o*: Offset (any number, the nominal value is 0).
- *p*: Power (any number greater than 0, nominal value is 1.0).

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/color_balance.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/color/adjust/color_balance.html)
