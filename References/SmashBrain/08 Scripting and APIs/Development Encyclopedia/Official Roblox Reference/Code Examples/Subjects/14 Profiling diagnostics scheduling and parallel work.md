---
title: "14 Profiling diagnostics scheduling and parallel work"
tags: [index, roblox-reference, code-archive]
date: 2026-10-17
status: imported-example-catalog
reviewed: false
implementation: false
---

# 14 Profiling diagnostics scheduling and parallel work

Read for diagnostics, task scheduling, parallel work and profiler annotations. Code that runs does not prove a performance improvement or thread-safety assumption.

These are imported documentation fragments, not reviewed implementations. Capture a baseline and worst-frame workload; separate pure logic tests from engine scheduling, device cost and multiplayer evidence.

Before adapting: [security, context and API use contract](../../../../../90%20Research%20Archive/Campaigns/Roblox%20Development%20Encyclopedia%202026-10-17/Using%20the%20API%20and%20code%20archive.md) · [archive rules and licenses](../README.md). No sample in this catalog was executed or syntax-checked.

## Context groups

58 unique files are reachable through 60 source occurrences in 17 documentation pages. The ordinal counts **all** fenced blocks in that source document, not just Lua blocks. Shared bodies reuse one file and retain every occurrence in their sidecar.

### luau/native-code-gen.md

[Read the containing document](../../Documents/luau/native-code-gen.md) before combining or changing these fragments.

- [Fence 3 — 11 lines](../Snippets/04/native-code-gen--04d9cba7ad6fb46aa5a0.luau) · [all provenance](../Snippets/04/native-code-gen--04d9cba7ad6fb46aa5a0.provenance.json) — Use type annotations

### performance-optimization/identify.md

[Read the containing document](../../Documents/performance-optimization/identify.md) before combining or changing these fragments.

- [Fence 1 — 8 lines](../Snippets/13/identify--1315303b6316fa517f8e.luau) · [all provenance](../Snippets/13/identify--1315303b6316fa517f8e.provenance.json) — Load times

### performance-optimization/improve.md

[Read the containing document](../../Documents/performance-optimization/improve.md) before combining or changing these fragments.

- [Fence 3 — 6 lines](../Snippets/c1/improve--c1c19e3da5ffa096994d.luau) · [all provenance](../Snippets/c1/improve--c1c19e3da5ffa096994d.provenance.json) — Other common problems

### performance-optimization/microprofiler/index.md

[Read the containing document](../../Documents/performance-optimization/microprofiler/index.md) before combining or changing these fragments.

- [Fence 1 — 12 lines](../Snippets/be/index--bec1d6f32d1e895ea5e8.luau) · [all provenance](../Snippets/be/index--bec1d6f32d1e895ea5e8.provenance.json) — Custom script profiles

### performance-optimization/microprofiler/use-microprofiler.md

[Read the containing document](../../Documents/performance-optimization/microprofiler/use-microprofiler.md) before combining or changing these fragments.

- [Fence 1 — 19 lines](../Snippets/99/use-microprofiler--990395f6cead8d1653f7.luau) · [all provenance](../Snippets/99/use-microprofiler--990395f6cead8d1653f7.provenance.json) — Create troubleshooting labels
- [Fence 2 — 19 lines](../Snippets/1b/use-microprofiler--1ba4f766c9004ef4a3a7.luau) · [all provenance](../Snippets/1b/use-microprofiler--1ba4f766c9004ef4a3a7.provenance.json) — Create troubleshooting labels

### reference/engine/classes/LogService.md

[Read the containing document](../../Documents/reference/engine/classes/LogService.md) before combining or changing these fragments.

