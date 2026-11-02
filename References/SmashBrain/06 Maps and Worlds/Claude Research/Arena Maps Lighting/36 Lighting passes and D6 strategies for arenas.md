---
title: Lighting passes and D6 strategies for arenas
tags: [maps, lighting, process, d6, research, track-n]
date: 2026-10-25
---
# Lighting passes and D6 strategies for arenas

## Purpose
An ordered lighting workflow for SMASH maps, so lighting is built up in passes with a reason for each light, rather than tweaked at random until it "looks nice".

## Mechanism (own words)
**What lighting does (the Level Design Book)**
- Lighting creates depth, sets mood and gives information.
- Lights divide spaces into sub-areas and tell players which exits matter, because important exits are lit more strongly.
- Game lighting is many separate systems (direct light, shadows, materials, post-processing, reflections, baking), and you pick only what you need.

**Light types and motivation**
- Four core sources: ambient, directional, point and spot.
- A **motivated** light has a visible fixture (lamp, window, sign). One fixture can hide several engine lights.

**Four passes**
1. Global (sky, ambient, atmosphere, key emissives).
2. Wayfinding and critical-path lights, with a hierarchy (big exits lit more).
3. Gameplay lights (foreshadow fights, highlight important things).
4. Detail and mood. Don't over-tweak.

**D6 lighting**, named after a six-sided die, plans light around movement:
1. Focal point: one light draws you to a spot.
2. Focal frame: paired lights frame an entrance.
3. Path or boundary: washes along a wall.
4. Area.
5. Area with a focal point.
6. Area with a framed path.

The book prefers D6 for levels over three-point lighting, which assumes a fixed camera.

## Application to Smash Universe
**SMASH lighting pass order (proposal):**

| Pass | What | Roblox tools | Done when |
|---|---|---|---|
| 0 Style | read the map's style card (28 to 32) and owner rules | — | value key and palette chosen |
| 1 Global | LightingStyle, ClockTime/latitude, Brightness, Ambient/OutdoorAmbient, ColorShifts, Atmosphere, Sky, Exposure | Lighting service, Atmosphere, Sky | gameplay screenshots hit the floor and wall bands ([33](33%20Value%20structure%20fighter%20versus%20background.md)) with no local lights at all |
| 2 Wayfinding | spawn porches (focal frame), pocket entrances (focal frame), main routes (path washes) | SpotLight / SurfaceLight on fixtures | from each spawn, the way to the nearest pocket is the most lit route |
| 3 Gameplay | each pocket gets an **area with focal point** (lamp cluster over the centre); ledges and roof edges get boundary washes (Smash ledge rule) | SpotLights down, SurfaceLight strips | the dummy contrast test passes in every pocket |
| 4 Mood | signs, windows, fire flicker, skyline lights, haze tweaks | PointLight (Shadows off), emissive SurfaceAppearance, ParticleEmitters (non-mesh) | owner review; nothing brighter than heroes in the fight band |
| 5 Post | Bloom, ColorCorrection, SunRays and DoF only as small final trims | post-effects in Lighting | removing any post-effect doesn't break readability |
| 6 Perf | count shadowed lights, verify quality levels | Render stats, MicroProfiler | the budget in [56](56%20Shadow%20and%20light%20budgets%20across%20quality%20levels.md) is met |

**Rules:**
- Every local light needs a visible fixture (motivated light). The owner noticed glowing characters on Gotham; unmotivated light on characters is exactly that problem.
- Write each pass into the map note as a dated line, so later sessions don't undo earlier passes.
- Keep a "global-only" screenshot set from pass 1. If the map fails without local lights, mobile quality levels may fail too.

## Failure checklist
- [ ] Post-processing used to fix a bad global pass.
- [ ] Local lights with no fixture.
- [ ] No lit hierarchy from spawn to pocket.
- [ ] Ledges and drops unlit.
- [ ] Endless mood tweaking that undoes the gameplay pass.
- [ ] Shadows enabled on every decorative light.

## Sources (what was read)
- The Level Design Book: [Lighting](https://book.leveldesignbook.com/process/lighting) (read in full), [D6 lighting](https://book.leveldesignbook.com/process/lighting/d6-lighting) and [Three point lighting](https://book.leveldesignbook.com/process/lighting/three-point).
- Roblox, [Light sources](https://create.roblox.com/docs/effects/light-sources): PointLight, SpotLight, SurfaceLight and shared properties.
- Vault: [Batcave lighting brief](../../SMASH%20Maps/Batcave/07%20Lighting,%20atmosphere,%20colour%20script%20and%20audio.md) (an example of a motivated-light brief).

## Evidence limits
- The pass order is adapted guidance. Its time cost on SMASH maps is unknown.

## Next exercise
Apply passes 1 to 3 to a scratch copy of one Metropolis pocket. Save screenshots after each pass to see what each one adds.

Related: [35 Night lighting that stays readable](35%20Night%20lighting%20that%20stays%20readable.md) · [38 Lighting service properties](38%20Lighting%20service%20properties%20with%20SMASH%20ranges.md) · [45 Local lights](45%20Local%20lights%20range%20120%20and%20shadow%20cost.md) · [INDEX](INDEX.md)
