---
title: Enhance outdoor environments with realistic lighting — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: tutorials/use-case-tutorials/lighting/enhance-outdoor-environments.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/tutorials/use-case-tutorials/lighting/enhance-outdoor-environments.md
license: CC-BY-4.0 prose; MIT code samples
---

# Enhance outdoor environments with realistic lighting

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/tutorials/use-case-tutorials/lighting/enhance-outdoor-environments.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

[Realistic](../../../reference/engine/enums/LightingStyle.md) lighting is the most advanced and powerful [LightingStyle](../../../reference/engine/classes/Lighting.md) you can use for rendering the 3D environment within your games. It offers pixel perfect light emission, detailed shadows, and specular highlights that mimic real-world lighting for both indoor and outdoor spaces.

Using the [Lighting Outdoors - Start](https://www.roblox.com/games/17835285085/Lighting-Outdoors-Start) `.rbxl` file as a starting place and [Lighting Outdoors - Complete](https://www.roblox.com/games/17835194683/Lighting-Outdoors-Complete) as a reference, this tutorial shows you how to utilize realistic lighting with strategic global and local light source configurations to produce realistic, immersive outdoor lighting behavior for an evening campfire scene, including guidance on:

- Ensuring metallic surfaces produce accurate reflections as light sources continuously shift in the environment, such as dynamic movement from the roaring campfire.
- Moving the sun to a new position that's realistic for the real world's time of day.
- Customizing the atmosphere's layered hues, density, and haze.
- Configuring point source local lighting to impact how it interacts with the overall environment.

If at any point you become stuck in the process, you can use **Lighting Outdoors - Complete** as a reference to compare your progress.

<GridContainer numColumns="2">
  

    [Upstream media: The starting outdoor environment you can use to complete this tutorial.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/enhancing-outdoor-environments/Intro-Before.png)
    
Lighting Outdoors - Start

  

  

    [Upstream media: The complete outdoor environment with global and local lighting you will create by the end of this tutorial.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/enhancing-outdoor-environments/Intro-After.png)
    
Lighting Outdoors - Complete

  

</GridContainer>

## Configure global lighting

Global lighting is the luminescence from either the sun or moon in a game. By adjusting a couple of key default properties in the [Lighting](../../../reference/engine/classes/Lighting.md) service, you can dramatically change how that light appears to players, as well as how it interacts with any other object you place in the game.

### Enable realistic lighting

The [LightingStyle](../../../reference/engine/classes/Lighting.md) property determines the behavior of both global and local lighting in your game. Studio begins every game with [Soft](../../../reference/engine/enums/LightingStyle.md) lighting which renders a flatter look with softer lights and shadows. However, to enhance the environment and equip your local light sources to also produce precise shadows and illumination, such as the light from the campfire, you must enable [Realistic](../../../reference/engine/enums/LightingStyle.md) lighting.

To demonstrate this concept, see the following two images of the same campfire with different lighting styles. The local lighting from the campfire with [Soft](../../../reference/engine/enums/LightingStyle.md) lighting doesn't produce shadows in the same way that the global lighting from the sun does, making this area of the environment unevenly lit with unrealistic shadows. By contrast, the local lighting from the campfire with [Realistic](../../../reference/engine/enums/LightingStyle.md) lighting interacts with the kindling, rocks, and brush around the environment, producing crisp and realistic shadows for evening time.

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/enhancing-outdoor-environments/LightingStyle-Soft.jpg)
    
[Soft](../../../reference/engine/enums/LightingStyle.md) lighting style

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/enhancing-outdoor-environments/LightingStyle-Realistic.jpg)
    
[Realistic](../../../reference/engine/enums/LightingStyle.md) lighting style

  

</GridContainer>

To enable realistic lighting:

1. In the **Explorer** window, select **Lighting**.
1. In the **Properties** window, click the **LightingStyle** dropdown, then select **Realistic**.

### Elevate metal reflections

