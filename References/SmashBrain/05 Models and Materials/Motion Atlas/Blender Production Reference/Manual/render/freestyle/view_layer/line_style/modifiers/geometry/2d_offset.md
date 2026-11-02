---
title: "2D Offset"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/freestyle/view_layer/line_style/modifiers/geometry/2d_offset.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/modifiers/geometry/2d_offset.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/modifiers/geometry/2d_offset.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../../README.md) and [full license](../../../../../../../LICENSE.txt).

Reference anchor: `bpy.types.LineStyleGeometryModifier_2DOffset`. ^rst-c4df2a1ee43359e3

# 2D Offset

Section anchor. ^rst-4662a495e15777d9

The *2D Offset* modifier adds some two-dimensional offsets to the stroke backbone geometry.
It has two sets of independent options/effects:

**Start, End**
These two options add the given amount of offset to the start (or end) point of the stroke,
along the (2D) normal at those points. The effect is blended over the whole stroke, if you for example,
set only *Start* to 50, the start of the stroke is offset 50 pixels along its normal,
the middle of the stroke, 25 pixels along its own normal, and the end point is not moved.
**X, Y**
These two options simply add a constant horizontal and/or vertical offset to the whole stroke.

---

[Reference library index](../../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/modifiers/geometry/2d_offset.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/freestyle/view_layer/line_style/modifiers/geometry/2d_offset.html)
