---
title: "Filter"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/layers/filter.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/layers/filter.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/layers/filter.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Filter

Section anchor. ^rst-b58222e3066f3624

These options control which types of data are included in the final render for the current view layer.

Reference anchor: `bpy.types.ViewLayer.use_sky`. ^rst-5c2c4050ce6ad25c

**Include**
**Environment **Cycles**, **EEVEE****
Disables rendering the *Environment* render pass in the final render.

Reference anchor: `bpy.types.ViewLayer.use_solid`. ^rst-277831bfe7992aec

**Surfaces **Cycles**, **EEVEE****
Disables rendering object materials in the final render.

Reference anchor: `bpy.types.ViewLayer.use_strand`. ^rst-6bbf46958d051df2

**Curves **Cycles**, **EEVEE****
Disables rendering curve strands in the final render.

Reference anchor: `bpy.types.ViewLayer.use_volumes`. ^rst-4f6f6a6f4fc8c8dc

**Volume **Cycles**, **EEVEE****
Disables rendering [Volumes](../../modeling/volumes/index.md) in the final render.

Reference anchor: `bpy.types.ViewLayer.use_grease_pencil`. ^rst-90adca20ce06e25e

**Grease Pencil **Cycles**, **EEVEE****
Render Grease Pencil objects on current layer

Reference anchor: `bpy.types.ViewLayer.use_motion_blur`. ^rst-cc4e793d44526a05

**Use**
**Motion Blur **Cycles**, **EEVEE****
Render motion blur for current layer,
if enabled in the [Render Settings](../cycles/render_settings/motion_blur.md#^rst-fd731c6de5e6dfe6).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/layers/filter.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/layers/filter.html)