By default, all materials use physically-based rendering (PBR) textures that allow you to display realistic surfaces in various lighting scenarios by using multiple image files on a single object. This means that when you use Studio's built-in materials, the metalness and roughness of a particular surface is already defined for you, and the objects with those materials naturally react more accurately to the lighting in your environment with realistic reflections. You can enhance this effect by setting the [Lighting.EnvironmentDiffuseScale](../../../reference/engine/classes/Lighting.md) and [Lighting.EnvironmentSpecularScale](../../../reference/engine/classes/Lighting.md) properties to `1` to truly take advantage of metal reflections from [LightingStyle.Realistic](../../../reference/engine/enums/LightingStyle.md) lighting.

This step is important because it ensures that any PBR textures in your game, including those from [MaterialVariants](../../../reference/engine/classes/MaterialVariant.md) or [SurfaceAppearance](../../../reference/engine/classes/SurfaceAppearance.md) objects, look their best and reflect their surroundings better. For example, examine the following two images of the same pan and utensils near the campfire with different [Lighting.EnvironmentDiffuseScale](../../../reference/engine/classes/Lighting.md) and [Lighting.EnvironmentSpecularScale](../../../reference/engine/classes/Lighting.md) property values. When you adjust these values, the metal becomes more apparent and reflects the lighting from both the global and local light sources significantly more than before.

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/enhancing-outdoor-environments/EnvironmentScale-0.jpg)
    
[Lighting.EnvironmentDiffuseScale](../../../reference/engine/classes/Lighting.md) and [Lighting.EnvironmentSpecularScale](../../../reference/engine/classes/Lighting.md) = `0`

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/enhancing-outdoor-environments/EnvironmentScale-1.jpg)
    
[Lighting.EnvironmentDiffuseScale](../../../reference/engine/classes/Lighting.md) and [Lighting.EnvironmentSpecularScale](../../../reference/engine/classes/Lighting.md) = `1`

  

</GridContainer>

To elevate metal reflections:

1. In the **Explorer** window, select **Lighting**.
1. In the **Properties** window, set **EnvironmentalDiffuseScale** and **EnvironmentSpecularScale** to `1`. The metal in the game becomes more reflective.

### Change the time of day

Now that your game is using the [LightingStyle.Realistic](../../../reference/engine/enums/LightingStyle.md) lighting style and materials are reacting realistically to the light sources in your game, it's time to move the sun to a different position according to where it would be in the real world for the time of day. The sun's default position is high in the sky, emulating around midday in the real world, so it's best to move it nearer to the skyline, right above the mountains. This step also allows the light to move down the path onto the campfire and achieve a nice golden sun.

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/enhancing-outdoor-environments/Default-Sun-Position.png)
    
The default sun is high in the sky. While this placement is great if the campfire was happening around noon, it's not realistic for the evening.

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/enhancing-outdoor-environments/New-Sun-Position.png)
    
The new sun position is much more appropriate for the time of day right before sunset.

  

</GridContainer>

To change the time of day:

1. In the **Explorer** window, select **Lighting**.
1. In the **Properties** window, set **ClockTime** to `17`. The sun moves to the approximate position it would be in at 5pm.

### Adjust the color of ambient light

There are two [Lighting](../../../reference/engine/classes/Lighting.md) properties that control the color of ambient lighting:

- [Lighting.OutdoorAmbient](../../../reference/engine/classes/Lighting.md) controls ambient lighting where the sky is visible.
- [Lighting.Ambient](../../../reference/engine/classes/Lighting.md) controls ambient lighting within spaces where anything blocks the sky, such as indoor spaces or under tree cover.

By default, these properties are set to produce gray ambient lighting, but to compliment the evening sky, you must adjust these values to add a realistic hue and brightness in darker spaces of the game for evening time. For example, an evening sky has a lot more purple than gray, so picking a purple hue for ambient lighting creates a realistic environment.

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/enhancing-outdoor-environments/Ambient-Default.png)
    
[Lighting.OutdoorAmbient](../../../reference/engine/classes/Lighting.md) and [Lighting.Ambient](../../../reference/engine/classes/Lighting.md) = `70, 70, 70`

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/enhancing-outdoor-environments/Ambient-New.png)
    
[Lighting.OutdoorAmbient](../../../reference/engine/classes/Lighting.md) and [Lighting.Ambient](../../../reference/engine/classes/Lighting.md) = `156, 136, 176`

  

