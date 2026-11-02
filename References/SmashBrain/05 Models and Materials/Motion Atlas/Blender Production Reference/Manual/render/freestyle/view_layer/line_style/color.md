---
title: "Color"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/freestyle/view_layer/line_style/color.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/color.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/color.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Color

Section anchor. ^rst-77f7372326003e67

In this tab you control the color of your strokes.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_freestyle_parameter-editor_line-style_color_tab.png).
> Figure option: :align: center
> Figure option: :width: 50%
Line Style: Color.

Reference anchor: `bpy.types.FreestyleLineStyle.color`. ^rst-67c24adc3a29073a

**Base Color**
The base color for this line style.

Reference anchor: `bpy.ops.scene.freestyle_color_modifier_add`. ^rst-7cf15ec2f2f890d5

## Modifiers

Section anchor. ^rst-53ee88de8f28467d

### Common Options

Section anchor. ^rst-ca3744c37884cae9

**Mix**
The modifier output can be mixed with the base property using the usual methods
(see for example the [Mix compositing node](../../../../compositing/types/color/mix_color.md)).
**Influence**
How much the result of this modifier affects the current property.
**Color Ramp**
Each modifier has [color ramp](../../../../interface/controls/templates/color_ramp.md#^rst-7c2fd7f7cca8870d) that maps the property to a stroke color.

### Types

Section anchor. ^rst-d6bbd46f03ae8d87

- [Along Stroke](modifiers/color/along_stroke.md)
- [Crease Angle](modifiers/color/crease_angle.md)
- [Curvature 3D](modifiers/color/curvature_3d.md)
- [Distance from Camera](modifiers/color/distance_from_camera.md)
- [Distance from Object](modifiers/color/distance_from_object.md)
- [Material](modifiers/color/material.md)
- [Noise](modifiers/color/noise.md)
- [Tangent](modifiers/color/tangent.md)

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/color.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/freestyle/view_layer/line_style/color.html)
