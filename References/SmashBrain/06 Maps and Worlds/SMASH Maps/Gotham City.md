---
title: Gotham City
tags: [maps, gotham]
---
# Gotham City

## Concept and style
A dark, wet, gritty night street with an Injustice / Arkham feel. The owner wants high-detail, weathered Blender meshes, not blocky part-built props or flat sprites. Fictional brands only (Wayne Enterprises is allowed). No gore and no vehicles.

## Placement
Pre-placed at (0, 0, -6000) with `MapOffset` set. The Workspace model is `GothamCity`, with the attributes `Gotham175`, `District179`, `ArenaCenter` and `ArenaRadius`.

## Layout
- The layout data is in `ReplicatedStorage.SpiderCombat.GothamLayout175`. It is JSON split across Payload0..8 and holds the colliders, spawns, street lights and arena radius.
- Landmarks: the Bat-Signal, a construction crane, gargoyles, a Wayne building and a store (see `Blender/Gotham182/Landmarks` and `Buildings`).
- Revision 179 ("Narrows") made the physics match the Blender architecture: doorways are real gaps in the collision.

## Spawns and boundary
- `GothamCity.Spawns` holds Spawn01..N parts, each facing the arena centre.
- The boundary is the circular `ArenaRadius`, with border pieces from `Gotham182/Border`.

## Lighting and atmosphere
- Street lights are PointLights with no shadows, range capped at 60.
- Lighting is held dark the whole time you are inside Gotham, including the test arena: Ambient (20, 23, 27), Exposure -0.2, Brightness 0.85.
- Rain and wet streets are part of the look.

## Special systems: client geometry
- `GothamGeometry175` rebuilds the Blender meshes on the client from compact binary data (`GothamMeshes175`, `GothamMeshes179`).
  - Pieces that have a baked template come from `GothamBaked185` through `GothamBakeIndex185`, which maps a geometry hash to `GKnnnn`.
- It builds once and keeps the result. Every position goes through `G.Offset`, which is the map's `MapOffset`.
- `GothamArena175.Template()` builds the server-side model: invisible collision parts, spawns and street lights. The model uses Persistent streaming.

## Asset folders and pipeline
`Blender/Gotham182/` is built with headless Blender:
- `Buildings/`, `Landmarks/`, `Street/`, `Trash/` (litter clusters), `Border/`.
- `bake/`: `bake_obj.py` and `receiver.py`, which produce `GothamBakeIndex185.lua`.
- The props reuse `Blender/props_lib.py` and the Litter181 weathering routine.

## History
- 2026-10-10: all 1,982 baked meshes were re-uploaded.
- Revision 188: Gotham moved to its MapOffset slot, so the client geometry now adds `G.Offset`.
- Revision 179: Narrows collision rework.

## Notes for future work
- If the map moves, the client must rebuild with the new `G.Offset`.
- Keep the dark lighting override in sync with the Lighting module when changing the lobby or global lighting.

Related: [Map placement and loading](Map%20placement%20and%20loading.md), [Metropolis](Metropolis.md), [Maps](INDEX.md)


## Research session 6 — 2026-10-15

[Night-city composition and arena readability](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/Studies/Night%20city%20composition%20and%20arena%20map%20readability.md) studies sixteen city-showcase samples and proposes modelling, lighting and collision checks. Seller performance claims are unverified. No vehicles, fictional branding and current map baseline remain intact. No asset pack acquired or live change made.
