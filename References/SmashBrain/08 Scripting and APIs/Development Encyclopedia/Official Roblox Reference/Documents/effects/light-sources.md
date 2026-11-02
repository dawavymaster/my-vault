---
title: Light sources — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: effects/light-sources.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/effects/light-sources.md
license: CC-BY-4.0 prose; MIT code samples
---

# Light sources

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/effects/light-sources.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

Local light sources simulate realistic lighting from objects such as
lamps, torches, spotlights, and TV screens. By using the different types of
light sources instead of just general global lighting through the [Lighting](../reference/engine/classes/Lighting.md)
service, you can create immersive environments such as cyberpunk cities,
traditional light festivals, and moody detective scenes.

[Upstream media: A far out view of a diner bulding in the middle of a nighttime city. The diner is utilizing several local light sources.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/light-sources/Showcase.jpg)



The [LightingStyle](../reference/engine/classes/Lighting.md) property, modifiable only in the [Properties](../studio/properties.md) window for the global [Lighting](../reference/engine/classes/Lighting.md) object, sets your game's lighting style. For more information, see [Appearance](../environment/lighting.md#appearance).





To view **light guides** that indicate the color and field of effect from light sources, such as the angle of light emission from the cone's apex of a [SpotLight](../reference/engine/classes/SpotLight.md), open [Studio Settings](../studio/setup.md#customization) and toggle on **Show Light Guides**.



## Light types

