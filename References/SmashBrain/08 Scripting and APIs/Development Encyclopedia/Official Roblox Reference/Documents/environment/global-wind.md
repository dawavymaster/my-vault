---
title: Global wind — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: environment/global-wind.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/environment/global-wind.md
license: CC-BY-4.0 prose; MIT code samples
---

# Global wind

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/environment/global-wind.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

The [GlobalWind](../reference/engine/classes/Workspace.md) vector sets the direction and strength that wind blows through a game, affecting [terrain grass](../parts/terrain.md#grass-animation) and [dynamic clouds](clouds.md). You can set it as a [constant vector](#global-wind-vector), or adjust it through [scripting](#scripted-effects) to create cyclical gusts of wind. Additionally, you can influence [particles](#particle-influence) to follow the global wind vector.

[Upstream media: Video of wind blowing clouds and grass across rolling hills in the 3D world](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/aero-fluid-dynamics/Global-Wind-Showcase.mp4)


## Global wind vector

Global wind is controlled through The [GlobalWind](../reference/engine/classes/Workspace.md) vector is a property of [Workspace](../reference/engine/classes/Workspace.md) and you can edit it directly in Studio, or set it through [scripting](#scripted-effects).

To set the global wind vector in Studio:

1. In the **Explorer** window, select the top-level [Workspace](../reference/engine/classes/Workspace.md) service.

   [Upstream media: Workspace object shown in Explorer window of Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/Workspace.png)

1. In the **Properties** window, locate the [GlobalWind](../reference/engine/classes/Workspace.md) property and set an **X**, **Y**, and **Z** value for its direction and strength.

   [Upstream media: GlobalWind property shown in Properties window of Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Workspace-GlobalWind.png)



Note that the speed of [animated grass](../parts/terrain.md#grass-animation) — but not its vector direction&nbsp;— will be reduced if the player has toggled on the **Reduce&nbsp;Motion** [accessibility](../production/publishing/accessibility.md#reduced-motion) setting from the Roblox or in-game **Settings** menu.



## Particle Influence

Particles emitted by a [ParticleEmitter](../reference/engine/classes/ParticleEmitter.md) will follow the global wind vector as long as the emitter's [WindAffectsDrag](../reference/engine/classes/ParticleEmitter.md) property is enabled and its [Drag](../reference/engine/classes/ParticleEmitter.md) property is greater than `0`, which is useful for [simulating rain](../effects/particle-emitters.md#simulate-rain). [Fire](../reference/engine/classes/Fire.md) and [Smoke](../reference/engine/classes/Smoke.md) instances follow the wind vector by default.

[Upstream media: Drag and WindAffectsDrag properties shown in Properties window of Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/ParticleEmitter-WindAffectsDrag.png)

[Upstream media: Video of wind blowing particles from a ParticleEmitter](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/aero-fluid-dynamics/Global-Wind-Particles.mp4)


## Wind direction widget

To make it easier to tune global wind, you can use the **Wind Direction** widget, accessible from Studio's **View** menu. The widget lets you visualize how wind is blowing using a wind sock model, and you can dynamically set the wind's **Speed**, **Yaw**, and **Pitch** by clicking the desired aspect name and sliding the slider along the bottom, or you can adjust yaw or pitch by manipulating the green ring and blue arrow on the animated portion. You can also click and drag the widget to reposition it anywhere in the 3D viewport.

[Upstream media: Wind Direction widget showing in 3D viewport of Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/aero-fluid-dynamics/Wind-Direction-Widget.jpg)

## Scripted effects

Scripting of the [GlobalWind](../reference/engine/classes/Workspace.md) property opens up a whole range of possibilities. For example, you can use the following code sample to cause cyclical gusts of wind that ease in and out using the [math.sin()](../reference/engine/libraries/math.md) function.

```lua title="Script - Cyclical Wind Gusts"
local gustCycleDelay = 5  -- Max duration between gust cycles in seconds
local gustCycleDuration = 3.5  -- Duration of each gust cycle in seconds

-- During each gust cycle, a portion of "gust" will be added to "baseWind" in a ramped fashion
local baseWind = Vector3.new(5, 0, 2)  -- Base wind speed and direction
local gust = Vector3.new(25, 0, 10)  -- Gust speed and direction
local gustIntervals = 100  -- Number of iterations used to calculate each gust interval
local dg = gustCycleDuration / gustIntervals
local dgf = dg / gustCycleDuration

-- Set global wind to base wind initially
workspace.GlobalWind = baseWind

-- Wait delay amount before starting gusts
task.wait(gustCycleDelay)

while true do
	for i = 1, gustIntervals do
		local f = math.sin(math.pi * dgf * i)  -- Use sin() function to ramp gust
		workspace.GlobalWind = baseWind + f * gust  -- Set global wind to base wind + gust
		task.wait(dg)
	end
	workspace.GlobalWind = baseWind  -- Reset global wind to base wind at end of gust cycle
	task.wait(math.random() * gustCycleDelay)  -- Wait a random fraction of delay before next gust cycle
end
```

[Upstream media: Video of wind blowing clouds and grass across rolling hills in the 3D world](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/aero-fluid-dynamics/Global-Wind-Gusts.mp4)

Related: [Subject index](../../Indexes/environment.md) · [Reference home](../../INDEX.md)
