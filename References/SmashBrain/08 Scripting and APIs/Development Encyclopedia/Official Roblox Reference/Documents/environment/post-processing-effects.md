---
title: Post-processing effects — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: environment/post-processing-effects.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/environment/post-processing-effects.md
license: CC-BY-4.0 prose; MIT code samples
---

# Post-processing effects

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/environment/post-processing-effects.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

**Post-processing effects** are customizable filters that allow you to quickly enrich the visuals of your game. Using the post-processing effect objects in the [Lighting](../reference/engine/classes/Lighting.md) service or [Camera](../reference/engine/classes/Camera.md), you can:

- Simulate a camera viewing a bright light and exaggerate its glow ([bloom](#bloom)).
- Apply a Gaussian [blur](#blur) to the entirety of your game, or add a blur to parts of your game that aren't in focus ([depth‑of‑field](#depth-of-field)).
- Enhance an environment's appearance to create a specific mood through hue ([color correction](#color-correction)).
- Render a halo of light that moves with the sun ([sun rays](#sun-rays)).



[Upstream media: Landscape with depth-of-field effect applied, simulating distance blur](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/post-processing/DepthOfFieldEffect-With.jpg)

Landscape with depth-of-field effect applied, simulating distance blur




## Add post-processing effects

When you add post-processing effects to the [Lighting](../reference/engine/classes/Lighting.md) service, they display to **all players** who enter the game. This is useful for effects
that affect the global environment, such as [sun rays](#sun-rays).

When you add post-processing effects to the [Camera](../reference/engine/classes/Camera.md) object, they only display to a **specific player**. This is useful for effects that should only pertain to that player based on their actions, such as blurring the 3D world view when they have a UI menu open.

To add post-processing effects to either the [Lighting](../reference/engine/classes/Lighting.md) service or [Camera](../reference/engine/classes/Camera.md):

1. In the **Explorer** window, hover over the [Lighting](../reference/engine/classes/Lighting.md) service or [Camera](../reference/engine/classes/Camera.md),
   then click the &CirclePlus; button. A contextual menu displays.
1. From the menu, insert one or more of the following post-processing effects:

   - **BloomEffect**
   - **BlurEffect**
   - **ColorCorrectionEffect**
   - **DepthOfFieldEffect**
   - **SunRaysEffect**
   - **ColorGradingEffect**

1. Depending on your Studio settings, some effects may not appear. To increase
   your rendering quality level:

   1. Open [Studio Settings](../studio/setup.md#customization).
   2. In the left-side navigation, select **Rendering**, then the **Editor Quality Level** dropdown menu.
   3. Set it to the highest level.

## Bloom

The [BloomEffect](../reference/engine/classes/BloomEffect.md) effect exaggerates lights within your game by simulating a camera viewing a bright light. When this effect has a high value, parts with light colors glow.





### Default


[Upstream media: Game without any effects applied](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/post-processing/BloomEffect-Without.jpg)




### Bloom Effect


[Upstream media: Game with BloomEffect applied](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/post-processing/BloomEffect-With.jpg)





## Blur

The [BlurEffect](../reference/engine/classes/BlurEffect.md) effect applies a Gaussian blur to the entirety of the 3D world view. You can use this effect to blur the background when a player has a menu open, allowing them to focus on the most important details.





### Default


[Upstream media: Game without any effects applied](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/post-processing/BlurEffect-Without.jpg)




### Blur Effect


[Upstream media: Game with BlurEffect applied](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/post-processing/BlurEffect-With.jpg)





## Color correction

The [ColorCorrectionEffect](../reference/engine/classes/ColorCorrectionEffect.md) effect adjusts color properties to enhance an environment's appearance. You can also use this effect to provide player feedback, such as tinting the screen red when their character's health is low.

The following list describes the primary [ColorCorrectionEffect](../reference/engine/classes/ColorCorrectionEffect.md) properties:

- [Brightness](../reference/engine/classes/ColorCorrectionEffect.md) — Sets the brightness of pixels.
- [Contrast](../reference/engine/classes/ColorCorrectionEffect.md) — Sets the change in separation between dark and light colors.
- [Saturation](../reference/engine/classes/ColorCorrectionEffect.md) — Sets the intensity of colors.
- [TintColor](../reference/engine/classes/ColorCorrectionEffect.md) — Determines how much the RGB channels of pixels scale.





### Default


[Upstream media: Game without any effects applied](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/post-processing/ColorCorrectionEffect-Without.jpg)




### Color Correction Effect


[Upstream media: Game with ColorCorrectionEffect applied](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/post-processing/ColorCorrectionEffect-With.jpg)





## Depth-of-field

The [DepthOfFieldEffect](../reference/engine/classes/DepthOfFieldEffect.md) effect blurs parts of your game that aren't in focus. You can use this effect to blur distant objects or to focus a player on specific parts of your game, such as an item in a shop.





### Default


[Upstream media: Game without any effects applied](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/post-processing/DepthOfFieldEffect-Without.jpg)




### Depth-of-Field Effect


[Upstream media: Game with DepthOfFieldEffect applied](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/post-processing/DepthOfFieldEffect-With.jpg)





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/DepthOfFieldEffect/Depth-Of-Field-Diagram.svg)

## Sun rays

The [SunRaysEffect](../reference/engine/classes/SunRaysEffect.md) effect creates a halo of light with rays around the sun that move based on the [ClockTime](../reference/engine/classes/Lighting.md)
or [TimeOfDay](../reference/engine/classes/Lighting.md) property. Objects between the player's camera and the sun shape this effect, allowing for realistic visuals of light and shadow.

[Upstream media: Video showing sun rays as the sun moves across the sky](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/post-processing/Sun-Rays-Effect.mp4)


## Color grading

The [ColorGradingEffect](../reference/engine/classes/ColorGradingEffect.md) effect modifies how color values calculated by the renderer should be converted to the screen's color range, impacting the mood and appearance of your place.

This effect's primary property is [TonemapperPreset](../reference/engine/classes/ColorGradingEffect.md). The following values are available:

- [TonemapperPreset.Default](../reference/engine/enums/TonemapperPreset.md) &mdash; Sets the tone mapper to use the post‑2019 Roblox appearance which provides vivid colors and high contrasts.
- [TonemapperPreset.Retro](../reference/engine/enums/TonemapperPreset.md) &mdash; Sets the tone mapper to imitate the pre‑2019 Roblox appearance. Colors look less saturated and there's less contrast between them.

If you wish to recreate a full pre‑2019 Roblox look for your game, experiment with [TonemapperPreset.Retro](../reference/engine/enums/TonemapperPreset.md) and set the brightness of all lights to a maximum of `1.0`.





### Default


[Upstream media: Game without any effects applied](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/post-processing/ColorGrading-Default.jpg)




### Retro


[Upstream media: Game with retro ColorGrading applied](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/post-processing/ColorGrading-Retro.jpg)

Related: [Subject index](../../Indexes/environment.md) · [Reference home](../../INDEX.md)
