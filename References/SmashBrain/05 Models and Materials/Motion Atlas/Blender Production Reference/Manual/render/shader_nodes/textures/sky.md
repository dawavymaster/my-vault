---
title: "Sky Texture Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/textures/sky.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/sky.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/sky.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeTexSky`. ^rst-3ad4b08e8b648dd0

# Sky Texture Node

Section anchor. ^rst-40a24f0414c0358d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeTexSky.webp).
> Figure option: :align: right
> Figure option: :alt: Sky Texture Node.
The *Sky Texture* node generates a procedural sky. It's typically used in combination
with the [World Output Node](../output/world.md).

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Vector**
Texture coordinate to sample texture at;
defaults to Generated texture coordinates if the socket is left unconnected.

## Properties

Section anchor. ^rst-1dd00a087c43e303

**Sky Type**
Sky model to use.

**Single Scattering**
Improved version of the 1993
[model ](https://www.scratchapixel.com/lessons/procedural-generation-virtual-worlds/simulating-sky/simulating-colors-of-the-sky.html)
by Nishita et al, accounts for single bounces in the atmosphere.
This is legacy and may be removed in a future version.
**Multiple Scattering**
Based on [this ](https://fgarlin.com/blog/spectral-sky/) work by Fernando García Liñán, it is the most
accurate model as it accounts for multiple bounces of light in the atmosphere.
**Preetham**
Based on the 1999 [paper ](https://doi.org/10.1145/311535.311545) by Preetham et al.
This is legacy and will be removed in a future version.
**Hosek/Wilkie**
Based on the 2012 [paper ](https://cgg.mff.cuni.cz/projects/SkylightModelling/) by Hosek and Wilkie.
This is legacy and will be removed in a future version.

**Note**
Single and Multiple Scattering skies are very bright by default (hence accurate).
You can lower the Exposure of the scene in **Properties → Color Management → Exposure** to fix
this.

**Sun Direction**
Sun direction vector.

**Turbidity**
Atmospheric turbidity.

  - 2: Arctic like
  - 3: clear sky
  - 6: warm/moist day
  - 10: hazy day

**Ground Albedo**
Amount of light reflected from the planet surface back into the atmosphere.

**Sun Disc**
Enable/Disable sun disc lighting.

**Sun Size**
Angular diameter of the sun disc (in degrees).

**Sun Intensity**
Multiplier for sun disc lighting.

**Sun Elevation**
Rotation of the sun from the horizon (in degrees).

**Sun Rotation**
Rotation of the sun around the zenith (in degrees).

**Altitude**
The distance from sea level to the location of the camera.
For example, if the camera is placed on a beach then a value of 0 should be used.
However, if the camera is in the cockpit of a flying airplane then a value of 10 km will be more suitable.

**Air**
Density of air molecules.
A value of 1 corresponds roughly to urban city air, while 0 is no air.

**Aerosols**
Density of aerosol particles (water droplets).
A value of 1 corresponds roughly to urban city aerosols, while 0 is no aerosols.

**Ozone**
Density of ozone molecules; useful to make the sky appear bluer.
A value of 1 corresponds roughly to urban city ozone, while 0 is no ozone.

## Outputs

Section anchor. ^rst-f2e86d6cf70777f7

**Color**
Texture color output.

## Examples

Section anchor. ^rst-73ea58710a073ee4

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_sky_example.webp).
Example of lighting with Sky Texture.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/sky.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/textures/sky.html)