- [Fence 1 — 4 lines](../Snippets/82/logservice--828e55de23f7b8c40abc.luau) · [all provenance](../Snippets/82/logservice--828e55de23f7b8c40abc.provenance.json) — Template Syntax
- [Fence 2 — 9 lines](../Snippets/b2/logservice--b2968c8f4406449183e2.luau) · [all provenance](../Snippets/b2/logservice--b2968c8f4406449183e2.provenance.json) — Context Values
- [Fence 3 — 9 lines](../Snippets/b0/logservice--b04def61efb74dbc6709.luau) · [all provenance](../Snippets/b0/logservice--b04def61efb74dbc6709.provenance.json) — LogService:Error
- [Fence 4 — 4 lines](../Snippets/ac/logservice--acf8317224ab06ea557d.luau) · [all provenance](../Snippets/ac/logservice--acf8317224ab06ea557d.provenance.json) — LogService:GetLogger
- [Fence 5 — 4 lines](../Snippets/78/logservice--78de12d3fdfa57fdd3d4.luau) · [all provenance](../Snippets/78/logservice--78de12d3fdfa57fdd3d4.provenance.json) — LogService:Info
- [Fence 6 — 3 lines](../Snippets/ac/logservice--ac42bbc218bae0bca594.luau) · [all provenance](../Snippets/ac/logservice--ac42bbc218bae0bca594.provenance.json) — LogService:Log
- [Fence 7 — 4 lines](../Snippets/64/logservice--645390e54055705a5ef2.luau) · [all provenance](../Snippets/64/logservice--645390e54055705a5ef2.provenance.json) — LogService:Output
- [Fence 8 — 4 lines](../Snippets/55/logservice--5532eb0665af99e1335b.luau) · [all provenance](../Snippets/55/logservice--5532eb0665af99e1335b.provenance.json) — LogService:Warn
- [Fence 9 — 13 lines](../Snippets/e6/logservice--e689de325ccc6309ee9e.luau) · [all provenance](../Snippets/e6/logservice--e689de325ccc6309ee9e.provenance.json) — LogService.MessageOut

### reference/engine/classes/Logger.md

[Read the containing document](../../Documents/reference/engine/classes/Logger.md) before combining or changing these fragments.

- [Fence 1 — 9 lines](../Snippets/46/logger--465a91540478bb796413.luau) · [all provenance](../Snippets/46/logger--465a91540478bb796413.provenance.json) — Logger
- [Fence 2 — 6 lines](../Snippets/77/logger--771216a6c02e15a56bb1.luau) · [all provenance](../Snippets/77/logger--771216a6c02e15a56bb1.provenance.json) — Logger:GetLogger
- [Fence 3 — 5 lines](../Snippets/a5/logger--a575f652a4bb316bd2ce.luau) · [all provenance](../Snippets/a5/logger--a575f652a4bb316bd2ce.provenance.json) — Logger:Output
- [Fence 4 — 5 lines](../Snippets/46/logger--466d1e2f588429df772d.luau) · [all provenance](../Snippets/46/logger--466d1e2f588429df772d.provenance.json) — Logger:Info
- [Fence 5 — 5 lines](../Snippets/65/logger--6562352bf73ff5e59790.luau) · [all provenance](../Snippets/65/logger--6562352bf73ff5e59790.provenance.json) — Logger:Warn
- [Fence 6 — 5 lines](../Snippets/60/logger--6099fd76ac3abb5197d0.luau) · [all provenance](../Snippets/60/logger--6099fd76ac3abb5197d0.provenance.json) — Logger:Error
- [Fence 7 — 4 lines](../Snippets/84/logger--84b7e90fdee393f51ae0.luau) · [all provenance](../Snippets/84/logger--84b7e90fdee393f51ae0.provenance.json) — Logger:Log
- [Fence 8 — 10 lines](../Snippets/58/logger--58c18829ac68d1bc58dc.luau) · [all provenance](../Snippets/58/logger--58c18829ac68d1bc58dc.provenance.json) — Logger.MessageOut

### reference/engine/classes/RunService.md

[Read the containing document](../../Documents/reference/engine/classes/RunService.md) before combining or changing these fragments.

- [Fence 1 — 8 lines](../Snippets/cf/runservice--cff171baa33aa701e11f.luau) · [all provenance](../Snippets/cf/runservice--cff171baa33aa701e11f.provenance.json) — Name
- [Fence 2 — 7 lines](../Snippets/98/runservice--9861751ab2197fa44337.luau) · [all provenance](../Snippets/98/runservice--9861751ab2197fa44337.provenance.json) — Priority

### reference/engine/classes/SceneAnalysisService.md

[Read the containing document](../../Documents/reference/engine/classes/SceneAnalysisService.md) before combining or changing these fragments.

- [Fence 1 — 21 lines](../Snippets/c4/sceneanalysisservice--c4cb3d93e9c6213c2777.luau) · [all provenance](../Snippets/c4/sceneanalysisservice--c4cb3d93e9c6213c2777.provenance.json) — Example
- [Fence 2 — 22 lines](../Snippets/e2/sceneanalysisservice--e2746ca642cbfa8139f5.luau) · [all provenance](../Snippets/e2/sceneanalysisservice--e2746ca642cbfa8139f5.provenance.json) — Example
- [Fence 3 — 16 lines](../Snippets/f3/sceneanalysisservice--f3d8973738d6da969eaa.luau) · [all provenance](../Snippets/f3/sceneanalysisservice--f3d8973738d6da969eaa.provenance.json) — Example
- [Fence 4 — 20 lines](../Snippets/90/sceneanalysisservice--901fc70ff0ffd7808db7.luau) · [all provenance](../Snippets/90/sceneanalysisservice--901fc70ff0ffd7808db7.provenance.json) — Example
- [Fence 5 — 10 lines](../Snippets/6c/sceneanalysisservice--6c4deb139a44f7817ae9.luau) · [all provenance](../Snippets/6c/sceneanalysisservice--6c4deb139a44f7817ae9.provenance.json) — Example
- [Fence 6 — 14 lines](../Snippets/a8/sceneanalysisservice--a871fd4d9f5ff0759bec.luau) · [all provenance](../Snippets/a8/sceneanalysisservice--a871fd4d9f5ff0759bec.provenance.json) — Example

