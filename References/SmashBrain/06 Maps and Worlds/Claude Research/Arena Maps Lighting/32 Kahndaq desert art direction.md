---
title: Kahndaq desert art direction
tags: [maps, kahndaq, desert, art-direction, research, track-n]
date: 2026-10-25
---
# Kahndaq desert art direction

## Purpose
Gather the owner's many Kahndaq corrections into one style card, and add lighting and material rules that keep a sandy, sunlit map readable.

## Mechanism (own words)
- **A desert map is a value problem.** Sand, sandstone and dust all sit in one narrow warm band. Low sun adds long shadows and glare.
- **Valorant's guidance:** keep neighbouring material values close and avoid harsh contrast, but make sure characters stand out.
- **The Smash notes:** tone down background colour so fighters read.
- **Roblox's tileable-texture guidance:** distinctive elements in a tile (a big rock, a dirt patch) reveal the repetition; Organic tiling and decals help.
- **Roblox Atmosphere:** Color tints the haze; Glare and Decay (both require Haze) add sun-side glow and a fall-off hue.

## Application to Smash Universe
**Owner direction (vault, the newest lines win):**
- Gritty, dirty, sandy.
- Not too much gold or colour; gold only as a rare accent.
- Faded, sparse paint.
- Ground mostly uniform dusty paving with dirt, drifts and wear, minimal pattern.
- Smooth, sculpted meshes only.
- Sphinx centrepiece, no Black Adam statue.
- Animated fire.
- No Z-fighting.
- Bigger (scaled 1.2x).
- Late afternoon: ClockTime 16.4, sun in the west, Sphinx facing west.
- AmbientTint (0.58, 0.51, 0.42) and FogTint (0.86, 0.72, 0.54).

**Style card additions (proposal), "Dust and Stone Dusk":**

| Aspect | Rule |
|---|---|
| Value key | mid-light map. Sandstone walls at luma 110 to 170. Shadows warm-brown at 45 to 70, never black. The ground one step darker than the walls so fighters stand out against the floor and walls separate from it |
| Hue discipline | 80 % of the frame in sand/ochre family (hue 25 to 45 degrees, low saturation 15 to 35 %), 15 % neutral stone and shadow, at most 5 % accent (faded blue paint, rare gold, fire). Heroes are then the most saturated thing |
| Sun | low western sun creates glare on east-facing views. Keep Atmosphere Glare moderate and SunRays intensity low ([44](44%20SunRays%20and%20DepthOfField%20in%20gameplay%20and%20cinematics.md)) so spawns facing west aren't blinded |
| Dust haze | Atmosphere Color warm sand, Haze 1 to 2, Density moderate (0.3 to 0.4). The pyramids and dunes fade into warm haze. Offset is balanced so the skybox doesn't ghost through distant dunes |
| Ground | MaterialVariant paving (Organic pattern) plus sand terrain drifts at the edges. No rings, medallions or gold strips |
| Fire | braziers are the only warm emissive spots; use PointLights (range 16 to 24, Shadows off) for flicker. Ember particles are non-mesh |
| Landmarks | Sphinx (global, west), temple pylon gate (district), well or palm cluster (local) |
| Terrain join | sand terrain must meet mesh walls without seams ([Terrain-to-mesh joins in dusty Kahndaq streets](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Terrain-to-mesh%20joins%20in%20dusty%20Kahndaq%20streets.md)) |

Exact values are in [64 Recipe Kahndaq desert late afternoon](64%20Recipe%20Kahndaq%20desert%20late%20afternoon.md).

## Failure checklist
- [ ] Gold or saturated paint beyond a few accents.
- [ ] Patterned, multicoloured ground.
- [ ] Black shadows in alleys at ClockTime 16.4.
- [ ] Glare blinding fighters looking west.
- [ ] Skybox ghosting through dunes from a low Atmosphere Offset.
- [ ] Visible seams where terrain sand meets mesh walls.
- [ ] Z-fighting between overlapping ground meshes.

## Sources (what was read)
- Riot, [The Art of VALORANT Map Environments](https://playvalorant.com/en-us/news/dev/the-art-of-valorant-map-environments/): value and contrast rules.
- Roblox: [Atmospheric effects](https://create.roblox.com/docs/environment/atmosphere) (Offset ghosting warning, Glare and Decay dependencies), [Develop polished assets](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/develop-polished-assets) (tileable rules).
- Vault: [Egyptian Village](../../SMASH%20Maps/Egyptian%20Village.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md).

## Evidence limits
- The current Kahndaq 196 install state and lighting script values weren't re-read in Studio. The hue percentages are proposals.

## Next exercise
Use the hue-share method (bucket the screenshot pixels by hue and saturation) on 4 Kahndaq gameplay screenshots, and report the accent percentage.

Related: [64 Recipe Kahndaq desert late afternoon](64%20Recipe%20Kahndaq%20desert%20late%20afternoon.md) · [19 Floor readability](19%20Floor%20readability%20under%20a%20looking-down%20camera.md) · [34 Palette limits and accent rules](34%20Palette%20limits%20and%20accent%20rules%20per%20map.md) · [INDEX](INDEX.md)
