---
title: "Subdivision"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/cycles/render_settings/subdivision.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/render_settings/subdivision.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/render_settings/subdivision.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Subdivision

Section anchor. ^rst-de535802cb8765c3

**UI reference**
:Panel:     **Render → Subdivision**
These settings are used to control [Adaptive Subdivision](../../../modeling/modifiers/generate/subdivision_surface.md#^rst-475464a8abd7ccbf).

Reference anchor: `bpy.types.CyclesRenderSettings.preview_dicing_rate`. ^rst-918e89f61b3addf4

Reference anchor: `bpy.types.CyclesRenderSettings.dicing_rate`. ^rst-8985b183edeb934b

**Dicing Rate Render, Viewport**
Multiplier for the size of [Micropolygons](../../../glossary/index.md#^rst-c5c799af4a96453a) for the final/viewport render.

Reference anchor: `bpy.types.CyclesRenderSettings.offscreen_dicing_scale`. ^rst-1c96a9ed7d4a29dc

**Offscreen Scale**
Multiplier for dicing rate of geometry outside of the camera view.
The dicing rate of objects is gradually increased the further they are outside the camera view.
Lower values provide higher quality reflections and shadows for off screen objects,
while higher values use less memory.

Reference anchor: `bpy.types.CyclesRenderSettings.max_subdivisions`. ^rst-f6ba80b0cee116ae

**Max Subdivisions**
Stop subdividing when this level is reached even if the dicing rate would produce finer [Tessellation](../../../glossary/index.md#^rst-e766e87b24d774b5).

Reference anchor: `bpy.types.CyclesRenderSettings.dicing_camera`. ^rst-f6ecbc51abceef40

**Dicing Camera**
Camera to use as reference point when subdividing geometry,
useful to avoid crawling artifacts in animations when the scene camera is moving.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/render_settings/subdivision.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/cycles/render_settings/subdivision.html)