Local light sources include [PointLight](#pointlight), [SpotLight](#spotlight), and [SurfaceLight](#surfacelight). Each [shares various properties](#shared-properties) from the [Light](../reference/engine/classes/Light.md) class, including [Color](../reference/engine/classes/Light.md), [Brightness](../reference/engine/classes/Light.md), and [Shadows](../reference/engine/classes/Light.md).

### PointLight

A [PointLight](../reference/engine/classes/PointLight.md) emits light spherically from a single point. This object is ideal for **non-directional** lights like bulbs, torches, and fireballs.

To create a point light in Studio, insert a [PointLight](../reference/engine/classes/PointLight.md) into an [Attachment](../reference/engine/classes/Attachment.md) or a [BasePart](../reference/engine/classes/BasePart.md) ([Attachment](../reference/engine/classes/Attachment.md) is recommended for point‑specific light emission). Then adjust the object's [Range](../reference/engine/classes/PointLight.md) as well as [shared properties](#shared-properties) like [Brightness](../reference/engine/classes/PointLight.md) and [Color](../reference/engine/classes/PointLight.md).

#### Range

A point light's [Range](../reference/engine/classes/PointLight.md) property defines the radial distance of illumination from the light's position, measured in studs.





### 8


[Upstream media: A street lamp point light with a small range.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/light-sources/PointLight-Range-8.jpg)




### 12


[Upstream media: The same street lamp point light with a larger range.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/light-sources/PointLight-Range-12.jpg)





### SpotLight

A [SpotLight](../reference/engine/classes/SpotLight.md) emits light in the shape of a cone with a spherical base. This object is ideal for directional lights like street lamps, flashlights, and headlights.

To create a spotlight in Studio, insert a [SpotLight](../reference/engine/classes/SpotLight.md) into an [Attachment](../reference/engine/classes/Attachment.md) or a [BasePart](../reference/engine/classes/BasePart.md) and set its [Face](../reference/engine/classes/SpotLight.md) property to specify which direction light emits from. Then adjust the [Angle](../reference/engine/classes/SpotLight.md) and [Range](../reference/engine/classes/SpotLight.md), as well as [shared properties](#shared-properties) like [Brightness](../reference/engine/classes/SpotLight.md) and [Color](../reference/engine/classes/SpotLight.md).

#### Face

A spotlight's [Face](../reference/engine/classes/SpotLight.md) property determines which face/axis light emits from, as shown from the following streetlamp's glowing light part:





### Bottom


[Upstream media: A street lamp spotlight that emits light from its bottom face.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/light-sources/SpotLight-Face-Bottom.jpg)




### Left


[Upstream media: A street lamp spotlight that emits light from its left face.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/light-sources/SpotLight-Face-Left.jpg)





#### Angle

A spotlight's [Angle](../reference/engine/classes/SpotLight.md) property defines the angle of light emission from the cone's apex. The maximum value is `180` which illuminates a full half sphere from the apex.





### 30


[Upstream media: A street lamp spotlight with a 30 degree angle of emission.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/light-sources/SpotLight-Angle-30.jpg)




### 75


[Upstream media: The same street lamp spotlight with a 75 degree angle of emission.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/light-sources/SpotLight-Angle-75.jpg)





### SurfaceLight

A [SurfaceLight](../reference/engine/classes/SurfaceLight.md) emits light from the face of a [BasePart](../reference/engine/classes/BasePart.md). This object is ideal for lighting from computer screens, billboards, signs, and fluorescent panels.

To create a surface light in Studio, insert a [SurfaceLight](../reference/engine/classes/SurfaceLight.md) into a [BasePart](../reference/engine/classes/BasePart.md) and set its [Face](../reference/engine/classes/SurfaceLight.md) property to specify which surface light emits from. Then adjust the [Angle](../reference/engine/classes/SurfaceLight.md) and [Range](../reference/engine/classes/SurfaceLight.md), as well as [shared properties](#shared-properties) like [Brightness](../reference/engine/classes/SurfaceLight.md) and [Color](../reference/engine/classes/SurfaceLight.md).

#### Face

A surface light's [Face](../reference/engine/classes/SurfaceLight.md) property determines the face of the [BasePart](../reference/engine/classes/BasePart.md) from which light emanates. Notice that light emits from the entire surface, not just a point on the surface.





### Bottom


[Upstream media: A sign surface light that emits light from its bottom face.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/light-sources/SurfaceLight-Face-Bottom.jpg)




### Right


[Upstream media: A sign surface light that emits light from its right face.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/light-sources/SurfaceLight-Face-Right.jpg)





#### Angle

A surface light's [Angle](../reference/engine/classes/SurfaceLight.md) property defines the angle of light emission from the part's surface. An angle of `0` means that light travels directly outward from the surface while an angle of `180` means light travels outward perpendicular to the surface.





### 0


[Upstream media: A sign surface light with a 0 degree angle of emission.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/light-sources/SurfaceLight-Angle-0.jpg)




### 60


[Upstream media: A sign surface light with a 60 degree angle of emission.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/light-sources/SurfaceLight-Face-Right.jpg)





## Shared properties

All light sources share various properties from the [Light](../reference/engine/classes/Light.md) class, including [color](#color), [brightness](#brightness), and [shadows](#shadows).

### Color

The [Color](../reference/engine/classes/Light.md) property sets the [Color3](../reference/engine/datatypes/Color3.md) value of the emitted light.





### [255, 100, 50]


[Upstream media: A torch that emits red light.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/light-sources/Light-Color-255-100-50.jpg)




### [0, 255, 125]


[Upstream media: A torch that emits green light.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/light-sources/Light-Color-0-255-125.jpg)




### [75, 150, 255]


[Upstream media: A torch that emits blue light.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/light-sources/Light-Color-75-150-255.jpg)





### Brightness

The [Brightness](../reference/engine/classes/Light.md) property sets the light's brightness with maximum effect at the center of the light. Note that [Brightness](../reference/engine/classes/Light.md) is still limited to the light's defined range, so a higher [Brightness](../reference/engine/classes/Light.md) value doesn't light up a larger region around the light.





### 2


[Upstream media: A torch that emits low light.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/light-sources/Light-Brightness-2.jpg)




### 10


[Upstream media: A torch that emits medium light.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/light-sources/Light-Brightness-10.jpg)




### 50


[Upstream media: A torch that emits bright light.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/light-sources/Light-Brightness-50.jpg)





### Shadows

The [Shadows](../reference/engine/classes/Light.md) property projects shadows where light is blocked by an obstacle.





### Enabled


[Upstream media: A corner view of the diner with shadows enabled.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/light-sources/Light-Shadows-True.jpg)




### Disabled


[Upstream media: A corner view of the diner with shadows disabled.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/light-sources/Light-Shadows-False.jpg)

Related: [Subject index](../../Indexes/effects.md) · [Reference home](../../INDEX.md)
