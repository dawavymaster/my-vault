---
title: "Tint Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modifiers/color/tint.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/color/tint.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/color/tint.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Grease Pencil Modifiers; Tint Modifier
Reference anchor: `bpy.types.GreasePencilTintModifier`. ^rst-b604c6f0d214fe7f

# Tint Modifier

Section anchor. ^rst-0d569048dc76d7ca

The *Tint* Modifier colorize the original stroke or fill with a selected color.

## Options

Section anchor. ^rst-aae30a6bdce6daef

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_color_tint_panel.png).
> Figure option: :align: right
Tint Modifier.

**Mode**
The color transformation will be applied on the stroke and/or the fill color.

Stroke & Fill, Stroke, Fill

**Strength**
Controls the amount for the color mixing.

A value of 0 respect the original stroke's color,
a value of 1.0 totally replace the original color with the tint color.

A shift greater than 1.0 will make the points alpha less transparent than originally (2.0 is fully opaque).

**Tint Type**
**:Uniform:**
**Color**
Defines the tint color for mixing with the original color.
**:Gradient:**
**Color Ramp**
Defines the tint gradient color for mixing with the original color.
For controls see [ui-color-ramp-widget](../../../interface/controls/templates/color_ramp.md#^rst-7c2fd7f7cca8870d).
**Object**
A [ui-data-id](../../../interface/controls/templates/data_block.md#^rst-eb3d55a97429e6ec) to select an object (usually an empty),
which position and rotation will be used to define the center of the effect.
**Radius**
Defines the maximum distance of the effect.

### Influence

Section anchor. ^rst-a7c6139bd8cbc4d7

See [grease-pencil-modifier-influence-filters](../introduction.md#^rst-97a8e21366dc8e0b).

## Example

Section anchor. ^rst-b201954b720b4853

**Table: Tint uniform color sample. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_color_tint_factor-0.png).
> Figure option: :width: 200px
Strength: 0 (original color).

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_color_tint_factor-05.png).
> Figure option: :width: 200px
Strength: 0.5.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_color_tint_factor-1.png).
> Figure option: :width: 200px
Strength: 1.0 (fully tinted).

**Table: Tint gradient color sample. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_color_tint_gradient-01.png).
> Figure option: :width: 200px
Radius: 1, Strength: 1.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_color_tint_gradient-02.png).
> Figure option: :width: 200px
Radius: 5, Strength: 1.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_color_tint_gradient-03.png).
> Figure option: :width: 200px
Radius: 10, Strength: 1.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/color/tint.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modifiers/color/tint.html)
