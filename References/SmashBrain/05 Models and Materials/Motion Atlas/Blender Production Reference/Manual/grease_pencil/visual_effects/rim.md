---
title: "Rim Visual Effect"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/visual_effects/rim.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/visual_effects/rim.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/visual_effects/rim.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

**Source index terms:** Grease Pencil Visual Effects; Rim Visual Effect
Reference anchor: `bpy.types.ShaderFxRim`. ^rst-9699e9433d639cad

# Rim Visual Effect

Section anchor. ^rst-0a94e04163b6646f

The *Rim* Visual Effect shows a simulated rim light on the object contour.

For simulating the rim light, a masked color silhouette of the object is
displaced in horizontal and/or vertical direction.

Many blending modes can be applied to the resulting mask.

## Options

Section anchor. ^rst-aa9d41cc8179030d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_visual-effects_rim_panel.png).
> Figure option: :align: right
Rim Visual Effect.

**Rim Color**
Defines the rim light color.

**Mask Color**
Defines a color to keep unaltered.

**Blend Mode**
The mask blending operation to perform. See [Color Blend Modes](../../glossary/index.md#^rst-7db04645b0aabb8d).

**Offset X, Y**
Control the color mask displacement in pixels on the X and Y axis.

### Blur

Section anchor. ^rst-8c43f003d8e8b774

**Blur X, Y**
Control the blur scale in pixels on the X and Y axis.

**Samples**
Number of blur samples (0 disabled the blur effect).

## Example

Section anchor. ^rst-e2b0529853aa2d27

**Table: Rim Effect samples (Mode: Add). — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_visual-effects_rim_original.png).
> Figure option: :width: 200px
Original image.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_visual-effects_rim_no-blur.png).
> Figure option: :width: 200px
No blur.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_visual-effects_rim_blur.png).
> Figure option: :width: 200px
Blur.

**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_visual-effects_rim_mask.png).
> Figure option: :width: 200px
Mask color: Black.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/visual_effects/rim.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/visual_effects/rim.html)
