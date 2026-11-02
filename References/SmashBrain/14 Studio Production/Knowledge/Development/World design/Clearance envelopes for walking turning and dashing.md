---
title: "Clearance envelopes for walking turning and dashing"
tags: [development, art, world-design]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Clearance envelopes for walking turning and dashing

Roblox pathfinding uses agent dimensions, and WorldRoot offers shape-based spatial queries. [Navigation parameters](https://create.roblox.com/docs/characters/pathfinding) and [Blockcast API](https://create.roblox.com/docs/reference/engine/classes/WorldRoot).

A SMASH route is not usable merely because a stationary avatar fits inside it. Reserve an envelope for movement, turning, camera behavior and the approved ability's travel. A narrow arch may admit walking but interrupt a sideways dash or hide the character behind the camera's near wall. Use the actual supported hero proportions and current movement behavior when a future implementation is authorized. Historical Q-dash distances are not a substitute for live measurement.

Build a clearance sheet for representative route types: straight corridor, corner, doorway, stair landing and decorative cluster. Distinguish minimum physical passage from comfortable combat space. Two fighters need room to read each other and reposition; a passage that supports one traveling character may still be unsuitable as a major fight location.

The failure case is a broad-looking alley whose ornamental columns create repeated catches at shallow approach angles. Another is a large hero fitting through a doorway only when perfectly centered. For future validation, traverse each route forward, sideways and diagonally, then turn near its boundaries. Compare collision visualization with the visible architecture and record the first obstructing feature. Include camera review and bot navigation as separate checks. A passing navigation mesh cannot certify player comfort, and a smooth player route cannot certify every bot or movement mode. Keep the resulting measurements attached to the kit's placement rules.

Related: [Discipline index](INDEX.md) · [Reserving camera space inside detailed architecture](Reserving%20camera%20space%20inside%20detailed%20architecture.md) · [Vertical routes need readable landing and exit space](Vertical%20routes%20need%20readable%20landing%20and%20exit%20space.md) · [Clutter clusters that leave movement and target silhouettes clear](Clutter%20clusters%20that%20leave%20movement%20and%20target%20silhouettes%20clear.md)

## Sources and evidence scope

- [Roblox - Pathfinding](https://create.roblox.com/docs/characters/pathfinding)
- [Roblox - WorldRoot](https://create.roblox.com/docs/reference/engine/classes/WorldRoot)

<!-- development:bridge -->
## Cross-discipline consequence

[Collision proxies that respect visible openings](../../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Collision%20proxies%20that%20respect%20visible%20openings.md) — Collision simplification must preserve the playable opening for approved motion.
<!-- /development:bridge -->
