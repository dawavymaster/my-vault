---
title: "Performance"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/eevee/render_settings/performance.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/render_settings/performance.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/render_settings/performance.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Performance

Section anchor. ^rst-c45989dab8473193

**UI reference**
:Panel:     **Properties → Render → Performance**
Reference anchor: `bpy.types.RenderSettings.use_high_quality_normals`. ^rst-56b576759b26a41b

**High Quality Normals**
Uses higher precision normals and tangents which can improve
visual quality for dense meshes with high frequency textures at the cost of memory.

Reference anchor: `bpy.types.RenderSettings.anisotropic_filter`. ^rst-405e1d6767346823

**Anisotropic Filtering**
Quality of anisotropic filtering used when sampling textures at oblique viewing angles.

Higher values improve the sharpness of textures viewed at a grazing angle,
such as floors, roads, and other surfaces that extend into the distance.
Increasing the setting may have a small impact on performance.

- :Off: Turn off anisotropic filtering.
:2×: Use 2 samples for anisotropic filtering.
:4×: Use 4 samples for anisotropic filtering.
:8×: Use 8 samples for anisotropic filtering.
:16×: Use 16 samples for anisotropic filtering.

## Memory

Section anchor. ^rst-94eba36e5ae60070

Reference anchor: `bpy.types.SceneEEVEE.shadow_pool_size`. ^rst-32f38aeb2d728216

**Shadow Pool**
A bigger pool size allows for more shadows in the scene
but might not fit into GPU memory and decreases performance.
Increasing the size might fix the *Shadow buffer full* error.

**See also**
[Shadow documentation](../light_settings.md#^rst-ce38beaf29e82f27)
Reference anchor: `bpy.types.SceneEEVEE.gi_irradiance_pool_size`. ^rst-575965e1fe279092

**Light Probes Volume Pool**
A bigger pool size allows for more irradiance grids in the scene
but might not fit into GPU memory and decreases performance.

## Viewport

Section anchor. ^rst-3f98dae62b475541

Reference anchor: `bpy.types.RenderSettings.preview_pixel_size`. ^rst-87366dbfbbf91fb3

**Pixel Size**
Option to control the resolution for viewport rendering.
Allows you to speed up viewport rendering, which is especially useful for displays with high DPI.

## Compositor

Section anchor. ^rst-b19d381f4658b3cf

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/render_settings/performance.rst#L65).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/render_settings/performance.rst#L66).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/render_settings/performance.rst#L67).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/render_settings/performance.rst#L68).

Reference anchor: `bpy.types.RenderSettings.compositor_device`. ^rst-bff77a8339578d2e

Reference anchor: `bpy.types.RenderSettings.compositor_precision`. ^rst-503c9b0e6eeba683

Reference anchor: `bpy.types.RenderSettings.compositor_denoise_device`. ^rst-5d5251c011d3e2d3

Reference anchor: `bpy.types.RenderSettings.compositor_denoise_preview_quality`. ^rst-0ed97df216394b75

Reference anchor: `bpy.types.RenderSettings.compositor_denoise_final_quality`. ^rst-8c8718dc5b3c7d04

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/render_settings/performance.rst#L76).

**Device**
The device used for compositing.

- :CPU: Use the CPU for compositing.
- :GPU: Use the GPU for compositing.

**Precision **GPU****
The precision of compositor intermediate result.

- :Auto: Use full precision for final renders, half precision otherwise.
- :Full: Use full precision for final renders and viewport.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/render_settings/performance.rst#L90).

### Denoise Nodes

Section anchor. ^rst-ea32bc4e3e0dfbc5

**Denoising Device**
The device to use to process [Denoise nodes](../../../compositing/types/filter/denoise.md) in the compositor.

- :Auto: Use the same device used by the compositor to process the denoise node.
- :CPU: Use the CPU to process the denoise node.
- :GPU: Use the GPU to process the denoise node if available, otherwise fallback to CPU.

**Preview Quality**
The quality used by [Denoise nodes](../../../compositing/types/filter/denoise.md) during viewport
and interactive compositing of a render if their quality is set to *Follow Scene*.

**:High:**
Produces the highest quality output at the cost of long processing times.
**:Balanced:**
Balanced between performance and quality, typically processing in half the time as *High*,
while retaining most of the quality.
**:Fast:**
Produces an output quickly at a noticeable cost of quality.

**Final Quality**
The quality used by [Denoise nodes](../../../compositing/types/filter/denoise.md) during the final
render if their quality is set to *Follow Scene*.

**:High:**
Produces the highest quality output at the cost of long processing times.
**:Balanced:**
Balanced between performance and quality, typically processing in half the time as *High*,
while retaining most of the quality.
**:Fast:**
Produces an output quickly at a noticeable cost of quality.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/render_settings/performance.rst#L126).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/render_settings/performance.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/eevee/render_settings/performance.html)
