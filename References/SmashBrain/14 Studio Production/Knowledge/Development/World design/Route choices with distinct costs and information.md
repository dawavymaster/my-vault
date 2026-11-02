---
title: "Route choices with distinct costs and information"
tags: [development, art, world-design]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Route choices with distinct costs and information

Roblox pathfinding can assign costs to materials or labeled regions. [Official navigation controls](https://create.roblox.com/docs/characters/pathfinding).

For SMASH world design, a route choice should differ in a way a player can understand: distance, exposure, elevation, visibility or maneuvering room. Three paths that look different but have identical tactical consequences add scenery without meaningful choice. Conversely, a hidden severe disadvantage can make the map feel arbitrary. The environment should communicate the tradeoff before the player commits.

Draw a route graph with decision points and visible destinations. Mark where the player can see an opponent, where they lose that information and where routes reconnect. Consider the owner's active bot pace preference: a decorative maze that repeatedly hides all useful targets may undermine the intended continuous fighting even if it is navigable. Bot costs can represent a future implementation choice, but they do not create a good player route by themselves.

The failure case is a side path that seems like cover but ends in a dead pocket with no useful exit. Another is a shortcut so visually hidden that only experienced players understand the map's basic circulation. For future validation, compare first-time and familiar route choices in a low-detail layout. Ask players why they chose each path and record where their expectations were wrong. Review traversal time and exposure separately. Keep proposed route changes distinct from balance decisions about abilities, damage or movement; the map study should reveal consequences for later review rather than silently redefine combat rules.

Related: [Discipline index](INDEX.md) · [Sightline corridors and cover that agree with queries](Sightline%20corridors%20and%20cover%20that%20agree%20with%20queries.md) · [Landmark hierarchy from skyline to local doorway](Landmark%20hierarchy%20from%20skyline%20to%20local%20doorway.md) · [Spawn approaches that reveal choices before exposure](Spawn%20approaches%20that%20reveal%20choices%20before%20exposure.md)

## Sources and evidence scope

- [Roblox - Pathfinding](https://create.roblox.com/docs/characters/pathfinding)
