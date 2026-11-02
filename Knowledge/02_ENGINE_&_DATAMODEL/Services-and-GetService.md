---
title: "Services and GetService"
created: "2026-11-03"
type: reference
status: reference
tags:
  - roblox
  - engine
  - services
  - datamodel
---

# Services and GetService

## TL;DR
- Always `game:GetService("Name")`, never `game.Workspace` (CLAUDE.md §2).
- Server-only: ServerScriptService, ServerStorage, [[DataStore Fundamentals|DataStoreService]], HttpService requests.
- Shared: ReplicatedStorage, Players, RunService, [[References/LihFolk/57 API and Concept Atlas/TweenService|TweenService]].

## Detailed Spec & Code
The DataModel (`game`) is the root Instance tree. Services are singletons. `GetService` creates lazily-loaded ones and survives renames. Which side a service runs on determines what belongs in `src/server`, `src/client` and `src/shared` ([[External Tooling - Rojo Wally Selene StyLua|Rojo]] mapping).

Replication rules for each container are in [[Replication Rules|Replication Model]]. Frame callbacks come from RunService ([[Frame Order and RunService Timing|Task Scheduler]]). Physics lives under Workspace ([[Physics Assemblies and Constraints|Physics and Constraints]]). Streaming visibility is governed by [[References/LihFolk/03 Architecture and Networking/Instance Streaming|StreamingEnabled]].

## Related
- Hub: [[MOC-Engine-DataModel]]
- [[Replication Rules|Replication Model]]
- [[Frame Order and RunService Timing|Task Scheduler]]
- [[Physics Assemblies and Constraints|Physics and Constraints]]
- [[References/LihFolk/03 Architecture and Networking/Instance Streaming|StreamingEnabled]]
- [[External Tooling - Rojo Wally Selene StyLua|Rojo]]
- [[DataStore Fundamentals|DataStoreService]]
- [[References/LihFolk/57 API and Concept Atlas/TweenService|TweenService]]
- [[References/LihFolk/09 Gameplay Systems/Pathfinding|PathfindingService]]
- [[MarketplaceService - Engine Reference Card|MarketplaceService]]
