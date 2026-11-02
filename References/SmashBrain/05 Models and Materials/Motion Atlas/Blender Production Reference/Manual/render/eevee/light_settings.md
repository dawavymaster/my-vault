---
title: "Light Settings (EEVEE)"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/eevee/light_settings.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/light_settings.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/light_settings.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Light Settings (EEVEE)

Section anchor. ^rst-f8b949f610d8b375

**UI reference**
:Panel:     **Properties → Object Data**
and **Shader Editor → Sidebar → Options**

Besides lighting from the background and materials with emission shaders,
lights are another way to add light into the scene.
The difference is that they are not directly visible in the rendered image,
and can be more easily managed as objects of their own type.

See [Light settings](../lights/light_object.md) for settings common to all renderers.

Reference anchor: `bpy.types.Light.shadow`. ^rst-ce38beaf29e82f27

## Shadow

Section anchor. ^rst-7f3a6432e05dead6

EEVEE uses a technique called *Virtual Shadow Mapping* along with *Shadow Map Raytracing*.
*Virtual Shadow Mapping* produces more accurate results than traditional shadow mapping by putting resolution
only where it is needed. It also includes a very efficient caching mechanism.
This technique offers better performance than ray tracing and is compatible
with any [Render Method](material_settings.md#^rst-0f2f1a57481d8afb).

**Tip**
- The error message *Shadow buffer full* means that the system cannot allocate enough shadow memory.
Increasing the [Shadow Pool Size](render_settings/performance.md#^rst-32f38aeb2d728216) or
the [Resolution Limit](light_settings.md#^rst-4a1e65c1d4805952) on some lights
can fix the issue. Otherwise, the only workaround is to disable shadow casting on some lights.
- *Shadow Map Raytracing* can be tweaked in the [Render Settings](render_settings/sampling.md#^rst-7b9e89c4c252752a).
- Turning on [Jitter](light_settings.md#^rst-16864c37271c626b) can reduce the light leaking artifacts
caused by large lights and *Shadow Map Raytracing*.

**See also: [Limitations](limitations/limitations.md#^rst-d779df3313ea1f06).**
Reference anchor: `bpy.types.Light.use_shadow_jitter`. ^rst-16864c37271c626b

**Jitter**
Enable jittered soft shadows to increase shadow precision.
Has a high performance impact as the shadow map cannot be cached and needs to be updated for each render sample.

**Note**
The effect isn't visible by default in the viewport.
See [render settings](render_settings/sampling.md#^rst-2cd941ac9a0339c8).

Reference anchor: `bpy.types.Light.shadow_jitter_overblur`. ^rst-5d91b2d2f0c5c68d

**Overblur**
Apply shadow tracing to each jittered sample to reduce under-sampling artifacts.

**Note**
Any value higher than zero will result in a blurrier shadow and is not physically correct.

Reference anchor: `bpy.types.Light.shadow_filter_radius`. ^rst-153c505a5cc68753

**Filter**
Blur shadow aliasing using PCF (Percentage Closer Filtering) with a circular kernel.
The effective world scale of the filter depends on the shadow map resolution at the shadowed pixel position.

**Note**
Any value bigger than 1px will increase the chances of light leaking artifacts.

Reference anchor: `bpy.types.Light.shadow_maximum_resolution`. ^rst-4a1e65c1d4805952

**Resolution Limit**
Minimum size of a shadow map pixel. Higher values use less memory at the cost of shadow quality.
Higher values also speed-up rendering of heavy scenes.
Each shadow is scaled depending on the shadowed pixel on screen. This can create very sharp shadows
but also requires a lot of memory if the shadowed pixel is close to the camera.
This property limits the maximum amount of detail that the shadow map can capture.

**Note**
Reducing the shadow map resolution will increase the chances of light leaking artifacts.

Reference anchor: `bpy.types.Light.use_absolute_resolution`. ^rst-59cfb04d8449c119

**Absolute Resolution Limit**
Limit the resolution at 1 unit from the light origin instead of relative to the shadowed pixel.
This makes [Resolution Limit](light_settings.md#^rst-4a1e65c1d4805952)
act as a regular shadow map pixel size.

**Hint**
With this option enabled, the following equation can be used to set the *Resolution Limit*
with a desired resolution:

$$

resolution\_limit = 2 * \sqrt{2} / resolution

$$
The $2 * \sqrt{2}$ refers to the unit cube diagonal and
$resolution$ refers to the desired resolution (e.g. 1024px).

**Note**
The setting [Absolute Resolution Limit](light_settings.md#^rst-59cfb04d8449c119)
does not exist for Sun Light.

Reference anchor: `render_eevee_light_settings_influence`. ^rst-0e3d8a8b0866a696

## Influence

Section anchor. ^rst-58eb4a88bf43ff7d

These parameters modulate the intensity of the light depending on the shader type.
These are meant for artistic control, and any value other than 1.0 breaks
PBR (Physically Based Rendering) rules.

Reference anchor: `bpy.types.Light.diffuse_factor`. ^rst-453df3fa4ee7ca23

**Diffuse**
Diffuse reflection intensity multiplier.

Reference anchor: `bpy.types.Light.specular_factor`. ^rst-dcb44bae4af686d7

**Glossy**
Glossy light intensity multiplier.

Reference anchor: `bpy.types.Light.transmission_factor`. ^rst-e810995aab1930c0

**Transmission**
Transmission light intensity multiplier.

Reference anchor: `bpy.types.Light.volume_factor`. ^rst-196f3916dd884fed

**Volume Scatter**
Volume light intensity multiplier.

Reference anchor: `bpy.types.Light.use_custom_distance`. ^rst-6689fbe0841a0de9

## Custom Distance

Section anchor. ^rst-b2a8e5cfa4f13c60

If enabled, uses [Distance](light_settings.md#^rst-0dd4897567b40d6d) as the custom attenuation distance
instead of global Light Threshold. In order to avoid long setup times, this distance is first computed
automatically based on a light threshold.
The distance is computed at the light origin and using the inverse square falloff.

Reference anchor: `bpy.types.Light.cutoff_distance`. ^rst-0dd4897567b40d6d

**Distance**
Specifies where light influence will be set to 0.

**Note**
The setting [Custom Distance](light_settings.md#^rst-6689fbe0841a0de9) does not exist for Sun Light.

**See also**
Global [Light Threshold](render_settings/sampling.md#^rst-40e5c69d152251d9).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/light_settings.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/eevee/light_settings.html)