### reference/engine/classes/StudioTestService.md

[Read the containing document](../../Documents/reference/engine/classes/StudioTestService.md) before combining or changing these fragments.

- [Fence 1 — 12 lines](../Snippets/ea/studiotestservice--ea0771ef79f775bdee0a.luau) · [all provenance](../Snippets/ea/studiotestservice--ea0771ef79f775bdee0a.provenance.json) — StudioTestService
- [Fence 2 — 10 lines](../Snippets/c7/studiotestservice--c77f4c1abef8cfc66497.luau) · [all provenance](../Snippets/c7/studiotestservice--c77f4c1abef8cfc66497.provenance.json) — StudioTestService
- [Fence 3 — 7 lines](../Snippets/99/studiotestservice--992a34c8ff7805bdf221.luau) · [all provenance](../Snippets/99/studiotestservice--992a34c8ff7805bdf221.provenance.json) — StudioTestService

### reference/engine/datatypes/SharedTable.md

[Read the containing document](../../Documents/reference/engine/datatypes/SharedTable.md) before combining or changing these fragments.

- [Fence 1 — 1 lines](../Snippets/51/sharedtable--518c4d41e42cf77ba8c7.luau) · [all provenance](../Snippets/51/sharedtable--518c4d41e42cf77ba8c7.provenance.json) — SharedTable.new
- [Fence 2 — 11 lines](../Snippets/fc/sharedtable--fc3168c9cd3f00dfad63.luau) · [all provenance](../Snippets/fc/sharedtable--fc3168c9cd3f00dfad63.provenance.json) — SharedTable.new
- [Fence 3 — 5 lines](../Snippets/4c/sharedtable--4c74f762dcef72306e7e.luau) · [all provenance](../Snippets/4c/sharedtable--4c74f762dcef72306e7e.provenance.json) — SharedTable.clear
- [Fence 4 — 9 lines](../Snippets/23/sharedtable--23eec5432e04775a7259.luau) · [all provenance](../Snippets/23/sharedtable--23eec5432e04775a7259.provenance.json) — SharedTable.increment
- [Fence 5 — 5 lines](../Snippets/70/sharedtable--70a23225e620f39a988f.luau) · [all provenance](../Snippets/70/sharedtable--70a23225e620f39a988f.provenance.json) — SharedTable.isFrozen
- [Fence 6 — 5 lines](../Snippets/ac/sharedtable--acd344690befdc212359.luau) · [all provenance](../Snippets/ac/sharedtable--acd344690befdc212359.provenance.json) — SharedTable.size
- [Fence 7 — 4 lines](../Snippets/66/sharedtable--66d62ff7aa35b9f75e0c.luau) · [all provenance](../Snippets/66/sharedtable--66d62ff7aa35b9f75e0c.provenance.json) — SharedTable.update

### reference/engine/libraries/coroutine.md

[Read the containing document](../../Documents/reference/engine/libraries/coroutine.md) before combining or changing these fragments.

- [Fence 1 — 14 lines](../Snippets/17/coroutine--17d5969d14c875ef7f43.luau) · [all provenance](../Snippets/17/coroutine--17d5969d14c875ef7f43.provenance.json) — Using Coroutines
- [Fence 2 — 12 lines](../Snippets/c6/coroutine--c60e16215ae1952e1675.luau) · [all provenance](../Snippets/c6/coroutine--c60e16215ae1952e1675.provenance.json) — Wrapping Coroutines
- [Fence 3 — 9 lines](../Snippets/6c/coroutine--6c163442afdaa36891a4.luau) · [all provenance](../Snippets/6c/coroutine--6c163442afdaa36891a4.provenance.json) — Producer Pattern Example
- [Fence 4 — 12 lines](../Snippets/df/coroutine--df50fbb136f2af6547f0.luau) · [all provenance](../Snippets/df/coroutine--df50fbb136f2af6547f0.provenance.json) — Producer Pattern Example
- [Fence 5 — 12 lines](../Snippets/d7/coroutine--d7f8b4cfafd4dbd9913e.luau) · [all provenance](../Snippets/d7/coroutine--d7f8b4cfafd4dbd9913e.provenance.json) — Producer Pattern Example

