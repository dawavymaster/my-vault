---
title: "Shape"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/brush/shape.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/brush/shape.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/brush/shape.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Shape

Section anchor. ^rst-7a5e1b1f9c5a6065

The *Shape* panel contains settings that control the shape of the brush.

**Falloff**
See [Falloff](falloff.md) for more information.

Reference anchor: `bpy.types.Brush.hardness`. ^rst-749ba45034eb2782

**Hardness **Sculpt Mode****
How close the brush falloff starts from the edge of the brush.

**[icon omitted: stylus_pressure] (Hardness Pressure)**
Adjusts the hardness based on the stylus pressure when using a [Graphics Tablet](../../getting_started/configuration/hardware.md#^rst-a2c3c080c225cce7).
**[icon omitted: rightarrow] / [icon omitted: downarrow_hlt] (Expand/Collapse)**
Show or hide the customizable pressure curve.

**Custom Curve**
By default this is a straight line with positive slope such that
increased pressure results in a harder brush falloff.

For the curve controls see: [Curve widget](../../interface/controls/templates/curve.md#^rst-ead66f21540f0584).

Reference anchor: `bpy.types.Brush.tip_roundness`. ^rst-1eaf3dba4bf56611

**Tip Roundness **Sculpt Mode****
The factor to control how round the brush is. A value of zero will make the brush square.
Note, the [Falloff](falloff.md)
is only applied to the rounded portions of the brush.

Reference anchor: `bpy.types.Brush.tip_scale_x`. ^rst-e013bf7418908290

**Tip Scale X **Sculpt Mode****
Scale of the brush tip in the X axis. This is useful for achieving a painting stroke like a marker or paint
roller.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/brush/shape.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/brush/shape.html)
