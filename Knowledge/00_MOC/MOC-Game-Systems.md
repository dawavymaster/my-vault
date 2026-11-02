---
title: "MOC: Game Systems & Algorithms"
created: "2026-11-03"
type: reference
status: reference
tags:
  - roblox
  - moc
  - game-systems
---

# MOC: Game Systems & Algorithms

## TL;DR
- Domain hub: 7 topics. Most link into the existing [[000 Home|LihFolk]] reference set; 0 are new gap notes in `Knowledge/06_GAME_SYSTEMS_&_ALGORITHMS`.
- Each bullet gives the one-line rule; open the linked note for the full detail.
- Parent: [[Roblox-Dev-Hub]].

## Notes
- [[DataStore Fundamentals|DataStoreService]]: Max 4 MB per key; key name ≤ 50 chars; values are JSON-able or Buffer Library buffers.
- [[Session Locking and Profile Libraries|Session Locking]]: One server "owns" a player's data key at a time; others must wait or steal after timeout.
- [[Hitboxes and Hit Detection|Hitbox Detection]]: Options: spatial queries (`GetPartBoundsInBox`, `GetPartsInPart`), raycasts/shapecasts, or Touched (unreliable).
- [[Spatial Queries|Raycasting]]: `workspace:Raycast(origin, direction, params)` → `RaycastResult?` (Instance, Position, Normal, Material, Distance).
- [[References/LihFolk/09 Gameplay Systems/Pathfinding|PathfindingService]]: `PathfindingService:CreatePath({AgentRadius, AgentHeight, AgentCanJump, Costs})` → `path:ComputeAsync(a, b)`.
- [[Behaviour Trees Utility AI and State Machines for NPCs|Behavior Trees]]: Tree of nodes returning Success / Failure / Running; ticked at a fixed rate.
- [[Procedural World Generation|Procedural Generation]]: `math.noise(x, y, z)` = Perlin in [-1, 1]; layer octaves for fBm terrain.

## Adjacent Hubs
- [[MOC-Luau-Core]]
- [[MOC-Engine-DataModel]]
- [[MOC-Networking-Security]]
- [[MOC-UI-UX]]
- [[MOC-Toolchain-DevOps]]
- [[MOC-Performance]]
- [[MOC-Monetization-Compliance]]
- [[MOC-Community-Resources]]
