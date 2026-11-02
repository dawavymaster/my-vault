---
title: Customize global lighting — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: tutorials/curriculums/core/building/customize-global-lighting.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/tutorials/curriculums/core/building/customize-global-lighting.md
license: CC-BY-4.0 prose; MIT code samples
---

# Customize global lighting

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/tutorials/curriculums/core/building/customize-global-lighting.md) · [Attribution and licenses](../../../../../Attribution%20and%20licenses.md)

**Global lighting** controls the overall look and atmosphere of your game. By adjusting a few properties on the [Lighting](../../../../reference/engine/classes/Lighting.md) service, you can change the color, shadows, time of day, and atmospheric effects of a scene.

In this section, you'll update the lighting to match the [Island Jump - Final](https://www.roblox.com/games/14238807008/Island-Jump-Completed-Sample) sample.



Lighting is mostly configured through property values, making it a great fit for Assistant. After applying the prompt, spend some time in the viewport adjusting **Ambient**, **ClockTime**, and **Density** until the scene looks the way you want. For an overview of every lighting object Studio offers, see [Lighting and effects](../../../../environment/index.md).



## Set lighting properties

The [Lighting](../../../../reference/engine/classes/Lighting.md) service controls how light behaves in your game. The sample game adjusts properties such as ambient color, lighting technology, shadow settings, and sun position to create a cooler ocean palette, sharper shadows, and stronger directional lighting.





### Build with Assistant



```text title="Customize global lighting"
On the Lighting service, set the following properties:
- Ambient: Color3.fromRGB(16, 16, 16)
- ColorShift_Top: Color3.fromRGB(196, 222, 255)
- OutdoorAmbient: Color3.fromRGB(134, 158, 190)
- ShadowSoftness: 0
- LightingStyle: Realistic
- ClockTime: 9
- GeographicLatitude: 78
```

After it runs, the world picks up a cooler blue-grey tone, shadows get hard edges, and the sun shifts to mid-morning over to the right of your sea stacks.






### Build it Yourself



In the **Properties** window of **Lighting**:

1. **Tint the ambient and reflective light.** [Lighting.Ambient](../../../../reference/engine/classes/Lighting.md) colors light in shaded areas (like the inside of your tunnel), [Lighting.OutdoorAmbient](../../../../reference/engine/classes/Lighting.md) colors light where the sky is visible, and [Lighting.ColorShift_Top](../../../../reference/engine/classes/Lighting.md) tints surfaces facing the sun. Together they pull the whole world toward a cool blue-grey ocean tone.

   1. Set **Ambient** to `16, 16, 16`.
   2. Set **ColorShift_Top** to `196, 222, 255`.
   3. Set **OutdoorAmbient** to `134, 158, 190`.

   <div><b>A comparison between the sample Island Jump game's default and custom ambient lighting</b></div>
   <GridContainer numColumns="2">
     

       [Upstream media: The sample Island Jump game with default ambient lighting visuals.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/core-building-and-scripting/Default-Color.jpg)
       
Default Properties

     

     

       [Upstream media: The sample Island Jump game with custom ambient lighting visuals.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/core-building-and-scripting/Custom-Color.jpg)
       
Custom Properties

     

   </GridContainer>

2. **Switch to realistic lighting.** Studio defaults to [Soft](../../../../reference/engine/enums/LightingStyle.md), which produces a flatter look. Set **LightingStyle** to [Realistic](../../../../reference/engine/enums/LightingStyle.md) so local light sources cast precise shadows and illumination. Your flare will start dropping a real shadow on the platform beneath it.

   <GridContainer numColumns="2">
     

       [Upstream media: The sample Island Jump game with Soft lighting style.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/core-building-and-scripting/LightingStyle-Soft.jpg)
       
[Soft](../../../../reference/engine/enums/LightingStyle.md)

     

     

       [Upstream media: The sample Island Jump game with Realistic lighting produces more prominent lighting from the flare.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/core-building-and-scripting/LightingStyle-Realistic.jpg)
       
[Realistic](../../../../reference/engine/enums/LightingStyle.md)

     

   </GridContainer>

