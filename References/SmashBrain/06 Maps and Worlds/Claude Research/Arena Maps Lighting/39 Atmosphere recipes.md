---
title: Atmosphere recipes
tags: [roblox, lighting, atmosphere, haze, depth, research, track-n]
date: 2026-10-25
---
# Atmosphere recipes

## Purpose
Use the Roblox `Atmosphere` object to give each SMASH map depth (near, mid and far layers), hide the end of the world, and set mood, without fogging out the fighters or letting the skybox show through buildings.

## Mechanism (own words)
`Atmosphere` sits under `Lighting` and simulates light scattering in air. It hides the legacy Fog properties.

| Property | What it does (own words) | Docs caveats |
|---|---|---|
| `Density` | how much air "stuff" there is; obscures geometry and terrain, and so the sky seen through them | the tutorial uses 0.375 to hide the edge of the water |
| `Offset` | how light passes between the camera and the sky background. Higher draws distant objects as silhouettes against the sky; lower blends them into the sky for an endless feel | balance against Density. Too low an Offset causes "ghosting" where the sky shows through objects. Too high leaves distant objects too detailed. The tutorial uses 0.17 to keep mountains visible with a little distant fog |
| `Haze` | haziness above the horizon and into the distance | combine with Color for mood (a grey tint for a polluted planet) |
| `Color` | hue of the atmosphere | visible mainly with Haze |
| `Glare` | glow around the sun | needs Haze > 0 |
| `Decay` | hue away from the sun, falling off from Color | needs Haze and Glare > 0 |

## Application to Smash Universe
**Recipes (proposal; tune in 0.05 steps and screenshot each):**

| Map | Density | Offset | Haze | Color (RGB) | Glare | Decay (RGB) | Intent |
|---|---|---|---|---|---|---|---|
| Metropolis noon | 0.28 | 0.25 | 1.2 | 205, 220, 235 | 0.3 | 255, 225, 190 | light blue air; skyline ring steps back; buildings in the fight band stay crisp |
| Gotham night | 0.40 | 0.10 | 2.2 | 120, 130, 155 | 0 | — | blue-grey city haze; distant towers fade into dark mist; the Bat-Signal glows through it |
| Kahndaq dusk | 0.36 | 0.20 | 1.8 | 230, 200, 160 | 0.6 | 190, 120, 80 | warm dust; pyramids fade; sun-side glow (keep Glare ≤ 0.8 to avoid blinding west-facing views) |
| Themyscira late morning | 0.25 | 0.30 | 1.0 | 200, 225, 240 | 0.2 | 255, 235, 205 | sea-blue depth; the far cliffs stay silhouetted |
| Watchtower orbit | 0 (or remove) | — | 0 | — | — | — | space has no air |
| Batcave interior | 0.45 | 0.05 | 2.5 | 70, 70, 110 | 0 | — | violet depth veil (existing brief) |

**Rules:**
1. **Fight band crisp.** At 30 to 60 studs (typical fight distance) a fighter must lose under about 10 % of contrast to haze. If not, lower Density.
2. **Ghost check.** After any Offset change, look through a building toward the horizon from street level. If the skybox shows through distant geometry, raise Offset.
3. **Barrier fade.** Haze helps the far barrier walls dissolve, which supports a "plain animated barrier" that doesn't dominate the view.
4. **Clouds interplay.** Atmosphere colours dynamic clouds too, so retune both together ([41](41%20Dynamic%20clouds%20and%20global%20wind.md)).
5. **One Atmosphere at a time.** Per-map values are tweened by the client zone override, not by separate Atmosphere objects ([50](50%20Per-map%20lighting%20zones%20and%20client%20overrides.md)).

## Failure checklist
- [ ] Heroes 60 studs away look washed out.
- [ ] The skybox ghosts through distant buildings.
- [ ] Glare blinds views toward the sun.
- [ ] Atmosphere left at the default in space.
- [ ] Fog properties edited while an Atmosphere exists.
- [ ] Haze so strong that landmarks (Daily Planet globe, Sphinx) vanish from spawns.

## Sources (what was read)
- Roblox, [Atmospheric effects](https://create.roblox.com/docs/environment/atmosphere): read in full.
- Roblox, [Atmosphere API](https://create.roblox.com/docs/reference/engine/classes/Atmosphere): property descriptions, the ghosting warning.
- Roblox, [Customize global lighting tutorial](https://create.roblox.com/docs/tutorials/curriculums/core/building/customize-global-lighting): Density 0.375, Offset 0.17 example.
- Vault: [Batcave lighting brief](../../SMASH%20Maps/Batcave/07%20Lighting,%20atmosphere,%20colour%20script%20and%20audio.md), [Atmospheric depth without erasing navigation cues](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Atmospheric%20depth%20without%20erasing%20navigation%20cues.md).

## Evidence limits
- All recipe values are starting points that haven't been tested in SMASH.
- Atmosphere's visible effect also depends on Brightness, Exposure and the sky.

## Next exercise
For each recipe, take one screenshot at 30, 60 and 150 studs of a dummy, and confirm the 10 % contrast-loss rule at 60 studs.

Related: [40 Sky skybox and celestial bodies](40%20Sky%20skybox%20and%20celestial%20bodies.md) · [62 Recipe Metropolis](62%20Recipe%20Metropolis%20sunny%20deco%20plaza.md) · [63 Recipe Gotham](63%20Recipe%20Gotham%20night%20rain%20street.md) · [INDEX](INDEX.md)
