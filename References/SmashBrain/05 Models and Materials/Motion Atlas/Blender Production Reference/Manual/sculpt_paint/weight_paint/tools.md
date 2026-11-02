---
title: "Weight Paint Tools"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/weight_paint/tools.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/weight_paint/tools.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/weight_paint/tools.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Weight Paint Tools

Section anchor. ^rst-51046fb31d2883c8

**Brush**
Tool to use for any of the weight paint [brushes](brushes.md).

**Gradient**
Applies a linear/radial weight gradient;
this is useful at times when painting gradual changes in weight becomes difficult.
Blends the weights of selected vertices with unselected vertices.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_weight-paint_tools_gradient.png).
Example of the Gradient tool being used with selected vertices.

**Weight**
The gradient starts at the current selected weight value, blending out to nothing.
**Strength**
Lower values can be used so the gradient mixes in with the existing weights (just like with the brush).
**Type**
The shape of the gradient.

- :Linear: Create gradient that forms a straight line.
- :Radial: Create gradient that forms a circle.

**Note**
These are also available via shortcuts as the [menu operators](editing.md#^rst-15b7765ca9659470).

**Sample**
**Weights**
Sets the brush *Weight* as the weight selected under the cursor.
The sampled weight is displayed in the tool settings.
**Vertex Group**
Displays a list of possible vertex groups to select that are under the cursor.

**[Annotate](../../interface/annotate_tool.md#^rst-2f717fd91341f86a)**
Draw free-hand annotation.

**[Annotate Line](../../interface/annotate_tool.md#^rst-bd3802186903537a)**
Draw straight line annotation.
**[Annotate Polygon](../../interface/annotate_tool.md#^rst-2dbbee2d5e1d7a01)**
Draw a polygon annotation.
**[Annotate Eraser](../../interface/annotate_tool.md#^rst-29a41536d62d255a)**
Erase previous drawn annotations.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/weight_paint/tools.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/weight_paint/tools.html)
