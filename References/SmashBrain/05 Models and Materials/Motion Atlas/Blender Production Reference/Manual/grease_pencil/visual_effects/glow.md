---
title: "Glow Visual Effect"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/visual_effects/glow.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/visual_effects/glow.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/visual_effects/glow.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

**Source index terms:** Grease Pencil Visual Effects; Glow Visual Effect
Reference anchor: `bpy.types.ShaderFxGlow`. ^rst-1a587317695e9157

# Glow Visual Effect

Section anchor. ^rst-65db5c8653807bbb

The *Glow* Visual Effect add a glowing rim around the object.

## Options

Section anchor. ^rst-aae30a6bdce6daef

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_visual-effects_glow_panel.png).
> Figure option: :align: center
Glow Visual Effect.

**Mode**
Determines the mode for the glow effect.

**:Luminance:**
The glow light illuminates the entire object.
**:Color:**
The glow light only affect a single color.

**Select Color**
Allows to select a single color to apply the glow light.

**Threshold**
Limits the colors affected by the glow light. (A value of 1 means no colors affected.)

**Glow Color**
Defines the glow color.

**Blend Mode**
The mask blending operation to perform. See [Color Blend Modes](../../glossary/index.md#^rst-7db04645b0aabb8d).

**Opacity**
Control the Opacity of the glow over the object.

**Size X, Y**
Control the glow scale in pixels on the X and Y axis.

**Rotation**
Control the Rotation of the glow.

**Samples**
Number of Blur samples (0 disabled the blur effect).

**Glow Under**
When enabled, glow only affects alpha areas.

## Example

Section anchor. ^rst-170a982af139cb82

**Table: Glow Effect samples. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_visual-effects_glow_original.png).
> Figure option: :width: 200px
Original image.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_visual-effects_glow_luminance.png).
> Figure option: :width: 200px
Mode: Luminance.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_visual-effects_glow_luminance-alpha.png).
> Figure option: :width: 200px
Mode: Luminance (Glow Under).

**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_visual-effects_glow_color.png).
> Figure option: :width: 200px
Mode: Color (Black lines).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/visual_effects/glow.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/visual_effects/glow.html)
