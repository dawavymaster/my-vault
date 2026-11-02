---
title: Dynamic clouds — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: environment/clouds.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/environment/clouds.md
license: CC-BY-4.0 prose; MIT code samples
---

# Dynamic clouds

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/environment/clouds.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

Roblox's **dynamic clouds** are realistic clouds that drift slowly across the sky. You can adjust their appearance through the [Clouds](../reference/engine/classes/Clouds.md) object to create unique atmospheres such as stormy skies, stunning sunsets, and alien worlds. You can also customize their direction and speed through [global wind](global-wind.md).

[Upstream media: Video of wind blowing dynamic clouds across the sky](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/clouds/Showcase.mp4)


## Enable clouds

You can manage dynamic clouds in a game through the [Clouds](../reference/engine/classes/Clouds.md) object. While you can place this object anywhere for organization or replication purposes, clouds only render if you parent the object under the [Terrain](../reference/engine/classes/Terrain.md) class.

To enable dynamic clouds:

1. In the **Explorer** window, hover over **Terrain** and click the &CirclePlus; button. A contextual menu displays.
1. From the menu, insert **Clouds**.

   [Upstream media: Clouds object shown in Explorer window of Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/Terrain-Clouds.png)

1. Adjust the appearance of clouds through the new object's properties.
1. Set the clouds in motion through [global wind](global-wind.md).

## Cloud properties

From the [Clouds](../reference/engine/classes/Clouds.md) object under [Terrain](../reference/engine/classes/Terrain.md), you can adjust the appearance of clouds through the **Properties** window.

### Cover

The [Cover](../reference/engine/classes/Clouds.md) property controls how much the clouds span across the overall skyscape layer from a value of 0 (sparse cloud cover) to 1 (full cloud cover).



  

### 0.65


    [Upstream media: Clouds with Cover value of 0.65](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/clouds/Cover-A.jpg)
  

  

### 0.8


    [Upstream media: Clouds with Cover value of 0.8](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/clouds/Cover-B.jpg)
  




### Density

The [Density](../reference/engine/classes/Clouds.md) property controls the intensity of the particles that make up each cloud, mainly affecting their transparency. For example, lower values produce light, semi-translucent clouds, and higher values produce heavy, dark clouds with a stormy appearance.



  

### 0.1


    [Upstream media: Clouds with Density value of 0.05](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/clouds/Density-A.jpg)
  

  

### 0.3


    [Upstream media: Clouds with Density value of 0.4](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/clouds/Density-B.jpg)
  




### Color

The [Color](../reference/engine/classes/Clouds.md) property controls the material color of cloud particles. It's important to note that several [Lighting](../reference/engine/classes/Lighting.md) and [Atmosphere](../reference/engine/classes/Atmosphere.md) properties also influence cloud color, so if you want to simulate specific atmospheres, experiment with multiple properties until you have the effect you want.



  

### [255, 255, 255]


    [Upstream media: Clouds with Color value of [255, 255, 255]](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/clouds/Color-A.jpg)
  

  

### [75, 50, 255]


    [Upstream media: Clouds with Color value of [75, 50, 255]](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/clouds/Color-B.jpg)

Related: [Subject index](../../Indexes/environment.md) · [Reference home](../../INDEX.md)
