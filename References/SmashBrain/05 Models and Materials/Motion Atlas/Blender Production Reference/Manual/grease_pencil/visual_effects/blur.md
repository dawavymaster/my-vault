---
title: "Blur Visual Effect"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/visual_effects/blur.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/visual_effects/blur.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/visual_effects/blur.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

**Source index terms:** Grease Pencil Visual Effects; Blur Visual Effect
Reference anchor: `bpy.types.ShaderFxBlur`. ^rst-d17650e7850905d7

# Blur Visual Effect

Section anchor. ^rst-a760c7c587635e99

The *Blur* Visual Effect applies a Gaussian blur to the object.

## Options

Section anchor. ^rst-aae30a6bdce6daef

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_visual-effects_blur_panel.png).
> Figure option: :align: right
Blur Visual Effect.

**Samples**
Number of blur samples (0 disabled the blur effect).

**Use Depth of Field**
When enabled, the blur effect uses the focal plane distance of the actual camera to
calculate the object blur. Only available in camera view.

**Size X, Y**
Control the blur scale in pixels on the X and Y axis.

**Rotation**
Control the Rotation of the blur.

## Example

Section anchor. ^rst-7ecce2e95b276c88

**Table: Blur Effect samples (Samples: 8). — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_visual-effects_blur_factor-0.png).
> Figure option: :width: 200px
Original Model.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_visual-effects_blur_factor-10.png).
> Figure option: :width: 200px
Factor: 10, 10.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_visual-effects_blur_factor-50.png).
> Figure option: :width: 200px
Factor: 50, 50.

**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_visual-effects_blur_factor-100.png).
> Figure option: :width: 200px
Factor: 100, 100.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/visual_effects/blur.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/visual_effects/blur.html)
