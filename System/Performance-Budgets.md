---
title: Performance Budgets
created: 2026-11-02
type: system
status: active
tags:
  - system
  - performance
  - luau
---

# Performance Budgets

## TL;DR
- Hard limits on frame time/CPU, network, memory, content size and DataStore use.
- Lowest target: mid-range mobile (3 GB RAM); 60 FPS target, never below 30.

Hard limits for all code and content. Check the relevant section when writing or refactoring ([[System/Engineering-Rules#21. Performance Budgets]]). Exceeding a budget needs the user's approval and an ADR ([[Decisions/ADR-Template]]).

Lowest target device: **mid-range mobile (3 GB RAM)** ([[System/Tech-Stack#4. Target Platforms]]).

## 1. Frame Time & CPU
| Metric | Budget |
|---|---|
| Client frame rate | 60 FPS target, never < 30 FPS on min device |
| Client script time per frame | ≤ 4 ms total (MicroProfiler) |
| Server heartbeat | ≥ 55 Hz under full load |
| Server script time per frame | ≤ 8 ms total |
| Single `RenderStepped`/`Heartbeat` handler | ≤ 0.5 ms |
| Per-frame loops | No `GetDescendants`, `FindFirstChild` chains, or table allocation in hot paths; cache references |

## 2. Network Latency & Bandwidth
| Metric | Budget |
|---|---|
| Remote round trip (action → server confirm) | ≤ 150 ms perceived; use client prediction above that |
| Remote fires per player | ≤ 20/s sustained (rate-limited, [[System/Firewall-Security]]) |
| Server → client data per player | ≤ 50 KB/s average |
| Remote payload size | ≤ 1 KB typical, 10 KB max; send ids/deltas, not full tables |
| Replicated instance count change | Batch spawns; ≤ 200 instances per frame |

## 3. Memory
| Metric | Budget |
|---|---|
| Client total memory | ≤ 1,200 MB on mobile (≤ 1,500 MB PC) |
| Client Lua heap | ≤ 150 MB |
| Server total memory | ≤ 3,000 MB at full server |
| Server Lua heap | ≤ 400 MB |
| Leaks | Zero growth across 3 expedition loops ([[System/Memory-Management]]) |

## 4. Content "Bundle" Size
Roblox has no JS bundle; the equivalent is place and asset weight.
| Metric | Budget |
|---|---|
| Place file (`.rbxl`) | ≤ 100 MB |
| Initial join load (to playable) | ≤ 10 s on mobile; stream the rest (`StreamingEnabled`) |
| Part count in a streamed region | ≤ 20,000 |
| Mesh triangles per model | Props ≤ 2k · characters ≤ 10k · hero landmarks ≤ 20k |
| Texture size | ≤ 1024² (UI icons ≤ 512²); 2048² only for hero assets |
| Audio | SFX ≤ 5 s; music streamed, ≤ 3 min loops |
| Script source in `ReplicatedStorage` | Only what clients need; server code stays in `ServerScriptService` |

## 5. Database (DataStore / MemoryStore)
| Metric | Budget |
|---|---|
| DataStore requests | ≤ 50% of Roblox limit (`60 + 10 × players` per min per type) |
| Profile load on join | ≤ 2 s p95; player kept in loading state until done |
| Autosave interval | Every 120–300 s per player, staggered |
| Profile size | ≤ 100 KB (hard limit 4 MB); warn at 50 KB |
| `UpdateAsync` callback | Pure, no yields, ≤ 1 ms |
| MemoryStore ops | ≤ 50% of quota; sorted-map reads paged ≤ 100 items |
| External HTTP | ≤ 250 req/min per server (half of the 500 limit), [[Integrations/API-Standards]] |

## 6. How to Verify
- MicroProfiler and Developer Console (Memory, Network, Scripts tabs) in Studio playtests.
- Test with Studio device emulation for min device.
- Record measured values in the feature's PR/commit or [[QA/Playtest-Checklist]].

## Related
- [[System/Memory-Management]] · [[System/DataStore-Protocol]] · [[Assets/Naming-Conventions]]

## LihFolk References
- [[Performance Fundamentals]]
- [[Network Bandwidth Budgets and Measuring Them]]
- [[Memory Budgets and Leaks]]
- [[Mobile and Low-End Optimization]]