</GridContainer>

To adjust the color of ambient lighting:

1. In the **Explorer** window, select **Lighting**.
1. In the **Properties** window, set **Outdoor Ambient** and **Ambient** to `156, 136, 176`. The ambient lighting changes to a light purple hue.

### Choose a skybox

A skybox is a cube made up of six individual images that create a game's sky, including what's above and below the horizon. Skyboxes can have a major impact on the look and feel of what's in your environment, so it's important to carefully consider how you can choose a skybox that enhances your game's visual quality. For example:

- A skybox's lower hemisphere should be similar to the color of your general terrain. This ensures the lower hemisphere closely relates to the ground surface, and that the colors that reflect off of objects will roughly match the skybox.
- A skybox's lower hemisphere should be darker than the upper hemisphere because a darker lower hemisphere replicates the natural occlusion of light from below the ground, making your lighting more immersive.
- A skybox doesn't require clouds, because you can easily add in [dynamic clouds](../../../environment/clouds.md) to achieve the same effect and supplement your skybox.

To illustrate these concepts, examine the following two images to see how the same chrome sphere reflects two different skyboxes. The first skybox has the same level of brightness for both the upper and lower hemispheres, so it doesn't seem like the sphere is reflecting the world around it well. By contrast, the second skybox has a darker lower hemisphere from its upper hemisphere, achieving a more natural look. For information on how to create and customize skyboxes, see [Skyboxes](../../../environment/skybox.md).

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/enhancing-outdoor-environments/Bad-Skybox.png)
  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/enhancing-outdoor-environments/Good-Skybox.png)
  

</GridContainer>

### Atmospheric effects

The [Lighting](../../../reference/engine/classes/Lighting.md) service has a child [Atmosphere](../../../reference/engine/classes/Atmosphere.md) object with properties that allow you to simulate realistic environments by scattering sunlight in unique ways. These properties can be very useful in creating a thickness in the game's air, giving the environment a tangible sense of depth. The [Atmosphere](../../../reference/engine/classes/Atmosphere.md) object pulls most of its colors from the skybox directly, which is why the previous decisions about your skybox were so important.

#### Increase air particle density

The [Atmosphere.Density](../../../reference/engine/classes/Atmosphere.md) property controls how many particles exist in the air of your game. When you increase this property, the additional amount of particles obstruct the player's view of objects in the background. For example, when [Atmosphere.Density](../../../reference/engine/classes/Atmosphere.md) is `0`, the background trees, sun, and skybox are clearly visible, but when you increase this property to `0.391`, the particles start to scatter the light and conceal the trees.

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/enhancing-outdoor-environments/Density-0.jpg)
    
[Atmosphere.Density](../../../reference/engine/classes/Atmosphere.md) = `0`

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/enhancing-outdoor-environments/Density-0.3.jpg)
    
[Atmosphere.Density](../../../reference/engine/classes/Atmosphere.md) = `0.391`

  

</GridContainer>

To increase density of the air particles in the atmosphere:

1. In the **Explorer** window, select **Atmosphere**.
1. In the **Properties** window, set **Density** to `0.272`.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/enhancing-outdoor-environments/Density-0.272.png)

#### Add a haze

The [Atmosphere.Haze](../../../reference/engine/classes/Atmosphere.md) property controls the overall haziness of the atmosphere to create a visible effect both above the horizon and far into the distance from the camera. When you increase this property, it not only affects the overall environment, but it also affects objects that have a particularly powerful fresnel effect, such as metal objects that reflect the environment around them.

To add haze to the atmosphere:

1. In the **Explorer** window, select **Atmosphere**.
1. In the **Properties** window, set **Haze** to `1`.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/enhancing-outdoor-environments/Haze-1.png)

#### Adjust the color of the atmosphere

The [Atmosphere.Color](../../../reference/engine/classes/Atmosphere.md) property sets the hue of the atmosphere for subtle environmental moods and themes, and it can really enhance the haze within your game. You can set this to any color you want to suit your game, but it's recommended to set it to a color value that is close to the average of the objects in the environment.

To adjust the color of the atmosphere:

