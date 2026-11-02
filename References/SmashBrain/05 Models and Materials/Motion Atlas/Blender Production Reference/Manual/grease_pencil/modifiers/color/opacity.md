---
title: "Opacity Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modifiers/color/opacity.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/color/opacity.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/color/opacity.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Grease Pencil Modifiers; Opacity Modifier
Reference anchor: `bpy.types.GreasePencilOpacityModifier`. ^rst-61e8545dee289ea0

# Opacity Modifier

Section anchor. ^rst-4d5e3f927b854093

The *Opacity* Modifier change the opacity (alpha) value of the stroke points.

The alpha value in Grease Pencil is stored per-point.
The modifier can alter these values to go from totally transparent points to totally opaque points.

## Options

Section anchor. ^rst-3704ad8064961456

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_color_opacity_panel.png).
> Figure option: :align: right
Opacity Modifier.

**Mode**
The color transformation will be applied to the stroke/fill color or stroke Hardness.
When Hardness is selected the opacity affects the stroke's transparency (alpha) from the center to the border.

Stroke & Fill, Stroke, Fill, or Hardness

**Uniform Opacity**
When enabled, makes the opacity equal for the entire strokes.

**Strength**
Absolute opacity for the stroke points.

**Opacity Factor**
Controls the opacity value of the stroke points.
A value of 1.0 respect the original alpha value of the points,
a shift less than 1.0 make the points more transparent than originally,
and a shift greater than 1.0 make the points more opaque than originally.

Sets value to 2.0 makes the points alpha fully opaque.

### Influence

Section anchor. ^rst-b65d2eb46bb37c08

See [grease-pencil-modifier-influence-filters](../introduction.md#^rst-97a8e21366dc8e0b).

## Example

Section anchor. ^rst-b36e2e8a1a7d0f7d

**Table: Opacity Factor samples. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_color_opacity_factor-03.png).
> Figure option: :width: 200px
Opacity Factor: 0.3.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_color_opacity_factor-1.png).
> Figure option: :width: 200px
Opacity Factor: 1.0 (original alpha).

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_color_opacity_factor-2.png).
> Figure option: :width: 200px
Opacity Factor: 2.0 (fully opaque).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/color/opacity.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modifiers/color/opacity.html)
