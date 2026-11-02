---
title: "Noise"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/freestyle/view_layer/line_style/modifiers/color/noise.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/modifiers/color/noise.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/modifiers/color/noise.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../../README.md) and [full license](../../../../../../../LICENSE.txt).

Reference anchor: `bpy.types.LineStyle*Modifier_Noise`. ^rst-e7536b2586b8bdc5

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/modifiers/color/noise.rst#L2).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/modifiers/color/noise.rst#L5).

# Noise

Section anchor. ^rst-ec0f85f47eda7e71

The *Noise* modifier uses a pseudo-random number generator to variably distribute the property along the stroke.

**Amplitude**
The maximum value of the noise. A higher amplitude means a less transparent (more solid) stroke.
**Period**
The period of the noise. This means how quickly the property value can change.
A higher value means a more smoothly changing color along the stroke.
**Seed**
Seed used by the pseudo-random number generator.

**Asymmetric **Thickness only****
Allows the thickness to be distributed unevenly at every point.
Internally, the stroke is represented as a backbone with a thickness to the right and left side.
All other thickness shaders make sure that the left and right thickness values are equal.
For the Noise shader however, a meaningful (and good-looking) result
can be created by assigning different values to either side of the backbone.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_freestyle_parameter-editor_line-style_modifiers_color_noise_thickness-noise-example.png).
> Figure option: :align: center
> Figure option: :width: 50%
Effect generated with a noise thickness modifier using asymmetric thickness.

---

[Reference library index](../../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/modifiers/color/noise.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/freestyle/view_layer/line_style/modifiers/color/noise.html)
