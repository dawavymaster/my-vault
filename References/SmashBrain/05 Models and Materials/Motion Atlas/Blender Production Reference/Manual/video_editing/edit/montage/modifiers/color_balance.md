---
title: "Color Balance Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: video_editing/edit/montage/modifiers/color_balance.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/modifiers/color_balance.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/modifiers/color_balance.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Video Sequencer Modifiers; Color Balance Modifier
Reference anchor: `bpy.types.ColorBalanceModifier`. ^rst-f310a3aaee4cfb61

# Color Balance Modifier

Section anchor. ^rst-102375931d3c4b47

Color balance adjustments, either by the Lift/Gamma/Gain or the Offset/Power/Slope method.

This modifier works similar to the [Color Balance Node](../../../../compositing/types/color/adjust/color_balance.md).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/video-editing_sequencer_sidebar_color-balance-modifier.webp).
> Figure option: :align: right
Depending on the selected method, the following operations can be applied to the color values in the
sequencer color space:

**Lift/Gamma/Gain**
**Lift**
Increases the value of dark colors.
**Gamma**
Adjusts midtones.
**Gain**
Adjusts highlights.

**Offset/Power/Slope (ASC-CDL)**
The following formula is applied to each RGB color value separately: $c_{out} =  (c_{in}×s + o)^p$

**Slope**
The multiplier $s$ influences all color values except black. Its effect is stronger
the brighter the source color is.
**Offset**
Shifts color values after applying Slope by adding the Offset $o$ to them. Note that
the selected value shown in the UI will be reduced by 1, so the default value of 1 means
effectively no offset is applied.
**Power**
Overall exponent $p$, which mainly adjusts the midtones.

> **Included source material:** [_common/masking.rst.frag — pinned source fragment](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/modifiers/_common/masking.rst.frag). Content remains in that linked source-shaped page; inclusion boundaries/options below are retained.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/modifiers/color_balance.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/video_editing/edit/montage/modifiers/color_balance.html)
