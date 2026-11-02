---
title: Dynamic clouds and global wind
tags: [roblox, lighting, clouds, wind, atmosphere, research, track-n]
date: 2026-10-25
---
# Dynamic clouds and global wind

## Purpose
Add slow, believable life to daytime SMASH skies with Roblox dynamic clouds and global wind. Wind also links grass, clouds and suitable particles into one consistent direction.

## Mechanism (own words)
**Dynamic clouds**
- A `Clouds` object only renders when parented under `Workspace.Terrain`.
- `Cover` runs from 0 (sparse) to 1 (overcast).
- `Density` controls particle density: low gives light, see-through clouds; high gives heavy, dark, stormy ones.
- `Color` is the cloud material colour, but Lighting and Atmosphere strongly influence the final colour, so it isn't a dedicated sunset control.
- `Enabled` toggles a Clouds object, which allows several presets in one place.

**Global wind**
- `Workspace.GlobalWind` is a vector that sets direction and strength.
- It moves dynamic clouds and animated terrain grass.
- It also pushes ParticleEmitter particles when `WindAffectsDrag` is on and `Drag` > 0. The docs suggest this for rain.
- Studio has a Wind Direction widget (a wind sock) for tuning speed, yaw and pitch.
- The docs show a script for cyclical gusts using a sine ramp.
- Grass sway speed (not direction) drops when a player turns on Reduce Motion.

## Application to Smash Universe
| Map | Clouds (proposal) | GlobalWind (studs/s, proposal) |
|---|---|---|
| Metropolis | Cover 0.45, Density 0.25, Color white | (6, 0, 2): gentle, flags and clouds drift together |
| Gotham | skybox overcast instead, or Cover 0.85, Density 0.6, dark grey (check it reads at night) | (10, 0, -4): rain particles slant with the wind |
| Kahndaq | Cover 0.1, Density 0.15 (a few high wisps) | (12, 0, 0) from the west: dust particles and sand drifts align, plus a gust script for occasional sand gusts |
| Themyscira | Cover 0.3, Density 0.2 | (4, 0, 6): sea breeze |
| Watchtower | disabled (space) | 0 |

**Rules:**
1. **One wind per map.** All environmental particles (dust, rain, embers, leaves) use WindAffectsDrag, so they agree with clouds and grass. Hero VFX should **not** use wind unless the effect is meant to be "in the air". Spatial non-mesh VFX keep their designed direction (non-mesh rule, track D).
2. **Gusts as telegraphs.** A Kahndaq sand-gust hazard ([11](11%20Stage%20hazards%20that%20stay%20fair.md)) can reuse the documented gust ramp, so clouds, grass and dust visibly surge before the effect hits.
3. **Night clouds.** Dynamic clouds at night can look flat grey. For Gotham, prefer an authored overcast skybox plus haze.
4. **Accessibility.** Reduce Motion slows grass. Don't make gameplay depend on reading grass motion.
5. **Clouds through the lobby.** Lobby and arenas share one Terrain, so one Clouds object is seen everywhere. Per-map cloud changes need client zone logic: toggle `Enabled` on per-map Clouds objects, or tween Cover and Density.

## Failure checklist
- [ ] Clouds placed outside Terrain (they won't render).
- [ ] Rain, dust and clouds moving in different directions.
- [ ] Hero VFX blown sideways by wind unintentionally.
- [ ] Stormy clouds on the sunny Metropolis.
- [ ] Two Clouds objects enabled at once.

## Sources (what was read)
- Roblox, [Dynamic clouds](https://create.roblox.com/docs/environment/clouds): read in full.
- Roblox, [Clouds API](https://create.roblox.com/docs/reference/engine/classes/Clouds): Cover range, Color caveat.
- Roblox, [Global wind](https://create.roblox.com/docs/environment/global-wind): vector, particle influence, widget, gust script, Reduce Motion.
- Roblox, [Environmental terrain](https://create.roblox.com/docs/parts/terrain): grass animation.

## Evidence limits
- The values are untested proposals.
- How SMASH's existing rain and dust emitters are configured (WindAffectsDrag) wasn't checked.

## Next exercise
In a scratch place, set Kahndaq's wind and one dust emitter with WindAffectsDrag. Record a 10 s clip to confirm the clouds, grass and dust move together.

Related: [39 Atmosphere recipes](39%20Atmosphere%20recipes.md) · [40 Sky skybox and celestial bodies](40%20Sky%20skybox%20and%20celestial%20bodies.md) · [49 Terrain Editor and Expanded Terrain](49%20Terrain%20Editor%20and%20Expanded%20Terrain.md) · [INDEX](INDEX.md)
