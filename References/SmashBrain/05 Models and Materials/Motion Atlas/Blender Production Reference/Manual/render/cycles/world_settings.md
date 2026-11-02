---
title: "World Settings"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/cycles/world_settings.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/world_settings.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/world_settings.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.CyclesWorldSettings`. ^rst-117141b77305e2dc

Reference anchor: `bpy.types.WorldLighting`. ^rst-5401df446a48be93

# World Settings

Section anchor. ^rst-a8f1a6495508b700

## Mist Pass

Section anchor. ^rst-615de921cf67292d

**UI reference**
:Panel:     **World → Mist Pass**
**Note**
The mist pass must be enabled in the View Layer tab
of the [Properties Editor](../../editors/properties_editor.md)
before the settings below are available in the World tab.

Mist can greatly enhance the illusion of depth in your rendering. To create mist,
Blender generates a render layer with a depth map ranging between 0.0 and 1.0
that can be used in the Compositor to generate a mist effect.

**Start**
The distance from the camera at which the mist starts to fade in.

**Depth**
The distance from *Start* of the mist, that it fades in over.
Objects further from the camera than *Start + Depth* are completely hidden by the mist.

**Falloff**
The curve function that controls the rate of change of the mist's strength further and further into the distance.

**:Quadratic:**
Uses the same calculation as light falloff ($1\over{x^2}$) and provides the smoothest
transition from transparent (0.0) to opaque (1.0).
- :Linear: Has a steeper start than quadratic ($1\over{x}$).
**:Inverse Quadratic:**
Has the steepest start ($1\over{\sqrt{x}}$) and approaches 1.0 faster than the other two functions.

**Tip**
A visualization can be activated in the **Camera → Viewport Display** panel.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_cycles_world-settings_mist-example1-BI.jpg).
Mist example
([blend-file ](https://archive.blender.org/wiki/2015/index.php/File:25-Manual-World-Mist-Example1.blend)).

Reference anchor: `bpy.types.CyclesVisibilitySettings.camera`. ^rst-897167eee245876a

## Ray Visibility

Section anchor. ^rst-b6cff06f604a01db

**UI reference**
:Panel:     **World → Ray Visibility**
As with other objects,
*Ray Visibility* allows you to control which other shaders can "see" the environment.

### Tricks

Section anchor. ^rst-261163ca046ca697

Sometimes it may be useful to have a different background that is directly visible versus one
that is indirectly lighting the objects. A simple solution to this is to add a Mix node,
with the *Blend Factor* set to *Is Camera Ray*. The first input color is then the indirect color,
and the second the directly visible color. This is useful when using a high-res image for
the background and a low-res image for the actual lighting.

Similarly, adding the *Is Camera* and *Is Glossy* rays will mean that the high-res image
will also be visible in reflections.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_cycles_world-settings_tricks.png).
Nodes for the trick above.

Reference anchor: `render-cycles-integrator-world-settings`. ^rst-7e478bf13c37d0de

## Settings

Section anchor. ^rst-ed87b514ee30b8cc

**UI reference**
:Panel:     **World → Settings**
### Surface

Section anchor. ^rst-94f96e1f6dd6c489

Reference anchor: `bpy.types.CyclesWorldSettings.sampling_method`. ^rst-b5cc41ee9116f5a7

**Sampling**
Controls the sampling method for the world material. Selecting Auto or Manual enables
*Multiple Importance Sampling* while None disables it. *Multiple Importance Sampling*
is a method to sample the background texture such that lighter parts are favored,
creating an importance map. It will produce less noise in the render in trade of artifacts ([Fireflies](../../glossary/index.md#^rst-cc7bc1694e6022e8)).
Enable this when using an image texture with small area lights (like the sun),
otherwise noise can take a long time to converge.

Below is a comparison between *Multiple Importance Sample* off and on.
Both images are rendered for 25 seconds (Off: 1,500 samples, On: 1,000 samples).

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_cycles_world-settings_mis-off.jpg).
Multiple Importance Sample off.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_cycles_world-settings_mis-on.jpg).
Multiple Importance Sample on.

Reference anchor: `bpy.types.CyclesWorldSettings.sample_map_resolution`. ^rst-7ab289bf83b37c80

**Map Resolution**
Sets the resolution of the importance map.
A higher resolution will better detect small features in the map and give more accurate sampling
but conversely will take up more memory and render slightly slower.
Higher values also may produce less noise when using high-res images.

Reference anchor: `bpy.types.CyclesWorldSettings.max_bounces`. ^rst-d633b42f01fb976e

**Max Bounces**
Maximal number of bounces the background light will contribute to the render.

**See also**
See [Reducing Noise](optimizations/reducing_noise.md)
for more information on how to reduce noise.

Reference anchor: `bpy.types.CyclesWorldSettings.is_caustics_light`. ^rst-0115f9e4cb44ebd4

**Shadow Caustics**
Mark the World Shader as a refractive caustic caster. This setting can be used in conjunction with the
[Cast and Receive caustics object settings](object_settings/object_data.md#^rst-81ba1c4afe4d65c2)
to selectively speed up refractive caustic rendering of select objects.

Reference anchor: `bpy.types.CyclesWorldSettings.use_shadows`. ^rst-deba33af0295f4b2

**Cast Shadow**
Allows the world background to cast shadows in the scene.

When enabled, objects can block light coming from the world environment.
Disabling this prevents the world from contributing shadowing, which can be useful
for artistic control or reducing overly dark indirect lighting.

### Volume

Section anchor. ^rst-fe6d053aee87a576

Reference anchor: `bpy.types.CyclesWorldSettings.volume_sampling`. ^rst-ea0d3c8349cfd962

**Sampling Method**
**:Distance:**
For dense volumes lit from far away *Distance* sampling is more efficient in most cases.
Usually this shouldn't be used for World volumes.
**:Equiangular:**
If you have got a light inside or near the volume then *equiangular* sampling is better.
**:Multiple Importance:**
If you have a combination of both, then the multiple importance sampling will be better.

Reference anchor: `bpy.types.CyclesWorldSettings.volume_interpolation`. ^rst-a386ae7d9f9d1a2f

**Interpolation**
Interpolation method to use for the volume.

- :Linear: Simple interpolation which gives good results for thin volumes.
- :Cubic: Smoothed high-quality interpolation needed for more dense volumes, but slower.

Reference anchor: `bpy.types.CyclesWorldSettings.volume_step_size`. ^rst-4dfc05cdaeb56a99

**Step Size **Biased****
Distance between volume shader samples for world volume shaders.
Only enabled when **Render → Volumes → Biased** is enabled.
See [Volume Render Settings](render_settings/volumes.md) for more information.

### Light Group

Section anchor. ^rst-5dea956ac12fb124

Reference anchor: `bpy.types.World.lightgroup`. ^rst-732bf19e66a6876b

**Light Group **Cycles only****
Select the [Light Group](../layers/passes.md#^rst-13308798add2079d) to add the
current *World Surface Shader* too.

**Add Light Group**
If the name input into the *Light Group* field does not align with an existing
Light Group, then pressing this button will create a *Light Group* with that name
and assign this *World Shader* to it.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/world_settings.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/cycles/world_settings.html)
