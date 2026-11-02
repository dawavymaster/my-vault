---
title: "Horizon construction that survives high viewpoints"
tags: [development, art, world-design]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Horizon construction that survives high viewpoints

Atmospheric effects can blend distant objects, while streaming affects whether scene content is present. [Atmosphere](https://create.roblox.com/docs/environment/atmosphere) and [streaming](https://create.roblox.com/docs/workspace/streaming).

SMASH map edges need a complete composition from ground level, rooftops and cinematic cameras. A low perimeter wall may hide the empty world from a walking player but fail during an elevated G shot. Build a horizon plan with near playable edge, middle-distance context and distant silhouette. Each layer should have a clear scale and visibility purpose.

Avoid using dense fog as the sole solution to missing scenery. It may hide the void while also erasing useful landmarks or changing the intended map atmosphere. A restrained distant mass can establish continuity without reproducing the entire city at foreground detail. Keep its shape consistent with the map identity: Metropolis's optimistic skyline and Gotham's darker vertical forms should not share an unexplained generic backdrop.

The failure case is a cinematic camera revealing the backside of a thin skyline shell, or a horizon that ends abruptly when the player approaches a corner. For future validation, inspect a ring of viewpoints around the arena and several heights, including the approved camera paths. Use a bright diagnostic sky to reveal gaps before judging final lighting. Check the boundary ceiling as well as walls. Record whether each visible element is real geometry, a distant representation or atmosphere, and verify its availability under the intended loading conditions. Completeness is a visual result across viewpoints, not simply a statement that a background model exists.

Related: [Discipline index](INDEX.md) · [Landmark hierarchy from skyline to local doorway](Landmark%20hierarchy%20from%20skyline%20to%20local%20doorway.md) · [Streaming research under the complete-world preference](Streaming%20research%20under%20the%20complete-world%20preference.md) · [Energy barrier walls and ceiling as one readable boundary](Energy%20barrier%20walls%20and%20ceiling%20as%20one%20readable%20boundary.md)

## Sources and evidence scope

- [Roblox - Atmospheric effects](https://create.roblox.com/docs/environment/atmosphere)
- [Roblox - Instance streaming](https://create.roblox.com/docs/workspace/streaming)
