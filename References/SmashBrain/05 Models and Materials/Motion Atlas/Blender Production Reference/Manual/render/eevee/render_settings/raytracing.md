---
title: "Raytracing"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/eevee/render_settings/raytracing.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/render_settings/raytracing.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/render_settings/raytracing.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.RaytraceEEVEE`. ^rst-bbdf1219803f5533

Reference anchor: `bpy.types.SceneEEVEE.use_raytracing`. ^rst-567249c4885f9179

# Raytracing

Section anchor. ^rst-2474e1ca85a9170c

**UI reference**
:Panel:     **Render → Raytracing**
The ray-tracing pipeline goal is to increase the accuracy of surface indirect lighting.
This is done by generating ray from each BSDF (Bidirectional Scattering Distribution Function)
and finding their intersection with the scene individually.

When disabled, it is replaced by a faster pipeline that uses pre-filtered light-probes.
This fallback mode offers a more visually stable and optimized alternative when visual
fidelity is not the primary goal.

**See also**
[Limitations](../limitations/limitations.md#^rst-dddbb13fa7126092).
**Method**
Determine the tracing method used to find scene-ray intersections and indirect lighting.

**:Light Probe:**
Use light-probe spheres and planes to find scene intersection.
This option has the lowest tracing cost but relies on manually placed light-probes.
**:Screen-Trace:**
Trace ray against the screen depth buffer. Fallback to light-probes if ray exits the view.

**Resolution**
Resolution at which the ray-tracing is performed.
Lower options will be faster and use less memory but will produce blurrier results.

## Screen Tracing

Section anchor. ^rst-62ad5e0c14dc4f7b

These settings control the behavior of screen space ray tracing.
They are only available when *Screen-Trace* is the active tracing *Method*.

Reference anchor: `bpy.types.RaytraceEEVEE.screen_trace_quality`. ^rst-bd62f9420add9495

**Precision**
Controls the precision of screen space ray tracing.

Higher values improve intersection accuracy and reduce artifacts,
but decrease the maximum tracing distance and increase the
performance cost.

Reference anchor: `bpy.types.RaytraceEEVEE.screen_trace_thickness`. ^rst-2804f245106ce691

**Thickness**
Controls how much thickness is assumed for surfaces represented by
the depth buffer during ray tracing.

Higher values can reduce missed intersections, but may stretch
reflections and increase flickering. Lower values provide more
accurate intersections but may cause rays to miss thin surfaces.

Reference anchor: `bpy.types.RaytraceEEVEE.use_backface_hit`. ^rst-9b1661fc9a0f2173

Reference anchor: `bpy.types.RaytraceEEVEE.backface_radiance_scale`. ^rst-be8cf35218e60c90

**Backface**
Controls how rays that intersect the back side of visible geometry
are handled.

When enabled, backface intersections are treated as valid hits
instead of misses. This can reduce light leaking when using
screen-space global illumination.

**Radiance Scale**
Controls how much of the front-face lighting is reused to
approximate indirect lighting on backface hits.

Lower values reduce the contribution from backface hits, while
higher values increase their influence.

Reference anchor: `bpy.types.RaytraceEEVEE.use_denoise`. ^rst-3cd93815aaeabd8a

## Denoising

Section anchor. ^rst-c779c09ce31405a4

Denoising can be enabled to reduce the amount of noise from the raw ray-traced output.
This can help image stability but will also over-blur the final ray-traced output.

**Spatial Reuse**
Reuse the rays from neighbor pixels.
Can introduce some light leaks across surfaces.

**Temporal Accumulation**
Accumulate samples by re-projecting the last ray tracing results.
This removes [Fireflies](../../../glossary/index.md#^rst-cc7bc1694e6022e8) but also introduces color bias.
Useful for viewport temporal stability or making renders converge faster.

**Bilateral Filter**
Blur the resolved ray-traced output using a bilateral filter.

Reference anchor: `bpy.types.SceneEEVEE.fast_gi`. ^rst-77586a3713cce16e

Reference anchor: `bpy.types.SceneEEVEE.use_fast_gi`. ^rst-9ac7ce737c4ac571

## Fast GI Approximation

Section anchor. ^rst-452d664702199ef7

Fast GI Approximation is a fallback to the ray-tracing pipeline for
BSDF (Bidirectional Scattering Distribution Function) with high roughness.
It produces a less noisy output and captures bounce lighting more efficiently than individually traced rays.

This is currently implemented as a screen space effect and will inherit all associated
[limitations](../limitations/limitations.md#^rst-6de93e2530e970de).

Reference anchor: `bpy.types.RaytraceEEVEE.trace_max_roughness`. ^rst-d65a147659cfbc72

**Threshold**
Maximum roughness a BSDF (Bidirectional Scattering Distribution Function) can have to use ray-tracing.
BSDFs with higher roughness will progressively use the *Fast GI Approximation*.
A value of 1 will raytrace every surfaces and disable the Fast GI.

**Method**
Determine the method used to compute the fast GI approximation.

**:Ambient Occlusion:**
Use scene intersections to shadow the distant lighting from light-probes.
This is the fastest option.
**:Global Illumination:**
Compute global illumination taking into account light bouncing off surrounding objects.

**Resolution**
Resolution at which the fast GI is computed.
Lower options will be faster and use less memory but will produce blurrier results.

**Rays**
Number of GI rays per pixel at the specified *Resolution*.
Higher values will reduce noise.

**Steps**
Number of screen samples per GI ray.
Higher values will reduce the noise amount and increase the quality.

**Tip**
With a higher step count, there is less chance to miss other surfaces that could reflect or block the light.
This means that the Fast GI *Thickness* parameters can be tweaked to lower values without losing too much light
bounce energy.

**Precision**
Higher values increase the precision of the scene intersections with the GI rays.
Increased precision also increases performance cost.

**Distance**
If non-zero, the maximum distance at which other surfaces will contribute to the fast GI approximation.

**Thickness Near**
Geometric thickness of the surfaces when computing fast GI and ambient occlusion.
Reduces light leaking and missing contact occlusion.
The effectiveness decreases proportionally to the distance from the shading point,
following the inverse square law.

**Far**
Angular thickness of the surfaces when computing fast GI and ambient occlusion.
Reduces energy loss and missing occlusion of far geometry.
Higher values will make the very thin objects block or reflect too much light.

**Bias**
Bias the shading normal to reduce self intersection artifacts.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/render_settings/raytracing.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/eevee/render_settings/raytracing.html)
