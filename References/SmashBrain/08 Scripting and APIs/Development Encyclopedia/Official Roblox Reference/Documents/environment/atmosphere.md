---
title: Atmospheric effects — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: environment/atmosphere.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/environment/atmosphere.md
license: CC-BY-4.0 prose; MIT code samples
---

# Atmospheric effects

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/environment/atmosphere.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

**Atmospheric effects** simulate realistic environments by scattering sunlight
in unique ways based on properties that control air particles. Using the [Atmosphere](../reference/engine/classes/Atmosphere.md) object, you can:

- Control particle density.
- Create a silhouette or blend distant objects with an offset.
- Simulate a haze or glare.
- Set an atmosphere's color or decay.

[Upstream media: Atmospheric effects used to render a brilliant sunset scene](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/atmosphere/Sahara-Sunset.jpg)

## Atmosphere properties

Every property of the [Atmosphere](../reference/engine/classes/Atmosphere.md) object inside the [Lighting](../reference/engine/classes/Lighting.md) service works together to support the overall vision, themes, and mood of your game.

[Upstream media: Atmosphere object shown in Explorer window of Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/Lighting-Atmosphere.png)

### Density

The [Density](../reference/engine/classes/Atmosphere.md) property controls how many particles exist in the air of your game; the higher the density, the more particles, which obstruct a player's view of objects and terrain.



  

### 0


    [Upstream media: Atmosphere with Density value of 0](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/atmosphere/Density-A.jpg)
  

  

### 0.35


    [Upstream media: Atmosphere with Density value of 0.35](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/atmosphere/Density-B.jpg)
  






Density only **directly** affects objects and terrain; however, since you view a [skybox](skybox.md) through those objects and terrain, the visibility of a skybox is also affected.



### Offset

The [Offset](../reference/engine/classes/Atmosphere.md) property controls how light transmits between the camera and the sky background. When you increase this value, it creates a horizon silhouette; when you decrease this value, it blends distant objects into the sky for a seemingly endless and seamless open world.



  

### 0


    [Upstream media: Atmosphere with Offset value of 0](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/atmosphere/Offset-A.jpg)
  

  

### 1


    [Upstream media: Atmosphere with Offset value of 1](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/atmosphere/Offset-B.jpg)
  






Carefully balance the [Offset](../reference/engine/classes/Atmosphere.md) property with the [Density](../reference/engine/classes/Atmosphere.md) property. A low offset value may cause the [skybox](skybox.md) to be seen through objects and terrain, and a high offset value may cause distant objects and terrain to have too much detail for your desired lighting effect.



### Haze

The [Haze](../reference/engine/classes/Atmosphere.md) property controls the haziness of the atmosphere to create a visible effect both above the horizon and far into the distance from the camera. To create environmental moods, like a smoky tint for a polluted alien planet or a foggy blue tint for a somber game, combine this property with the [Color](#color) property.



  

### 1


    [Upstream media: Atmosphere with Haze value of 1](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/atmosphere/Haze-A.jpg)
  

  

### 2.8


    [Upstream media: Atmosphere with Haze value of 2.8](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/atmosphere/Haze-B.jpg)
  




### Color

The [Color](../reference/engine/classes/Atmosphere.md)
property sets the hue of the atmosphere for subtle environmental moods
and themes. To expand this property's visible effect, combine it with a high
[Haze](#haze) property value.



  

### [255, 255, 255]


    [Upstream media: Atmosphere with Color value of [255, 255, 255]](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/atmosphere/Color-A.jpg)
  

  

### [255, 200, 255]


    [Upstream media: Atmosphere with Color value of [255, 200, 255]](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/atmosphere/Color-B.jpg)
  




### Glare

The [Glare](../reference/engine/classes/Atmosphere.md)
property sets an atmospheric glare around the sun. A high value results in an
increased effect of sunlight cast onto the sky and game. To see this property's visible effect, you **must** combine a glare with a
[Haze](#haze) value higher than 0.



  

### 0


    [Upstream media: Atmosphere with Glare value of 0](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/atmosphere/Glare-A.jpg)
  

  

### 1


    [Upstream media: Atmosphere with Glare value of 1](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/atmosphere/Glare-B.jpg)
  




### Decay

The [Decay](../reference/engine/classes/Atmosphere.md)
property sets the hue of the atmosphere away from the sun, gradually falling off
from [Color](#color) toward this value. To see this property's visible effect, you **must** combine a glare with [Haze](#haze) and [Glare](#glare) values higher than 0.



  

### [255, 255, 255]


    [Upstream media: Atmosphere with Decay value of [255, 255, 255]](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/atmosphere/Decay-A.jpg)
  

  

### [255, 90, 80]


    [Upstream media: Atmosphere with Decay value of [255, 90, 80]](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/atmosphere/Decay-B.jpg)

Related: [Subject index](../../Indexes/environment.md) · [Reference home](../../INDEX.md)
