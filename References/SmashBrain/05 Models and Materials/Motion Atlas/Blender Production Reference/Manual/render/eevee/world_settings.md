---
title: "World Settings"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/eevee/world_settings.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/world_settings.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/world_settings.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# World Settings

Section anchor. ^rst-2df9bab9a58721d1

The world environment can emit light, ranging from a single solid color
to arbitrary textures.

In EEVEE, the world lighting contribution is stored into an internal
[Light Probe](light_probes/index.md).
This makes the lighting less precise than Cycles.

EEVEE considers the world lighting contribution as indirect lighting
whereas Cycles considers it as direct lighting.

Reference anchor: `bpy.types.WorldMistSettings`. ^rst-cdea177d44b08b2f

## Mist Pass

Section anchor. ^rst-bc1a43662c4389d7

**UI reference**
:Panel:     **World → Mist Pass**
**Note**
The mist pass must be enabled in the View Layer tab
of the [Properties Editor](../../editors/properties_editor.md)
before the settings below are available in the World tab.

Mist can greatly enhance the illusion of depth in your rendering. To create mist,
Blender generates a render layer with a depth map ranging between 0.0 and 1.0
that can be used in the Compositor to generate a mist effect.

Reference anchor: `bpy.types.WorldMistSettings.start`. ^rst-78382810489f17c7

**Start**
The distance from the camera at which the mist starts to fade in.

Reference anchor: `bpy.types.WorldMistSettings.depth`. ^rst-2f6c53e53c0219cd

**Depth**
The distance from *Start* of the mist, that it fades in over.
Objects further from the camera than *Start + Depth* are completely hidden by the mist.

Reference anchor: `bpy.types.WorldMistSettings.falloff`. ^rst-35879b281e392d8c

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

## Settings

Section anchor. ^rst-f583d6e39076fad7

**UI reference**
:Panel:     **World → Light Probe**
### Light Probe

Section anchor. ^rst-38df610bae30cca3

Reference anchor: `bpy.types.World.probe_resolution`. ^rst-658aecf8befe96e6

**Resolution**
The resolution used to store the light from the world.
This is equivalent to the resolution for light probe spheres.

**See also**
[Light Probe Sphere](light_probes/sphere.md).
### Sun

Section anchor. ^rst-ecc264d231c6b712

EEVEE can separate the light from intense light sources
(e.g. a sun from an outdoor HDRI (High Dynamic Range Imaging)) and
replace them with a sun light. This increases the quality of the lighting as the internal light probes
alone cannot reproduce this type of lighting with enough precision.

**Threshold**
If non-zero, the maximum value for world contribution that will be recorded inside the world light probe.
The excess contribution is converted to a sun light.
This reduces the light bleeding caused by very bright light sources.
A value of zero will disable this feature and all lighting will be stored inside the internal light probes.

**Angle**
Angular diameter of the extracted sun light as seen from the Earth.

**Use Shadow**
Enable shadow casting on the extracted sun light.

**See also**
The shadow properties control the extracted sun shadows.
They are exactly the same as for a sun light object.
[Light Properties](light_settings.md).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/world_settings.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/eevee/world_settings.html)
