---
title: Light with props — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: tutorials/use-case-tutorials/lighting/light-with-props.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/tutorials/use-case-tutorials/lighting/light-with-props.md
license: CC-BY-4.0 prose; MIT code samples
---

# Light with props

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/tutorials/use-case-tutorials/lighting/light-with-props.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

While overall world lighting is globally controlled through the [Lighting](../../../reference/engine/classes/Lighting.md) service, games can also include in-game **light sources** like lamps, torches, spotlights, TV screens, etc.

[alt](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/lighting-with-props/Misty-Harbor-Banner.jpg)

## Starter project

The remainder of this tutorial uses the [Misty Harbor](https://www.roblox.com/games/6445909934/Misty-Harbor) project as a showcase. To follow along, open it in Studio before proceeding.

[Upstream media: Edit in Studio option from the game](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/lighting-with-props/Misty-Harbor-Edit-Place.png)

## Point lights

A [PointLight](../../../reference/engine/classes/PointLight.md) emits light **spherically** from a single point. This object is ideal for non-directional light sources like bulbs, torches, and fireballs.

Light sources like point lights need to be inserted directly into parts, meshes, or attachments. Here, a point light will be inserted into an existing model within the darkened city.

1. Find and select a **LightPole** model like the one shown below, near the central fountain.

   [alt](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/lighting-with-props/LightPole-Select-Model.jpg)

2. In the **Explorer** window, expand the model's tree and select the **LightCasing** part.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/lighting-with-props/LightPole-Select-LightCasing.png)

3. Change its **Material** property to **Neon** — this will make the part appear to glow brightly, although it will not actually emit any light.

   <GridContainer numColumns="2">
     [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/lighting-with-props/LightCasing-Material.jpg)
     [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/lighting-with-props/LightCasing-Material-Property.png)
   </GridContainer>

4. With **LightCasing** still selected, insert a new **PointLight** object.

   <GridContainer numColumns="2">
     [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/lighting-with-props/LightPole-Add-Light.jpg)
     [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/lighting-with-props/LightPole-Add-Light.png)
   </GridContainer>

5. With **PointLight** selected, customize its **Brightness** and **Color** values.

   <GridContainer numColumns="2">
     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/lighting-with-props/PointLight-Brightness.jpg)
       
Brightness = 4

     

     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/lighting-with-props/PointLight-Color.jpg)
       
Color = 255, 175, 100

     

   </GridContainer>

6. Further customize the light by adjusting its **Range** property. This value defines the radial distance of illumination from the light's position, measured in studs.

   <GridContainer numColumns="2">
     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/lighting-with-props/PointLight-Range-8.jpg)
       
Range = 8

     

     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/lighting-with-props/PointLight-Range-12.jpg)
       
Range = 12

     

   </GridContainer>

## Spot lights

A [SpotLight](../../../reference/engine/classes/SpotLight.md) emits light in the shape of a **cone**. This object is ideal for light sources like street lamps, flashlights, and headlights.

1. Select the taller arched **StreetLight** model next to the construction across the street. Currently the light is pointed out instead of down at the street.

   [alt](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/lighting-with-props/StreetLight-Select-Model.jpg)

2. Expand the model's tree to reveal the **SpotLight** object.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/lighting-with-props/StreetLight-Select-SpotLight.png)

3. With **SpotLight** selected, test out different values for its **Face** property to change which face/axis light is emitted from.

   <GridContainer numColumns="2">
     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/lighting-with-props/SpotLight-Face-Left.jpg)
       
Face = Left

     

     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/lighting-with-props/SpotLight-Face-Bottom.jpg)
       
Face = Bottom

     

   </GridContainer>

4. Adjust the **Angle** property to increase or decrease the spread of light emission. The maximum value is 180 which illuminates a full half sphere from the cone's apex.

   <GridContainer numColumns="2">
     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/lighting-with-props/SpotLight-Angle-30.jpg)
       
Angle = 30

     

     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/lighting-with-props/SpotLight-Angle-75.jpg)
       
Angle = 75

     

   </GridContainer>

5. Experiment with different **Brightness** and **Color** values, as with the point light.

## Surface lights

A [SurfaceLight](../../../reference/engine/classes/SurfaceLight.md) emits light from the entire surface/face of a part, rather than just from a single point. This object is useful for light sources like TV or computer screens, lighted billboards, and fluorescent panels.

1. Find and select the lighted **RobloxBillboard** sign on top of the café.

   [alt](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/lighting-with-props/Billboard-Select-Model.jpg)

2. Expand the model's tree to reveal the SurfaceLight object.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/lighting-with-props/Billboard-Select-SurfaceLight.png)

3. With **SurfaceLight** selected, test out different **Face** values to change which face/surface light is emitted from. Notice that light is emitted from the **entire surface**, not a point upon it.

   <GridContainer numColumns="2">
     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/lighting-with-props/SurfaceLight-Face-Bottom.jpg)
       
Face = Bottom

     

     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/lighting-with-props/SurfaceLight-Angle-60.jpg)
       
Face = Right

     

   </GridContainer>

4. Adjust the **Angle** property to increase or decrease the spread of light emission from the part's surface. An angle of 0 means that light travels directly outward from the surface while an angle of 180 means light travels outward perpendicular to the surface.

   <GridContainer numColumns="2">
     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/lighting-with-props/SurfaceLight-Angle-60.jpg)
       
Angle = 60

     

     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/lighting-with-props/SurfaceLight-Angle-0.jpg)
       
Angle = 0

     

   </GridContainer>

By using lighting props instead of just general world lighting, you open up the possibility of creating new genres and environments like cyberpunk cities, traditional light festivals, or moody detective scenes.

Related: [Subject index](../../../../Indexes/tutorials.md) · [Reference home](../../../../INDEX.md)