1. In the **Explorer** window, select **Atmosphere**.
1. In the **Properties** window, set **Color** to `85, 78, 54`.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/enhancing-outdoor-environments/Color-85-78-54.png)

## Configure local lighting

Local lighting is the luminescence from local [light sources](../../../effects/light-sources.md) in your game, such as [SpotLight](../../../reference/engine/classes/SpotLight.md), [SurfaceLight](../../../reference/engine/classes/SurfaceLight.md), and [PointLight](../../../reference/engine/classes/PointLight.md) objects. The key local light source you can create for this game is the campfire's glow, and by adjusting a couple of its default properties, you can significantly alter how this local lighting interacts with the overall environment and complement your global lighting configuration.

### Add a PointLight

Unlike [SpotLight](../../../reference/engine/classes/SpotLight.md) or [SurfaceLight](../../../reference/engine/classes/SurfaceLight.md) objects that only project light from one direction, [PointLight](../../../reference/engine/classes/PointLight.md) objects allow you to project omnidirectional lighting. This means that when you add a [PointLight](../../../reference/engine/classes/PointLight.md) to your campfire mesh, it projects in all directions outward from its source, similar to a real-life campfire, and it illuminates all surrounding objects in shadows and allows players to see the roughness of their surfaces much clearer.

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/enhancing-outdoor-environments/No-PointLight.png)
    
The scene without a local light source

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/enhancing-outdoor-environments/Yes-PointLight.jpg)
    
The same scene with a local light source

  

</GridContainer>

To add a [PointLight](../../../reference/engine/classes/PointLight.md) to the campfire:

1. In the **Explorer** window, hover over **FireLight** and click the **⊕** button. A contextual menu displays.
1. From the menu, select **PointLight**. The [PointLight](../../../reference/engine/classes/PointLight.md) object displays as a child of the campfire mesh.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/enhancing-outdoor-environments/New-PointLight-Values.png)

### Increase the range of the PointLight

The default properties of the [PointLight](../../../reference/engine/classes/PointLight.md) aren't enough to fully brighten the objects surrounding the campfire, so you need to increase the range that the light can reach. Because the fire is large and bright, the light needs to cast far enough to illuminate the nearby trees, rocks, and brush. This also helps to make the space feel warm and cozy, as though the heat of the fire is naturally expanding outward.

To increase the range of the [PointLight](../../../reference/engine/classes/PointLight.md):

1. In the **Explorer** window, select the campfire's **PointLight**.
1. In the **Properties** window, set **Range** to `48`. The light's maximum lighting range expands.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/enhancing-outdoor-environments/Increasing-Range.png)

### Enable shadows

While the lighting's range is realistic to its size, it's unrealistic that the surrounding trees and rocks don't cast shadows from the campfire's light. Sometimes this is useful if you need to add in a couple of point lights to brighten dark spaces within your game, but when you're aiming to emulate the real world, you can enable local lighting's ability to cast shadows. It's important to note that additional shadows can impact your game's performance on low-end devices, so only enable shadows when they significantly add to the scene.

To enable shadows from the campfire's local lighting:

1. In the **Explorer** window, select the campfire's **PointLight**.
1. In the **Properties** window, enable **Shadows**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/enhancing-outdoor-environments/Enabling-Shadows.png)

### Adjust the lighting's brightness and color

While the local lighting is already looking and feeling closer to realistic behavior, it's still weak in strength and too white for a warm glow. When you increase the campfire's brightness and add a warmer hue, it really brings life to the fire and adds to the coziness of the scene.

To enable shadows from the campfire's local lighting:

1. In the **Explorer** window, select the campfire's **PointLight**.
1. In the **Properties** window,
   1. Set **Brightness** to `2`.
   1. Set **Color** to `255, 179, 73`.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/enhancing-outdoor-environments/Adjusting-Brightness-Color.png)

You now have a campfire scene that is complete and welcoming for players to relax. Using the skills in this tutorial, you can combine the realistic lighting style with the PBR materials available to create rich and immersive games. It only takes setting up the correct properties and making decisions about these features that suit your environment.

Related: [Subject index](../../../../Indexes/tutorials.md) · [Reference home](../../../../INDEX.md)
