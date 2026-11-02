---
title: Per-map lighting zones and client overrides
tags: [roblox, lighting, zones, client, architecture, research, track-n]
date: 2026-10-25
---
# Per-map lighting zones and client overrides

## Purpose
SMASH keeps every map and the lobby in **one place**, with one global `Lighting` service. Each map's look must therefore be applied per player, on the client, by zone. This note writes down the pattern and its traps so a future lighting change doesn't break another map.

## Mechanism (own words)
**What can and can't change at runtime**
- `LightingStyle` and `PrioritizeLightingQuality` are place-wide and not scriptable, so every zone shares them.
- These are scriptable and can change per player on the client: Ambient, OutdoorAmbient, Brightness, ColorShift, ClockTime, latitude, Exposure, the env scales, ShadowSoftness, plus the properties of Atmosphere, Sky, Clouds and post-effects.
- Post-effects parented to the **camera** affect only that player, which suits zone-specific grading.

**Existing SMASH appliers (vault)**
- `LobbyLighting188`: softer lighting while the player is inside the Hall of Justice grounds (client-only).
- `GothamClient175`: holds Gotham's dark preset and **re-applies it continuously**, because server lighting updates and the test arena kept overwriting it (Decision log).
- The Batcave brief (3.5) defines a **single-applier rule** with a "claim/release" protocol:
  - save the old value only for properties you change;
  - on exit, restore only properties still at your value;
  - test the zone by position minus `MapOffset` at 4 Hz;
  - use a hysteresis margin of 8 studs.
- Kahndaq, Watchtower and others store lighting **attributes** (ClockTime, AmbientTint, FogTint) on the map model.

## Application to Smash Universe
**Recommended pattern (proposal; formalises what's there):**
1. **One client applier module** that owns Lighting writes, with zones registered as data. Each map model carries a `LightingPreset` (attributes or a ModuleScript table) covering:
   - Lighting properties;
   - an Atmosphere table;
   - a Sky reference;
   - a Clouds table;
   - Bloom, ColorCorrection and SunRays tables.
   This matches the existing attribute approach on Kahndaq and Watchtower.
2. **Zone test:** HumanoidRootPart (or camera) position minus MapOffset, checked against the map's box or ArenaRadius, at 4 Hz with hysteresis. The lobby counts as a zone too.
3. **Transitions:** tween numeric properties over 0.5 to 1.0 s on zone change, and swap Sky textures at the midpoint. During match teleports (lobby to arena), apply instantly behind the loading screen ([Loading screen](../../../11%20UI%20and%20UX/SMASH%20Production/Loading%20screen.md)) so players never see the lobby light on the arena.
4. **Claim/release protocol** as in the Batcave brief, so appliers don't fight. Long term, merge GothamClient175, LobbyLighting188 and TutorialClient321 into one applier. That's a code change needing approval.
5. **Server never writes per-map Lighting.** The server keeps a neutral default, and the client override wins. Continuous re-application exists because something on the server overwrote Gotham. Find and stop that writer rather than fighting it every frame.
6. **Cutscene lighting:** ultimate and MVP cutscenes apply their own temporary preset on top, then hand back to the zone applier with "release" semantics.
7. **Audit:** [69](69%20Lighting%20preset%20as%20data%20and%20audit%20script.md) dumps every zone preset for review.

## Failure checklist
- [ ] Two scripts writing Lighting for the same zone.
- [ ] A map preset written on the server, overwriting other players' zones.
- [ ] The lobby's soft light visible on an arena after teleport.
- [ ] Restoring values that another applier changed meanwhile (no claim/release).
- [ ] Sky or Clouds not swapped, so Gotham shows Metropolis clouds.
- [ ] A cutscene preset never released.

## Sources (what was read)
- Roblox, [Post-processing effects](https://create.roblox.com/docs/environment/post-processing-effects): Lighting vs camera parenting.
- Roblox DevForum, [Unified Lighting announcement](https://devforum.roblox.com/t/let-there-be-unified-light-unified-lighting-is-fully-live/3401512): the style properties aren't scriptable.
- Vault: [Batcave lighting brief section 3](../../SMASH%20Maps/Batcave/07%20Lighting,%20atmosphere,%20colour%20script%20and%20audio.md), [Decisions](../../../99%20Vault%20Administration/History/Decisions.md), [Hall of Justice Lobby](../../SMASH%20Maps/Hall%20of%20Justice%20Lobby.md), [Gotham City](../../SMASH%20Maps/Gotham%20City.md), [Code map](../../../08%20Scripting%20and%20APIs/SMASH%20Production/Code%20map.md).

## Evidence limits
- The appliers' code wasn't read in this session; behaviour comes from vault notes.
- The server writer that overwrote Gotham hasn't been identified.

## Next exercise
Read-only grep across all scripts for writes to `Lighting.` and to `Atmosphere`, `Sky` and `BloomEffect` properties. Produce a writer table (script, zone, properties, timing).

Related: [69 Lighting preset as data](69%20Lighting%20preset%20as%20data%20and%20audit%20script.md) · [37 Unified Lighting](37%20Unified%20Lighting%20LightingStyle%20and%20PrioritizeLightingQuality.md) · [38 Lighting service properties](38%20Lighting%20service%20properties%20with%20SMASH%20ranges.md) · [INDEX](INDEX.md)