### reference/engine/libraries/debug.md

[Read the containing document](../../Documents/reference/engine/libraries/debug.md) before combining or changing these fragments.

- [Fence 1 — 10 lines](../Snippets/23/debug--23749d2efe2844191eb8.luau) · [all provenance](../Snippets/23/debug--23749d2efe2844191eb8.provenance.json) — debug.traceback
- [Fence 2 — 10 lines](../Snippets/23/debug--23749d2efe2844191eb8.luau) · [all provenance](../Snippets/23/debug--23749d2efe2844191eb8.provenance.json) — debug.traceback
- [Fence 3 — 7 lines](../Snippets/40/debug--407d0da998686a9c8c17.luau) · [all provenance](../Snippets/40/debug--407d0da998686a9c8c17.provenance.json) — debug.info
- [Fence 4 — 11 lines](../Snippets/c2/debug--c214f753496bb8f2c163.luau) · [all provenance](../Snippets/c2/debug--c214f753496bb8f2c163.provenance.json) — debug.info
- [Fence 5 — 7 lines](../Snippets/40/debug--407d0da998686a9c8c17.luau) · [all provenance](../Snippets/40/debug--407d0da998686a9c8c17.provenance.json) — debug.info

### reference/engine/libraries/task.md

[Read the containing document](../../Documents/reference/engine/libraries/task.md) before combining or changing these fragments.

- [Fence 1 — 5 lines](../Snippets/eb/task--ebd5f1fcfc85e31772aa.luau) · [all provenance](../Snippets/eb/task--ebd5f1fcfc85e31772aa.provenance.json) — task.cancel

### scripting/multithreading.md

[Read the containing document](../../Documents/scripting/multithreading.md) before combining or changing these fragments.

- [Fence 4 — 47 lines](../Snippets/18/multithreading--18468f6773f20e712b4b.luau) · [all provenance](../Snippets/18/multithreading--18468f6773f20e712b4b.provenance.json) — Server-side raycasting validation
- [Fence 5 — 82 lines](../Snippets/c0/multithreading--c07085c0a5b8ba389f0c.luau) · [all provenance](../Snippets/c0/multithreading--c07085c0a5b8ba389f0c.provenance.json) — Server-side procedural terrain generation

### scripting/scheduler.md

[Read the containing document](../../Documents/scripting/scheduler.md) before combining or changing these fragments.

- [Fence 1 — 7 lines](../Snippets/03/scheduler--03d6a5de5a96e83b9a90.luau) · [all provenance](../Snippets/03/scheduler--03d6a5de5a96e83b9a90.provenance.json) — task.spawn()
- [Fence 2 — 4 lines](../Snippets/f3/scheduler--f3c0c3c3298f876d0760.luau) · [all provenance](../Snippets/f3/scheduler--f3c0c3c3298f876d0760.provenance.json) — task.defer()
- [Fence 3 — 3 lines](../Snippets/f7/scheduler--f7d1adfec8d38840af00.luau) · [all provenance](../Snippets/f7/scheduler--f7d1adfec8d38840af00.provenance.json) — task.delay()
- [Fence 4 — 2 lines](../Snippets/40/scheduler--40fb089e161579939620.luau) · [all provenance](../Snippets/40/scheduler--40fb089e161579939620.provenance.json) — task.wait()

### scripting/transparent-batching.md

[Read the containing document](../../Documents/scripting/transparent-batching.md) before combining or changing these fragments.

- [Fence 1 — 7 lines](../Snippets/d7/transparent-batching--d76121ac31afdfef3896.luau) · [all provenance](../Snippets/d7/transparent-batching--d76121ac31afdfef3896.provenance.json) — Use concurrent calls
- [Fence 2 — 27 lines](../Snippets/92/transparent-batching--92d08f868d5fb720753f.luau) · [all provenance](../Snippets/92/transparent-batching--92d08f868d5fb720753f.provenance.json) — Use concurrent calls

## Related responsibilities

[All subjects](../README.md) · [Instances events and lifecycle](03%20Instances%20events%20and%20lifecycle.md) · [Networking authority and security](09%20Networking%20authority%20and%20security.md) · [Studio tools plugins and asset pipeline](15%20Studio%20tools%20plugins%20and%20asset%20pipeline.md)

