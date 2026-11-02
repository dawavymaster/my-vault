---
title: "Hue/Saturation Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modifiers/color/hue_saturation.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/color/hue_saturation.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/color/hue_saturation.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Grease Pencil Modifiers; Hue/Saturation Modifier
Reference anchor: `bpy.types.GreasePencilColorModifier`. ^rst-83bc1d7363930427

# Hue/Saturation Modifier

Section anchor. ^rst-5ad7ec71f277ce24

The *Hue/Saturation* Modifier applies a color transformation to the object output color.

## Options

Section anchor. ^rst-aae30a6bdce6daef

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_color_hue-saturation_panel.png).
> Figure option: :align: right
Hue/Saturation Modifier.

**Mode**
The color transformation will be applied on the stroke and/or the fill color.

Stroke & Fill, Stroke, Fill

**Hue**
Specifies the hue rotation of the image. 360° are mapped to (0 to 1).
The hue shifts of 0 (-180°) and 1 (+180°) have the same result.
**Saturation**
A saturation of 0 removes hues from the image, resulting in a grayscale image.
A shift greater than 1.0 increases saturation.
**Value**
Value is the overall brightness of the image.
De/Increasing values shift an image darker/lighter.

### Influence

Section anchor. ^rst-d855a5fe864bb8c0

See [grease-pencil-modifier-influence-filters](../introduction.md#^rst-97a8e21366dc8e0b).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/color/hue_saturation.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modifiers/color/hue_saturation.html)
