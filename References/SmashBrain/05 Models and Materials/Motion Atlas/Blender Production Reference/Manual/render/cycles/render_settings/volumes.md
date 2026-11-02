---
title: "Volumes"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/cycles/render_settings/volumes.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/render_settings/volumes.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/render_settings/volumes.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Volumes

Section anchor. ^rst-254b23ba0f36ed09

**UI reference**
:Panel:     **Render → Volumes**
Reference anchor: `bpy.types.CyclesRenderSettings.volume_biased`. ^rst-9dcb4cf004d99c90

**Biased**
Default volume rendering algorithm is based on null scattering, which is unbiased and has less artifacts,
but could be noisier. Biased option uses ray marching, with controls for steps size and max steps.

**Note**
The following only exists for biased ray marching.

Volume *Step* size is the distance between volume shader samples.
Cycles automatically estimates this distance based on voxel size in
volume objects and smoke simulations.

Render time can be reduced by increasing the step size, at the cost of
potentially losing some volume detail. For procedural volume shaders
that add detail, step size can be increased per object, material or world.

Reference anchor: `bpy.types.CyclesRenderSettings.volume_step_rate`. ^rst-c244d6886e263aad

**Step Rate Render **Biased****
Global multiplier on the step size for all volumes in renders.
Increase to reduce render time, at the cost of losing detail.

Reference anchor: `bpy.types.CyclesRenderSettings.volume_preview_step_rate`. ^rst-2c28da655efd094c

**Viewport **Biased****
Global multiplier on the step size for all volumes in the viewport.
Increase for more responsive viewport rendering.

Reference anchor: `bpy.types.CyclesRenderSettings.volume_max_steps`. ^rst-9ef51e9bca84b009

**Max Steps **Biased****
Maximum number of steps through the volume before giving up,
to protect from extremely long render times with big objects or small step sizes.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/render_settings/volumes.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/cycles/render_settings/volumes.html)
