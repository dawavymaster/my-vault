---
title: "Grease Pencil"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/cycles/render_settings/grease_pencil.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/render_settings/grease_pencil.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/render_settings/grease_pencil.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Grease Pencil

Section anchor. ^rst-54e6093618977ae4

**UI reference**
:Panel:     **Render → Grease Pencil**
This panel contains settings that control the rendering of [Grease Pencil lines](../../../grease_pencil/index.md).

## Viewport

Section anchor. ^rst-c9b67f325bb06c71

Reference anchor: `bpy.types.SceneGpencil.antialias_threshold`. ^rst-168bb4ad6158f749

**SMAA Threshold**
Threshold for the edge detection algorithm used to correct aliasing for the 3D Viewport,
Higher values may result in loss of detail due to excessive blurring.

## Render

Section anchor. ^rst-de87f0a34f4e290b

Reference anchor: `bpy.types.SceneGpencil.antialias_threshold_render`. ^rst-817d99fe58a10176

**SMAA Threshold**
Threshold for the edge detection algorithm used to correct aliasing for the final render,
Higher values may result in loss of detail due to excessive blurring.

Reference anchor: `bpy.types.SceneGpencil.aa_samples`. ^rst-cdbe18e9e23e31cd

**SSAA Samples**
Number of samples used for super-sampling anti-aliasing in the final render.
Higher values produce smoother lines but increase render time.

Reference anchor: `bpy.types.SceneGpencil.motion_blur_steps`. ^rst-7cd3e4134c688b67

**Motion Blur Steps**
Controls accuracy of [motion blur](../../../glossary/index.md#^rst-d0c9142d1430bf2e), more steps result in longer render time.
Only used when [Motion Blur](motion_blur.md#^rst-fd731c6de5e6dfe6) is enabled.
Set to 0 to disable motion blur for Grease Pencil objects.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/render_settings/grease_pencil.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/cycles/render_settings/grease_pencil.html)
