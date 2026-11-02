---
title: "Atmospheric depth without erasing navigation cues"
tags: [development, art, world-design]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Atmospheric depth without erasing navigation cues

Atmosphere exposes density, distance blending, haze and color controls. [Roblox atmospheric effects](https://create.roblox.com/docs/environment/atmosphere).

SMASH atmosphere should create depth between playable space, surrounding architecture and distant skyline. It should not make important opponents or landmarks disappear at normal engagement distances. Establish a visibility hierarchy first: nearby fighters need strong separation, mid-distance routes need recognizable form, and distant context can blend more softly. Tune the atmosphere against those roles rather than against one picturesque camera angle.

Use representative map palettes during review. Dusty Kahndaq can support warm distance haze, while Gotham's night scene needs careful value separation without making characters glow. Metropolis should preserve its bright optimistic identity. These are art-direction constraints, not a request to alter current lighting. Compare the same landmark at multiple distances and against both sky and building backgrounds.

The failure case is a cinematic-looking haze that hides a flank route or makes a dark opponent merge with the far wall. Another is distant geometry abruptly appearing because atmosphere was used to conceal a content-presence problem. For future validation, create a distance ladder of recognizable silhouettes and inspect from actual player heights. Review with representative VFX active because additive effects can change perceived contrast. Record the first distance where a required cue becomes unreliable. If a visibility issue comes from missing streamed content or excessive material darkness, fix that category separately instead of continually compensating through atmosphere.

Related: [Discipline index](INDEX.md) · [Landmark hierarchy from skyline to local doorway](Landmark%20hierarchy%20from%20skyline%20to%20local%20doorway.md) · [Streaming research under the complete-world preference](Streaming%20research%20under%20the%20complete-world%20preference.md) · [Dark-map character separation without glowing avatars](Dark-map%20character%20separation%20without%20glowing%20avatars.md)

## Sources and evidence scope

- [Roblox - Atmospheric effects](https://create.roblox.com/docs/environment/atmosphere)
