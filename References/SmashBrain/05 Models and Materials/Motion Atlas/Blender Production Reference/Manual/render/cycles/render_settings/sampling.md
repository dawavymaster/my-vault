---
title: "Sampling"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/cycles/render_settings/sampling.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/render_settings/sampling.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/render_settings/sampling.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Sampling

Section anchor. ^rst-e85225423c136d16

**UI reference**
:Panel:     **Render → Sampling**
Sampling is the process of tracing rays from the camera into the scene and
bouncing them around until they reach a light source such as a Light object,
an emissive mesh, or the world background. The algorithm for this is known
as the integrator.

Reference anchor: `bpy.types.CyclesRenderSettings.preview_samples`. ^rst-d662bfe848ee78a7

**Viewport (Max) Samples**
The number of paths to trace per pixel in the 3D Viewport
(when using the *Rendered* [shading mode](../../../editors/3dview/display/shading.md)).
Setting this value to zero enables indefinite sampling.

Reference anchor: `bpy.types.CyclesRenderSettings.samples`. ^rst-b48873def57e747e

**Render (Max) Samples**
The number of paths to trace per pixel in the final render.
A higher number results in a cleaner image at the cost of a longer render time.

Reference anchor: `bpy.types.CyclesRenderSettings.time_limit`. ^rst-feb23feb4cb74587

**Time Limit**
Stops rendering if the time exceeds the limit, even if the desired sample count
hasn't been reached yet. Setting this value to zero disables the limit.

**Note: The time limit does not include pre-render processing time, only render time.**
Reference anchor: `bpy.types.CyclesRenderSettings.use_adaptive_sampling`. ^rst-5ca90d3c40d65572

## Adaptive Sampling

Section anchor. ^rst-b435890a80d0c78b

If the *Noise Threshold* checkbox is enabled, Cycles will use adaptive sampling,
cutting short the sampling process in areas that have become less noisy than the
specified threshold value -- in other words, not wasting time further refining
areas that already look good enough. For example, hair on a character may need many samples,
but the background may only need few.

Reference anchor: `bpy.types.CyclesRenderSettings.adaptive_threshold`. ^rst-32ffdca6637c89f1

Reference anchor: `bpy.types.CyclesRenderSettings.preview_adaptive_threshold`. ^rst-872d4e0142edb2a1

**Noise Threshold**
The threshold to decide whether to continue sampling a pixel.
Typical values are in the range from 0.1 to 0.001, with lower values meaning better
quality but longer render times.
Setting this to 0 makes Cycles guess an automatic value based on the total sample count.

Reference anchor: `bpy.types.CyclesRenderSettings.adaptive_min_samples`. ^rst-baaceb3d0987fea4

Reference anchor: `bpy.types.CyclesRenderSettings.preview_adaptive_min_samples`. ^rst-bcd34e2c2df05cf9

**Min Samples**
The minimum number of samples a pixel receives before adaptive sampling is applied.
When set to 0 (default), Cycles automatically picks a value determined by the *Noise Threshold*.

Reference anchor: `render-cycles-settings-viewport-denoising`. ^rst-323f9aa0d1c24294

## Denoising

Section anchor. ^rst-47ab459152158470

Denoising uses a specialized algorithm to get a less noisy image without requiring more samples.

**See also**
If you enable the *Denoising Data* [render pass](../../layers/passes.md), you can
alternatively denoise in the compositing step using the [Denoise Node](../../../compositing/types/filter/denoise.md).

Reference anchor: `bpy.types.CyclesRenderSettings.use_preview_denoising`. ^rst-987c46a8f24001e4

**Denoise (Viewport)**
Whether to perform denoising for the 3D Viewport in the *Rendered* shading mode.

Reference anchor: `bpy.types.CyclesRenderSettings.use_denoising`. ^rst-d077c3644d553fa4

**Denoise (Render)**
Whether to perform denoising for the final rendered image.

Reference anchor: `bpy.types.CyclesRenderSettings.preview_denoiser`. ^rst-9706baf2cdc125a9

Reference anchor: `bpy.types.CyclesRenderSettings.denoiser`. ^rst-79ca1f6b6f1c007f

**Denoiser**
The algorithm to use.

**:Automatic:**
Uses GPU accelerated denoising if supported, for best performance.
Prefers OpenImageDenoise over OptiX.
**:OpenImageDenoise:**
Uses Intel's [Open Image Denoise ](https://www.openimagedenoise.org/),
an AI denoiser. Typically provides the highest quality.
**:OptiX:**
Uses NVIDIA's OptiX AI denoiser.
Supports GPU acceleration on some older NVIDIA GPUs where OpenImageDenoise does not.