3. **Harden shadows.** Set **ShadowSoftness** to `0` to give shadows crisp edges. This makes the moment players step from outside into the tunnel feel more dramatic.

   <GridContainer numColumns="2">
     

       [Upstream media: The sample Island Jump game with default shadow visuals that produce fuzzy shadows.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/core-building-and-scripting/Default-Shadows.jpg)
       
Default Shadows

     

     

       [Upstream media: The sample Island Jump game with custom shadow visuals that produce sharp shadows.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/core-building-and-scripting/Custom-Shadows.jpg)
       
Custom Shadows

     

   </GridContainer>

4. **Move the sun.** [ClockTime](../../../../reference/engine/classes/Lighting.md) is the time of day on a 0-24 hour scale, and [GeographicLatitude](../../../../reference/engine/classes/Lighting.md) rotates the world to position the sun at a different angle. The values below drop the sun toward the right of the sea stacks for longer, more directional shadows.

   1. Set **ClockTime** to `9`.
   2. Set **GeographicLatitude** to `78`.

   

   **ClockTime** and **TimeOfDay** are linked. Changing one updates the other, so you only need to set one.
   


   <GridContainer numColumns="2">
     

       [Upstream media: The sample Island Jump game with the default sun position high in the sky.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/core-building-and-scripting/Default-SunPosition.jpg)
       
Default sun position

     

     

       [Upstream media: The sample Island Jump game with a custom sun position approaching the horizon.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/core-building-and-scripting/Custom-SunPosition.jpg)
       
Custom sun position

     

   </GridContainer>






For an overview of the rest of the [Lighting](../../../../reference/engine/classes/Lighting.md) properties, see [Global lighting](../../../../environment/lighting.md).

## Atmosphere properties

The [Atmosphere](../../../../reference/engine/classes/Atmosphere.md) object is a child of the [Lighting](../../../../reference/engine/classes/Lighting.md) service. It adds depth by simulating particles in the air and blending distant scenery into the sky. The two most important properties are `Density`, which controls the thickness of the atmosphere, and `Offset`, which controls where that blending begins.





### Build with Assistant



```text title="Thicken the atmosphere"
On the Atmosphere object inside the Lighting service, set:
- Density: 0.375
- Offset: 0.17
```





### Build it Yourself



1. In the **Explorer**, expand the **Lighting** service and select its child **Atmosphere** object. In the **Properties** window:

    1. Set **Density** to `0.375` to thicken the air. This obscures the edge of your water terrain, so players don't see where the world ends.

      <GridContainer numColumns="2">
        

          [Upstream media: The sample Island Jump game with the default air particle density that produces a clear background.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/core-building-and-scripting/Custom-SunPosition.jpg)
          
Default air particle density

        

        

          [Upstream media: The sample Island Jump game with custom air particle density that produces a hazy background.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/core-building-and-scripting/Custom-AirParticleDensity.jpg)
          
Custom air particle density

        

      </GridContainer>

    1. Set **Offset** to `0.17`. Lower offset values blend distant objects into the sky, which is good for endless-feeling worlds. Higher values keep a clear silhouette. This middle value keeps the mountains you'll add next chapter visible while still giving you a hint of distant fog.

      <GridContainer numColumns="2">
        

          [Upstream media: The sample Island Jump game with default Offset values that keep the background visible.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/core-building-and-scripting/Custom-AirParticleDensity.jpg)
          
Default [Atmosphere.Offset](../../../../reference/engine/classes/Atmosphere.md)

        

        

          [Upstream media: The sample Island Jump game with custom Offset values that hide the edges of the background.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/core-building-and-scripting/Custom-Offset.jpg)
          
Custom [Atmosphere.Offset](../../../../reference/engine/classes/Atmosphere.md)

        

      </GridContainer>






For more information about Atmosphere, see [Atmospheric Effects](../../../../environment/atmosphere.md).

Now that you've configured the game's lighting, the next section shows you how to replace the greybox layout with polished assets.



  

### Pre-Customization


    [Upstream media: The sample Island Jump game](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/core-building-and-scripting/Lighting-Pre-Customization.jpg)
  

  

### Customized Visual Effects


    [Upstream media: The sample Island Jump game](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/core-building-and-scripting/Lighting-Post-Customization.jpg)

Related: [Subject index](../../../../../Indexes/tutorials.md) · [Reference home](../../../../../INDEX.md)
