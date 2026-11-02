---
title: "Sinus Displacement"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/freestyle/view_layer/line_style/modifiers/geometry/sinus_displacement.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/modifiers/geometry/sinus_displacement.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/modifiers/geometry/sinus_displacement.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../../README.md) and [full license](../../../../../../../LICENSE.txt).

Reference anchor: `bpy.types.LineStyleGeometryModifier_SinusDisplacement`. ^rst-73017b738f8f2e28

# Sinus Displacement

Section anchor. ^rst-bfe8125ea74e4edc

The *Sinus Displacement* modifier adds a sinusoidal displacement to the stroke.

**Wavelength**
How wide the undulations are along the stroke.
**Amplitude**
How high the undulations are across the stroke.
**Phase**
Allows "offsetting" ("moving") the undulations along the stroke.

**Tip**
The undulations this modifier produces look exactly the same at a Phase of `0`
and any positive or negative multiple of the `Wavelength` set on the modifier.
This can be used for rendering short video sequences with wavy lines
that can then be seamlessly looped without any visual jumps in the undulations along the line.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_freestyle_parameter-editor_line-style_modifiers_geometry_sinus-displacement_example.png).
> Figure option: :width: 50%
> Figure option: :align: center
Sinus Displacement modifier demo by T.K.
([blend-file ](https://archive.blender.org/wiki/2015/index.php/File:Toycar_Sinus.zip)).

---

[Reference library index](../../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/modifiers/geometry/sinus_displacement.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/freestyle/view_layer/line_style/modifiers/geometry/sinus_displacement.html)
