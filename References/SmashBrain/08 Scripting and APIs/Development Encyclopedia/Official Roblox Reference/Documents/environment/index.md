---
title: Lighting and effects — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: environment/index.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/environment/index.md
license: CC-BY-4.0 prose; MIT code samples
---

# Lighting and effects

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/environment/index.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

The [Lighting](../reference/engine/classes/Lighting.md) container services let you control and customize a game's environment such as [lighting](#global-lighting), [atmosphere](#atmospheric-effects), and [clouds](#clouds-and-skies). You can also apply [post-processing effects](#post-processing-effects) to adjust how the game appears on the screen.

## Global lighting

The [Lighting](../reference/engine/classes/Lighting.md) service contains properties that you can adjust to update the global lighting in a game, such as the [ClockTime](../reference/engine/classes/Lighting.md) and [Brightness](../reference/engine/classes/Lighting.md).





### ClockTime = 0


[Upstream media: Lighting with ClockTime of 0 (TimeOfDay of 00:00:00)](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/lighting-properties/TimeOfDay-0.jpg)




### ClockTime = 6.3


[Upstream media: Lighting with ClockTime of 6.3 (TimeOfDay of 06:18:00)](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/lighting-properties/TimeOfDay-6.3.jpg)




### Brightness = 0.5


[Upstream media: Lighting with Brightness property of 0.5](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/lighting-properties/Brightness-0.5.jpg)




### Brightness = 3.75


[Upstream media: Lighting with Brightness property of 3.75](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/lighting-properties/Brightness-3.75.jpg)







In addition to global lighting, you can create and attach [light sources](../effects/light-sources.md) to parts or attachments to simulate objects like lamps, torches, spotlights, or TV screens.



## Atmospheric effects

[Atmospheric effects](atmosphere.md) simulate realistic environments by scattering sunlight in unique ways. Using the [Atmosphere](../reference/engine/classes/Atmosphere.md) object in the [Lighting](../reference/engine/classes/Lighting.md) service, you can control air particle [density](atmosphere.md#density), simulate [haze](atmosphere.md#haze) or [glare](atmosphere.md#glare), set an atmosphere's [color](atmosphere.md#color), and more.



[Upstream media: Atmospheric effects used to render a brilliant sunset scene](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/atmosphere/Showcase.jpg)

Atmospheric effects used to render a brilliant sunset scene




## Clouds and skies

By default, the [Sky](../reference/engine/classes/Sky.md) object forms a [skybox](skybox.md) with celestial bodies such as a sun, moon, and stars. In addition, you can adjust the cloud cover, density, and color properties of the [Clouds](../reference/engine/classes/Clouds.md) object to render realistic, [dynamic clouds](clouds.md) that drift slowly across the sky through [global wind](global-wind.md).



[Upstream media: Video of wind blowing dynamic clouds across the sky](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/clouds/Showcase.mp4)


Wind blowing dynamic clouds across the sky




## Post-processing effects

**Post-processing effects** are customizable filters that allow you to quickly
enrich the visuals of your game. Using the post-processing effect objects
in the [Lighting](../reference/engine/classes/Lighting.md) service or [Camera](../reference/engine/classes/Camera.md), you can:

- Simulate a camera viewing a bright light and exaggerate its glow.
- Apply a Gaussian blur to the entirety of your game or add a blur to parts of your game that aren't in focus.
- Enhance an environment's appearance to create a specific mood through hue.
- Render a halo of light that moves with the sun.



[Upstream media: Landscape with depth-of-field effect applied, simulating distance blur](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/post-processing/DepthOfFieldEffect-With.jpg)

Landscape with depth-of-field effect applied, simulating distance blur

Related: [Subject index](../../Indexes/environment.md) · [Reference home](../../INDEX.md)
