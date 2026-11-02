---
title: "Engine Quirks"
created: "2026-11-03"
type: reference
status: reference
tags:
  - roblox
  - community
  - community
  - gotchas
---

# Engine Quirks

## TL;DR
- Deferred signal behavior (Workspace.SignalBehavior): handlers run later in the frame, not instantly.
- `Touched` is physics-driven and unreliable for hit detection; `WaitForChild` is required under streaming.
- Server `BindToClose` has ~30 s total; DataStore writes to the same key throttle (~6 s cooldown).

## Detailed Spec & Code
A living list of behaviors that surprise developers. Each one links to the system it affects:
- Deferred events change ordering assumptions in [[Task Library Coroutines and Yielding|Task Library]] and [[Events Signals and Connections|Connection Cleanup]].
- [[References/LihFolk/03 Architecture and Networking/Network Ownership|Network Ownership]] handoffs cause projectile stutter and false positives in [[Exploits and Anti-Cheat|Anti Cheat Patterns]].
- [[References/LihFolk/57 API and Concept Atlas/CanvasGroup|CanvasGroup]] blurs at large sizes. [[References/LihFolk/57 API and Concept Atlas/UnreliableRemoteEvent|UnreliableRemoteEvent]] payloads over the limit are silently dropped.
- [[References/LihFolk/03 Architecture and Networking/Instance Streaming|StreamingEnabled]] removes parts out from under client scripts.
- [[Session Locking and Profile Libraries|Session Locking]] and [[DataStore Fundamentals|DataStoreService]] key cooldowns interact on fast rejoin.
- No `__gc` on tables in Luau ([[Luau Garbage Collection and the Memory Model|Garbage Collection]]).

Report new ones on [[DevForum]].

## Related
- Hub: [[MOC-Community-Resources]]
- [[Task Library Coroutines and Yielding|Task Library]]
- [[Events Signals and Connections|Connection Cleanup]]
- [[References/LihFolk/03 Architecture and Networking/Network Ownership|Network Ownership]]
- [[Exploits and Anti-Cheat|Anti Cheat Patterns]]
- [[References/LihFolk/57 API and Concept Atlas/CanvasGroup|CanvasGroup]]
- [[References/LihFolk/57 API and Concept Atlas/UnreliableRemoteEvent|UnreliableRemoteEvent]]
- [[References/LihFolk/03 Architecture and Networking/Instance Streaming|StreamingEnabled]]
- [[Session Locking and Profile Libraries|Session Locking]]
- [[DataStore Fundamentals|DataStoreService]]
- [[Luau Garbage Collection and the Memory Model|Garbage Collection]]
- [[DevForum]]
