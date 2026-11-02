---
title: "MOC: Performance Optimization & Profiling"
created: "2026-11-03"
type: reference
status: reference
tags:
  - roblox
  - moc
  - performance
---

# MOC: Performance Optimization & Profiling

## TL;DR
- Domain hub: 6 topics. Most link into the existing [[000 Home|LihFolk]] reference set; 0 are new gap notes in `Knowledge/07_PERFORMANCE_OPTIMIZATION_&_PROFILING`.
- Each bullet gives the one-line rule; open the linked note for the full detail.
- Parent: [[Roblox-Dev-Hub]].

## Notes
- [[Parallel Luau and Actors|Parallel Luau]]: Scripts under an `Actor` can run in parallel; `task.desynchronize()` enters parallel phase.
- [[MicroProfiler Guide|MicroProfiler]]: Toggle: Ctrl+Alt+F6 (client) / Developer Console → MicroProfiler (server dumps).
- [[Memory Budgets and Leaks|Memory Categories]]: Developer Console → Memory: CoreMemory vs PlaceMemory (Instances, LuaHeap, PhysicsParts, GraphicsTexture, Sounds…).
- [[References/LihFolk/03 Architecture and Networking/Instance Streaming|StreamingEnabled]]: Client only receives Workspace content near the player (`StreamingTargetRadius` / `StreamingMinRadius`).
- [[Object Pooling|Object Pooling]]: Reuse Instances (bullets, VFX, UI rows) instead of Clone/Destroy each time.
- [[Events Signals and Connections|Connection Cleanup]]: Every `:Connect` returns an RBXScriptConnection, so `:Disconnect()` it when the owner dies.

## Adjacent Hubs
- [[MOC-Luau-Core]]
- [[MOC-Engine-DataModel]]
- [[MOC-Networking-Security]]
- [[MOC-UI-UX]]
- [[MOC-Toolchain-DevOps]]
- [[MOC-Game-Systems]]
- [[MOC-Monetization-Compliance]]
- [[MOC-Community-Resources]]
