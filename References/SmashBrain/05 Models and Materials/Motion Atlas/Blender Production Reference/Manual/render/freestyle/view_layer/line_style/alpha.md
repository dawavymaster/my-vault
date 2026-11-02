---
title: "Alpha"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/freestyle/view_layer/line_style/alpha.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/alpha.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/alpha.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Alpha

Section anchor. ^rst-27c69828080f8f35

In this tab you control the alpha (transparency) of your strokes.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_freestyle_parameter-editor_line-style_alpha_tab.png).
> Figure option: :align: center
> Figure option: :width: 50%
Line Style: Alpha.

Reference anchor: `bpy.types.FreestyleLineStyle.alpha`. ^rst-a386f0131cf55920

**Base Transparency**
The base alpha for this line style.

Reference anchor: `bpy.ops.scene.freestyle_alpha_modifier_add`. ^rst-41b92c9cf4f46bcd

## Modifiers

Section anchor. ^rst-53ee88de8f28467d

### Common Options

Section anchor. ^rst-ca3744c37884cae9

**Mix**
The modifier output can be mixed with the base property using the usual methods
(see for example the [Mix compositing node](../../../../compositing/types/color/mix_color.md)).
**Influence**
How much the result of this modifier affects the current property.
**Mapping**
Either a linear progression (from 0.0 to 1.0),
or a custom mapping [curve](../../../../interface/controls/templates/curve.md#^rst-ead66f21540f0584).

**Note**
Note the linear non-inverted option is equivalent to "do nothing",
as original values from materials are already in the (0.0 to 1.0) range.
That is the case for: Crease Angle, Curvature 3D, Material, Noise, Tangent.

**Invert**
Inverts the *Mapping*.

### Types

Section anchor. ^rst-ec57c53125b976db

- [Along Stroke](modifiers/alpha/along_stroke.md)
- [Crease Angle](modifiers/alpha/crease_angle.md)
- [Curvature 3D](modifiers/alpha/curvature_3d.md)
- [Distance From Camera](modifiers/alpha/distance_from_camera.md)
- [Distance From Object](modifiers/alpha/distance_from_object.md)
- [Material](modifiers/alpha/material.md)
- [Noise](modifiers/alpha/noise.md)
- [Tangent](modifiers/alpha/tangent.md)

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/alpha.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/freestyle/view_layer/line_style/alpha.html)
