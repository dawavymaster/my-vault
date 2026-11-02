---
title: "Light Paths"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/eevee/render_settings/light_paths.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/render_settings/light_paths.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/render_settings/light_paths.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Light Paths

Section anchor. ^rst-768cc511bb087bda

## Clamping

Section anchor. ^rst-697cfed2ac162b7b

**UI reference**
:Panel:     **Render → Light Paths → Clamping**
### Surface

Section anchor. ^rst-2803d455c87d7049

Reference anchor: `bpy.types.SceneEEVEE.clamp_surface_direct`. ^rst-f4cd8ea8c41d58e0

**Direct Light**
This option limits the maximum light intensity a surface can reflect.
It reduces [Aliasing](../../../glossary/index.md#^rst-5d4bb9a85f27ec13) noise and [Fireflies](../../../glossary/index.md#^rst-cc7bc1694e6022e8) at the cost of accuracy.
Setting this option to 0.0 disables clamping altogether.
Lower values have a greater effect on the resulting image than higher values.

Reference anchor: `bpy.types.SceneEEVEE.clamp_surface_indirect`. ^rst-4ccda24480d02b86

**Indirect Light**
Similar to **Direct Light** but limits the maximum light intensity reflected using
ray-tracing and light-probes.
This also limits the intensity of the world lighting since it is considered indirect light.

**Note**
These options provide a way to limit [Fireflies](../../../glossary/index.md#^rst-cc7bc1694e6022e8) and [Aliasing](../../../glossary/index.md#^rst-5d4bb9a85f27ec13)
of highly reflective surfaces and dense volumes.
However, as values are clamped, intentionally bright highlights may also be reduced.

Care must be taken to balance firefly reduction against loss of desired brightness.

### Volume

Section anchor. ^rst-6bd23640c92f8503

Reference anchor: `bpy.types.SceneEEVEE.clamp_volume_direct`. ^rst-de13c3383ee1f575

**Direct Light**
The same as *Surface Direct Light* but applied to volume direct lighting.

Reference anchor: `bpy.types.SceneEEVEE.clamp_volume_indirect`. ^rst-e777fb4692dc6df0

**Indirect Light**
The same as *Surface Indirect Light* but applied to volume indirect lighting.

## Intensity

Section anchor. ^rst-f9988caa51218f80

**UI reference**
:Panel:     **Render → Light Paths → Intensity**
The intensity controls scale the evaluated lighting contribution in EEVEE.
They do not modify ray depth, sampling, accumulation, or performance characteristics.

Reference anchor: `bpy.types.SceneEEVEE.direct_light_intensity`. ^rst-1454969514013ac6

**Direct Light**
Scales the contribution of direct lighting, including light sources that directly
illuminate surfaces and volumes.

Increasing this value strengthens highlights and direct illumination.
Lowering it reduces the apparent strength of light sources without modifying
their energy settings.

Reference anchor: `bpy.types.SceneEEVEE.indirect_light_intensity`. ^rst-fa3c0d573aa8fab5

**Indirect Light**
Scales the contribution of indirect lighting, including bounced light from
ray tracing and light probes.

This affects global illumination and world lighting.
It can be used to strengthen or weaken the perceived bounce light in a scene.

The scaling is applied after clamping, preserving firefly suppression behavior.
This makes the result behave similarly to a post-lighting compositing adjustment,
while remaining consistent across dithered and blended materials.

These controls are useful for adjusting lighting balance in large environments,
fine-tuning indirect illumination, and balancing direct versus indirect contribution
without modifying individual light settings

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/render_settings/light_paths.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/eevee/render_settings/light_paths.html)
