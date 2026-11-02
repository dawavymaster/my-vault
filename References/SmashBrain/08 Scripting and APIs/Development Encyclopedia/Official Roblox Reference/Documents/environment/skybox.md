---
title: Skyboxes — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: environment/skybox.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/environment/skybox.md
license: CC-BY-4.0 prose; MIT code samples
---

# Skyboxes

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/environment/skybox.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

A **skybox** is a cube made up of six individual images that create an immersive sky background in a game. When the images are designed to be perfectly aligned with each other, the skybox appears to be panoramic without the impression of being inside a cube. This makes games feel larger than they really are, and it adds depth to your atmosphere, such as simulating deep space or underwater environments.

Additionally, the [Sky](../reference/engine/classes/Sky.md) object includes celestial bodies such as a sun, moon, and stars which dynamically appear, rise, and set based on the
[TimeOfDay](../reference/engine/classes/Lighting.md) or [ClockTime](../reference/engine/classes/Lighting.md).

Finally, the [Sky](../reference/engine/classes/Sky.md) object can be used as a cubemap for reflections in [ViewportFrames](../reference/engine/classes/ViewportFrame.md). For details, see [viewport frames](../ui/viewport-frames.md).

## Skybox construction

If you've created your own skybox images, you must first [import](../projects/assets/manager.md#asset-import) them to Roblox before you can use them in a skybox. Each image must be seamless along **all edges** of neighboring images when "folded" into a cube.





### Image Faces


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/skybox/Skybox-Unfolded.png)




### Skybox 


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/skybox/Skybox-Folded.png)






To create a skybox:

1. In the **Explorer** window, insert a [Sky](../reference/engine/classes/Sky.md) object into the [Lighting](../reference/engine/classes/Lighting.md) service.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/Lighting-Sky.png)

1. Select the new [Sky](../reference/engine/classes/Sky.md) object, then in the **Properties** window, assign a texture to each of the following sky properties:

   - **SkyboxBk** — The **back** square of the skybox.
   - **SkyboxDn** — The **down** square of the skybox.
   - **SkyboxFt** — The **front** square of the skybox.
   - **SkyboxLf** — The **left** square of the skybox.
   - **SkyboxRt** — The **right** square of the skybox.
   - **SkyboxUp** — The **up** square of the skybox.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/skybox/Skybox-Property-Faces.png)

## Celestial bodies

By default, the [Sky](../reference/engine/classes/Sky.md) object includes celestial bodies such as a sun, moon, and stars. These bodies dynamically appear, rise, and set based on the
[TimeOfDay](../reference/engine/classes/Lighting.md) or [ClockTime](../reference/engine/classes/Lighting.md) property values.

You can customize celestial bodies through the following properties:

- [SunTextureId](../reference/engine/classes/Sky.md) — Sets the texture of the sun.
- [SunAngularSize](../reference/engine/classes/Sky.md) — Sets the relative size of the sun in degrees.
- [MoonTextureId](../reference/engine/classes/Sky.md) — Sets the texture of the moon.
- [MoonAngularSize](../reference/engine/classes/Sky.md) — Sets the relative size of the moon in degrees.
- [StarCount](../reference/engine/classes/Sky.md) — Sets the amount of stars in the skybox.



To disable all celestial bodies, you can toggle off the [CelestialBodiesShown](../reference/engine/classes/Sky.md) property. Alternatively, you can disable only the sun and/or moon (while keeping the stars) by setting [SunAngularSize](../reference/engine/classes/Sky.md) or [MoonAngularSize](../reference/engine/classes/Sky.md) to `0`.



## Orientation

The [SkyboxOrientation](../reference/engine/classes/Sky.md) property changes the orientation of the skybox surfaces. The property takes a [Vector3](../reference/engine/datatypes/Vector3.md) of degree values in the typical **XYZ** order, but rotation is **applied** first around the **Y** axis, then **X**, and then **Z** to allow for predictable control over complex movements.

[Upstream media: Video showing how the SkyboxOrientation property changes the tilt and rotation of the skybox.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/skybox/Skybox-Orientation.mp4)


An easy way to script an orientation animation is to spin around the **Y** axis (keeping the horizon level), then tilt this axis by setting **X** and **Z** to a fixed value. The following script, for example, animates the **Y** axis for spinning while keeping a consistent 30&deg; tilt on the **X** axis.

```lua
local Lighting = game:GetService("Lighting")
local RunService = game:GetService("RunService")

local sky = Lighting:FindFirstChild("Sky")

local ROTATION_SPEED = 5  -- In degrees per second

RunService.Heartbeat:Connect(function(deltaTime)
	sky.SkyboxOrientation = Vector3.new(
		30,
		(sky.SkyboxOrientation.Y + ROTATION_SPEED * deltaTime) % 360,
		0
	)
end)
```



The modulo operation `%` is optional but recommended. You can use values above `360` or below `0`, but using smaller numbers avoids issues when the animation runs for a very long time (due to limited precision).



Note that skybox orientation is a low-cost feature which works seamlessly across all platforms and visual quality levels. As a result, some intentional exceptions include:

- If the sky is visible in indoor reflections such as a mirror surface through an open window, that specific reflected view will not be rotated. Achieving this would require expensive re‑rendering and convolving of cubemaps which would significantly impact performance and broad availability.
- Only the skybox surfaces rotate; [celestial bodies](#celestial-bodies) are not affected by this property.
- If you utilize a [Sky](../reference/engine/classes/Sky.md) within a [ViewportFrame](../reference/engine/classes/ViewportFrame.md), it will reflect the global [SkyboxOrientation](../reference/engine/classes/Sky.md) values. You cannot adjust the angle per [ViewportFrame](../reference/engine/classes/ViewportFrame.md).
- The [dynamic clouds](clouds.md) feature under [Terrain](../reference/engine/classes/Terrain.md) is not impacted.

Related: [Subject index](../../Indexes/environment.md) · [Reference home](../../INDEX.md)
