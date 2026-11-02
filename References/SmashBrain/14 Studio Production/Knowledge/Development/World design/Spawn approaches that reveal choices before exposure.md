---
title: "Spawn approaches that reveal choices before exposure"
tags: [development, art, world-design]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Spawn approaches that reveal choices before exposure

Ray queries can help inspect occlusion, while navigation visualization reveals possible routes. [Raycasting](https://create.roblox.com/docs/workspace/raycasting) and [pathfinding](https://create.roblox.com/docs/characters/pathfinding).

A SMASH spawn approach should orient the player before placing them into an unreadable engagement. Review the first visible landmark, first route choice and first exposed sightline as one sequence. This does not imply adding new spawn protection or changing match rules. The environmental question is whether the player can understand where they are and choose a direction using the scene they can actually see.

Compare alternative approaches for travel distance, cover and information. A route that immediately faces a blank wall wastes the initial view; a route that opens into several long enemy sightlines may create exposure before the player can orient. Small changes in framing, landmark visibility or route separation may improve clarity without altering the approved spawn system.

The failure case is two spawn exits that look equally useful but one quickly becomes a dead end behind decorative geometry. Another is a dramatic landmark positioned behind the player, leaving the initial view ambiguous. For future validation, begin from the actual future spawn camera and record the first movement choice without instructions. Repeat from different spawn locations and hero sizes. Inspect both player perception and the relevant visibility queries, since rendered cover and query cover may differ. Record hesitation, reversal and unexpected exposure. Use those observations to propose a specific layout revision rather than declaring a spawn fair merely because it is geometrically distant from another spawn.

Related: [Discipline index](INDEX.md) · [Sightline corridors and cover that agree with queries](Sightline%20corridors%20and%20cover%20that%20agree%20with%20queries.md) · [Route choices with distinct costs and information](Route%20choices%20with%20distinct%20costs%20and%20information.md) · [World acceptance routes before a detailed art sign-off](World%20acceptance%20routes%20before%20a%20detailed%20art%20sign-off.md)

## Sources and evidence scope

- [Roblox - Raycasting](https://create.roblox.com/docs/workspace/raycasting)
- [Roblox - Pathfinding](https://create.roblox.com/docs/characters/pathfinding)
