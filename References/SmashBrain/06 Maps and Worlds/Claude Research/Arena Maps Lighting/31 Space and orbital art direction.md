---
title: Space and orbital art direction
tags: [maps, watchtower, space, art-direction, lighting, research, track-n]
date: 2026-10-25
---
# Space and orbital art direction

## Purpose
A style card for SMASH's Watchtower (the orbital Justice League station) and any future space arena. In space there's no atmosphere to soften anything, so lighting and readability need a different approach from street maps.

## Mechanism (own words)
- **Physical light in space:**
  - one hard sun;
  - near-black shadows unless there's bounce light;
  - a large, bright Earth that acts as a soft blue fill from one side;
  - no aerial perspective (no haze with distance).
- **Games cheat this.** The Level Design Book's lighting chapter stresses that game lighting picks and chooses physics for drama and clarity. Pure black space shadows would hide fighters.
- **Roblox Sky:**
  - a six-face skybox;
  - SunAngularSize and MoonAngularSize (the moon is clamped to 0 to 60 degrees);
  - StarCount;
  - CelestialBodiesShown;
  - SkyboxOrientation, which can tilt or slowly spin the sky.
- **Roblox Atmosphere:** Density obscures geometry and the skybox seen through it. For space, Atmosphere should be removed or set near zero.

## Application to Smash Universe
**Existing vault state:**
- Deck at elevation 1800.
- ArenaCenter (6000, 1804, -6000), ArenaRadius 210.
- Ring deck from inner radius 130.5 to outer 195.
- 8 orbital spawns.
- ClockTime 0, AmbientTint (0.36, 0.46, 0.57), cool blue.
- A dirty-map reset applies.

**Style card (proposal), "Earthlight Orbital":**

| Aspect | Rule |
|---|---|
| Key light | the sun via ClockTime and GeographicLatitude, angled about 35 to 50 degrees above the deck, warm white |
| Fill | Earth fill as a large, low-brightness bluish **ambient** (OutdoorAmbient cool) plus a few large SurfaceLights on deck edges facing up; space shadows lifted to about 15 to 25 luma, never black |
| Sky | a custom space skybox: stars plus Earth. If Earth is a skybox element, align it with SkyboxOrientation so it sits below the deck horizon on one side. CelestialBodiesShown can stay on for the sun disc |
| Atmosphere | **remove or Density 0** (space). Get depth from scale and value instead |
| Deck materials | brushed metal (metalness 1, roughness 0.4 to 0.5), white panels kept at luma 150 to 180 (not glowing), dark grating for the fight band so heroes pop |
| Accent | Justice League blue-white lights along the ring edge as low-intensity strips; one warm accent (Earth sunrise orange) at the observation window |
| Landmark | the Earth itself (global), the central hall/core (district), docking arms (local) |
| Edges | the ring's outer edge needs the energy barrier plus visible railing. A fall below the deck must be impossible or caught (note 10) |
| Bloom | low: space scenes tempt heavy bloom on the sun and Earth. Owner rule: no blinding glow |

Exact values are in [66 Recipe Watchtower orbital deck](66%20Recipe%20Watchtower%20orbital%20deck.md).

## Failure checklist
- [ ] Pitch-black shadows on the deck's shaded side.
- [ ] Atmosphere left at the default, making space look hazy and blue like Earth's sky.
- [ ] The Earth blooming to white.
- [ ] White deck panels as bright as white costumes.
- [ ] No fall protection beyond the ring edge.
- [ ] Skybox Earth misaligned (floating above the deck or cut by a seam).

## Sources (what was read)
- Roblox docs (read): [Skyboxes](https://create.roblox.com/docs/environment/skybox) (construction, celestial bodies, orientation), [Sky API](https://create.roblox.com/docs/reference/engine/classes/Sky) (MoonAngularSize clamp, StarCount), [Atmospheric effects](https://create.roblox.com/docs/environment/atmosphere) (Density and the skybox).
- The Level Design Book, [Lighting](https://book.leveldesignbook.com/process/lighting): the pick-and-choose nature of game light.
- Vault: [Watchtower](../../SMASH%20Maps/Watchtower.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md).

## Evidence limits
- The current Watchtower Lighting override values beyond AmbientTint weren't read.
- No reference imagery was inspected in this pass.

## Next exercise
Read the Watchtower lighting script in a later Studio session (read-only), compare it with this card, and list the differences.

Related: [66 Recipe Watchtower orbital deck](66%20Recipe%20Watchtower%20orbital%20deck.md) · [40 Sky skybox and celestial bodies](40%20Sky%20skybox%20and%20celestial%20bodies.md) · [10 Edges boundaries and out-of-bounds](10%20Edges%20boundaries%20and%20out-of-bounds.md) · [INDEX](INDEX.md)
