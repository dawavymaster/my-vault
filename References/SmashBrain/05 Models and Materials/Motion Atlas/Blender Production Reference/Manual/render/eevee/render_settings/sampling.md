---
title: "Sampling"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/eevee/render_settings/sampling.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/render_settings/sampling.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/render_settings/sampling.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Sampling

Section anchor. ^rst-3e99257f46f4d46f

EEVEE uses a process called Temporal Anti-Aliasing (TAA) which reduces [Aliasing](../../../glossary/index.md#^rst-5d4bb9a85f27ec13).
TAA is sample based so the more samples the more aliasing is reduced at the cost of performance.

**UI reference**
:Panel:     **Render → Sampling**
## Viewport

Section anchor. ^rst-bada802664e5bef0

Reference anchor: `bpy.types.SceneEEVEE.taa_samples`. ^rst-cf15ae52641eb5a8

**Samples**
The number of samples to use in the 3D Viewport.
When setting this to zero the viewport will be resampled continuously.

Reference anchor: `bpy.types.SceneEEVEE.use_taa_reprojection`. ^rst-a4b736401f123c7a

**Temporal Reprojection**
Reduces noise while moving the viewport or during animation playback. Can leave some ghosting.

Reference anchor: `bpy.types.SceneEEVEE.use_shadow_jitter_viewport`. ^rst-2cd941ac9a0339c8

**Jittered Shadows**
Enable jittered shadows on the viewport.
Jittered shadows are always enabled for final renders.
This also affects any transparent shadows.

## Render

Section anchor. ^rst-dce7f2d9718d46af

Reference anchor: `bpy.types.SceneEEVEE.taa_render_samples`. ^rst-722b81b5781f67ee

**Samples**
The number of samples to use in the final render.

Reference anchor: `bpy.types.SceneEEVEE.time_limit`. ^rst-61e60330ac27225d

**Time Limit**
Stops rendering if the time exceeds the limit, even if the desired sample count
hasn't been reached yet. Setting this value to zero disables the limit.

**Note: The time limit does not include pre-render processing time, only render time.**
Reference anchor: `bpy.types.SceneEEVEE.use_shadows`. ^rst-7b9e89c4c252752a

## Shadows

Section anchor. ^rst-42fe1ab38b37b886

Reference anchor: `bpy.types.SceneEEVEE.shadow_ray_count`. ^rst-270c9f8abe790168

**Rays**
Number of rays to trace for each light.
Higher values reduces the noise caused by random shadow sampling.

Reference anchor: `bpy.types.SceneEEVEE.shadow_step_count`. ^rst-c8c24fae9a4b8801

**Steps**
Number of shadow map sample per shadow ray.
Higher step count results in softer shadows but have a higher cost.

Reference anchor: `bpy.types.SceneEEVEE.use_volumetric_shadows`. ^rst-c1a187ba222a93c8

**Volumetric Shadows**
Approximate light absorption of the surrounding volume objects. This makes the volumes more opaque to light.
This is a very computationally expensive option and has limitations.

Reference anchor: `bpy.types.SceneEEVEE.volumetric_shadow_samples`. ^rst-eafce5e38684b005

**Steps**
Number of steps to compute volumetric shadowing.

**See also: [Volume Limitations](../limitations/limitations.md#^rst-1b032546b050ecbe).**
Reference anchor: `bpy.types.SceneEEVEE.shadow_resolution_scale`. ^rst-234da3ca83fd9d4a

**Resolution**
Resolution percentage of shadow maps.

## Advanced

Section anchor. ^rst-797ecbd458d4a71d

Reference anchor: `bpy.types.SceneEEVEE.light_threshold`. ^rst-40e5c69d152251d9

**Light Threshold**
Minimum light intensity for a light to contribute to the lighting.
Used to compute the distance at which to cut-off lights influence.
Lower values improve performance.

**See also**
[Custom Distance](../light_settings.md#^rst-6689fbe0841a0de9) overrides this setting.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/render_settings/sampling.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/eevee/render_settings/sampling.html)