Only available on NVIDIA GPUs when configured in the [editors_preferences_cycles](../../../editors/preferences/system.md#^rst-a4c158734a712df0) user preferences.

Reference anchor: `bpy.types.CyclesRenderSettings.preview_denoising_input_passes`. ^rst-968f12db6494bac6

Reference anchor: `bpy.types.CyclesRenderSettings.denoising_input_passes`. ^rst-c9ada7f9c71bbaa8

**Passes**
Controls which [Render Passes](../../layers/passes.md) the denoiser should use as input.
Generally, the more passes the denoiser has access to, the better the result.
It is recommended to use at least *Albedo* as *None* can blur out details,
especially at lower sample counts.

- :None: Denoises the image using color data.
- :Albedo: Denoises the image using color and albedo data.
- :Albedo + Normal: Denoises the image using color, albedo, and normal pass data.

Reference anchor: `bpy.types.CyclesRenderSettings.preview_denoising_prefilter`. ^rst-0bf19217936ff3a8

Reference anchor: `bpy.types.CyclesRenderSettings.denoising_prefilter`. ^rst-05ddeb27f0f51cd7

**Prefilter **OpenImageDenoise****
Controls whether prefiltering is applied to the *Passes* before denoising.
Visible only when using *OpenImageDenoise*.

**:None:**
Does not apply any prefiltering to the input passes. This option retains the most detail and
is the fastest, but assumes the input passes are noise free which may require a high sample count.
If the input passes aren't noise free, then noise will remain in the image after denoising.
**:Fast:**
Assumes the input passes are not noise free, yet does not apply prefiltering to the input passes.
This option is faster than *Accurate* but produces a blurrier result.
**:Accurate:**
Prefilters the input passes before denoising to reduce noise. This option usually produces
more detailed results than *Fast*, but with increased processing time.

Reference anchor: `bpy.types.CyclesRenderSettings.preview_denoising_quality`. ^rst-654f77c759c6b59d

Reference anchor: `bpy.types.CyclesRenderSettings.denoising_quality`. ^rst-a238811f4cf85d35

**Quality **OpenImageDenoise****
Overall denoising quality.
Visible only when using *OpenImageDenoise*.

- :High: Produces the highest quality at the cost of time.
- :Balanced: Balanced between performance and quality.
- :Fast: Sacrifices quality for speed (ideal for viewport rendering).

Reference anchor: `bpy.types.CyclesRenderSettings.preview_denoising_start_sample`. ^rst-6b99f468eaa5859a

**Start Sample**
Sample at which to start denoising in the 3D Viewport.

Reference anchor: `bpy.types.CyclesRenderSettings.preview_denoising_use_gpu`. ^rst-ca1bd2a0551dc94c

Reference anchor: `bpy.types.CyclesRenderSettings.denoising_use_gpu`. ^rst-246e178a27e4e4c2

**Use GPU**
Perform denoising on the GPU.
This is significantly faster than on CPU, but requires additional GPU memory.
When large scenes need more GPU memory, this option can be disabled.

See [GPU Rendering](../gpu_rendering.md) for details on supported GPUs.

Reference anchor: `bpy.types.CyclesRenderSettings.use_guiding`. ^rst-c623afd8197c0e2d

## Path Guiding

Section anchor. ^rst-6cfb53797802634e

Path guiding helps reduce noise in scenes where finding a path to a light source is difficult for
regular path tracing, for example when a room is lit through a small door opening.
Important light directions are learned over time, improving as more samples are taken.

**Note**
- Path guiding is only available when rendering on a CPU.
- While path guiding helps render caustics in some scenes, it is not designed for complex caustics
as they are harder to learn and guide.

**See also**
[render-cycles-lights-area-portals](../light_settings.md#^rst-bd0e3c3d774e2d0d) to guide the path tracing manually.
Reference anchor: `bpy.types.CyclesRenderSettings.guiding_training_samples`. ^rst-2171211203d95471

**Training Samples**
The maximum number of samples to use for training. A value of 0 will keep training until
the end of the render. Usually 128 to 256 training samples is enough for accurate guiding.
Higher values can lead to a minor increases in guiding quality but with increased render times.

Reference anchor: `bpy.types.CyclesRenderSettings.use_surface_guiding`. ^rst-c52cce86469da42c

**Surface**
Enable path guiding for the diffuse and glossy components of surfaces.

Reference anchor: `bpy.types.CyclesRenderSettings.use_volume_guiding`. ^rst-05c6a01135c153f1

**Volume**
Enable path guiding inside volumes.

## Lights

Section anchor. ^rst-3335952a31c11f4b

Reference anchor: `bpy.types.CyclesRenderSettings.use_light_tree`. ^rst-f295f8f35e5513e9

**Light Tree**
Use a light tree to more effectively sample lights in the scene, taking into account
distance and estimated intensity.
This can significantly reduce noise, at the cost of a somewhat longer render time per sample.

Certain lighting properties are not accounted for in the light tree. This includes custom
falloff, ray visibility, and complex shader node setups including textures.
This can result in an increase in noise in some scenes that make use of these features.

Reference anchor: `bpy.types.CyclesRenderSettings.light_sampling_threshold`. ^rst-34b3f50f7610c0c0

**Light Threshold**
Probabilistically terminates light samples when the light contribution is below the threshold.
This avoids wasting time on lights that contribute little to the image.
Zero disables the test.

## Advanced

Section anchor. ^rst-ba5a1e7dd8fc6928

Reference anchor: `bpy.types.CyclesRenderSettings.sampling_pattern`. ^rst-c2f3d0bc621cced6

**Pattern**
The random sampling pattern used by the integrator.

**:Automatic:**
Use *Blue-Noise* (see below), but with a tweak for viewport rendering to get better quality in the
first sample. This is useful for interactive changes (panning the view, moving an object...)
where the render is constantly restarting.
**:Classic:**
Use pre-computed tables of Owen-scrambled Sobol for random sampling.
**:Blue-Noise:**
Use a blue-noise pattern, which optimizes the frequency distribution.
If the full number of samples is rendered, the output typically appears smoother than *Classic*
despite not actually reducing the overall noise.

Reference anchor: `bpy.types.CyclesRenderSettings.seed`. ^rst-4415063fbeb69649

**Seed**
Seed value for integrator to get different noise patterns.

Reference anchor: `bpy.types.CyclesRenderSettings.use_animated_seed`. ^rst-b48d9bad52c5df14

**[icon omitted: time] Use Animated Seed**
Changes the seed for each frame. It is a good idea to enable this
when rendering animations because a varying noise pattern is less noticeable.

**Scrambling Distance**
A technique that reduces the randomness between pixels in an attempt to improve GPU rendering performance,
at the cost of potential artifacts. Not compatible with the *Blue-Noise* sampling pattern.

Reference anchor: `bpy.types.CyclesRenderSettings.auto_scrambling_distance`. ^rst-4ce5c92ae467e57e

**Automatic**
Adapts the scrambling distance based on the sample count.

Reference anchor: `bpy.types.CyclesRenderSettings.preview_scrambling_distance`. ^rst-42ceeba901cf80ff

**Viewport**
Uses the *Scrambling Distance* adjustment for viewport rendering.
This will make rendering faster but may cause flickering.

Reference anchor: `bpy.types.CyclesRenderSettings.scrambling_distance`. ^rst-c68d3520ffa78ccf

**Multiplier**
A multiplier for the scrambling distance. Values below one will reduce the distance, having the potential
to improve GPU rendering performance but increase the visibility of artifacts.

Reference anchor: `bpy.types.CyclesRenderSettings.min_light_bounces`. ^rst-6a9ac67147c6ce4d

**Min Light Bounces**
Minimum number of light bounces for each path,
after which the integrator uses Russian Roulette to terminate paths that contribute less to the image.
Setting this higher gives less noise, but may also increase render time considerably. For a low number
of [maximum bounces](light_paths.md#^rst-59e2cfaaf4b2f84e), it is strongly recommended to
set this minimum to the same value.

Reference anchor: `bpy.types.CyclesRenderSettings.min_transparent_bounces`. ^rst-8b9ec9f4fb62d67d

**Min Transparent Bounces**
Minimum number of [transparent](light_paths.md#^rst-7cf10c1c9004b544) bounces
(more specifically "passthroughs"). Setting this higher reduces noise in the first bounces,
but can also be less efficient for more complex geometry like hair and volumes.

Reference anchor: `bpy.types.CyclesRenderSettings.use_layer_samples`. ^rst-5a41e6d6b17b2864

**Layer Samples**
If any view layers have [Sample Overrides](../../layers/override.md#^rst-edc6330aa402479f) configured,
this option specifies how to use them.

- :Use: Allow view layers to override the scene-level sample count.
- :Bounded: Allow the overrides as long as they don't exceed the scene-level sample count.
- :Ignore: Ignore the overrides.

Reference anchor: `bpy.types.CyclesRenderSettings.use_sample_subset`. ^rst-7e7840650888f106

**Sample Subset**
Only render a subset of the samples. Multiple subset renders can be combined into a full
one by running the following in the [Python Console](../../../editors/python_console.md):

[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/render_settings/sampling.rst)

A typical use case is to distribute the rendering of a single frame over multiple machines.
Say you want to render 2048 samples in total, but split this work over two machines because
doing it on one would take too long:

  - On both machines, set the *(Max) Samples* to 2048, disable *Denoise*, and enable *Sample Subset*.
  - On the first machine, set *Offset* to 0 and *Length* to 1024.
  - On the second machine, set *Offset* to 1024 and *Length* to 1024.
  - Run the 1024-sample render on each machine, then combine the results as described above to get
the equivalent of a single 2048-sample render.

Reference anchor: `bpy.types.CyclesRenderSettings.sample_offset`. ^rst-302fbd917cce1024

**Offset**
The 0-based index of the first sample in the subset.

Reference anchor: `bpy.types.CyclesRenderSettings.sample_subset_length`. ^rst-cef691cba3eea93d

**Length**
The number of samples in the subset. While this overrides *(Max) Samples* in terms of the
samples that will get rendered, it's still important to set *(Max) Samples* to the total number
of samples that will be rendered across all subsets -- otherwise, the subsets will have
incompatible noise and combining them will give a worse result.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/render_settings/sampling.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/cycles/render_settings/sampling.html)
