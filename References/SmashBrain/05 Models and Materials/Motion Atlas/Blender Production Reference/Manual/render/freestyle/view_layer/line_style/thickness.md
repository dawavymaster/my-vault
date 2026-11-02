---
title: "Thickness"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/freestyle/view_layer/line_style/thickness.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/thickness.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/thickness.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Thickness

Section anchor. ^rst-7c94b67f131a75a3

Controls the thickness of the Freestyle strokes.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_freestyle_parameter-editor_line-style_thickness_tab.png).
> Figure option: :align: center
> Figure option: :width: 50%
Line Style: Thickness.

**Base Thickness**
The base thickness for this line style.

**Thickness Position**
Control the position of stroke thickness from the original (backbone) stroke geometry. There are four choices:

**:Center:**
The thickness is evenly split to the left and right side of the stroke geometry.
**:Inside:**
The strokes are drawn within object boundary.
**:Outside:**
The strokes are drawn outside the object boundary.
**:Relative:**
Specifies the relative position by a number between 0.0 (inside) and 1.0 (outside),
in the *Thickness Ratio* number field just below.

**Note**
The thickness position options are applied only to strokes of edge types
*Silhouette* and *Border*,
since these are the only edge types defined in terms of the object boundary.
Strokes of other edge types are always drawn using the *Center* option.

## Modifiers

Section anchor. ^rst-0b58e0b24abbf231

### Common Options

Section anchor. ^rst-073e2079649ecdda

**Mix**
The modifier output can be mixed with the base property using the usual methods
(see for example the [Mix compositing node](../../../../compositing/types/color/mix_color.md)).
**Influence**
How much the result of this modifier affects the current property.

### Types

Section anchor. ^rst-b342cd04b53a296a

- [Along Stroke](modifiers/thickness/along_stroke.md)
- [Calligraphy](modifiers/thickness/calligraphy.md)
- [Crease Angle](modifiers/thickness/crease_angle.md)
- [Curvature 3D](modifiers/thickness/curvature_3d.md)
- [Distance From Camera](modifiers/thickness/distance_from_camera.md)
- [Distance From Object](modifiers/thickness/distance_from_object.md)
- [Material](modifiers/thickness/material.md)
- [Noise](modifiers/thickness/noise.md)
- [Tangent](modifiers/thickness/tangent.md)

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/thickness.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/freestyle/view_layer/line_style/thickness.html)
