---
title: "MOC: Engine & DataModel"
created: "2026-11-03"
type: reference
status: reference
tags:
  - roblox
  - moc
  - engine
---

# MOC: Engine & DataModel

## TL;DR
- Domain hub: 7 topics. Most link into the existing [[000 Home|LihFolk]] reference set; 1 are new gap notes in `Knowledge/02_ENGINE_&_DATAMODEL`.
- Each bullet gives the one-line rule; open the linked note for the full detail.
- Parent: [[Roblox-Dev-Hub]].

## Notes
- [[Services-and-GetService]] *(new)*: Always `game:GetService("Name")`, never `game.Workspace` (CLAUDE.md §2).
- [[Frame Order and RunService Timing|Task Scheduler]]: Frame order: input → PreRender (client) → PreAnimation → PreSimulation → physics → PostSimulation (Heartbeat) → replication.
- [[Task Library Coroutines and Yielding|Task Library]]: `task.wait` / `task.spawn` / `task.defer` / `task.delay` / `task.cancel`. Never legacy `wait`/`spawn`/`delay`.
- [[Replication Rules|Replication Model]]: Server→client: Workspace, ReplicatedStorage, Players/PlayerGui. ServerStorage/ServerScriptService never replicate.
- [[References/LihFolk/03 Architecture and Networking/Network Ownership|Network Ownership]]: Unanchored parts are simulated by an owner: server or one client. Auto-assigned by proximity by default.
- [[Physics Assemblies and Constraints|Physics and Constraints]]: Mover constraints (LinearVelocity, AlignPosition, AlignOrientation, VectorForce) replace deprecated BodyMovers.
- [[Rendering Performance|Rendering Pipeline]]: Lighting tech: Voxel, ShadowMap, Future (Lighting.Technology).

## Adjacent Hubs
- [[MOC-Luau-Core]]
- [[MOC-Networking-Security]]
- [[MOC-UI-UX]]
- [[MOC-Toolchain-DevOps]]
- [[MOC-Game-Systems]]
- [[MOC-Performance]]
- [[MOC-Monetization-Compliance]]
- [[MOC-Community-Resources]]
