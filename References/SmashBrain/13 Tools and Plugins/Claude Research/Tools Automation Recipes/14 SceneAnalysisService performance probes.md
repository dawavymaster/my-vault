---
title: "SceneAnalysisService performance probes"
tags: [tools, studio, performance, probes, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# SceneAnalysisService performance probes

## Purpose
Get numbers for memory and rendering cost (triangles, draw calls, animation clip memory, audio memory, script memory, leaked unparented instances) with one scripted call. Then "the lobby got heavier" can be measured instead of guessed.

## Mechanism
`SceneAnalysisService` exposes the data behind Studio's Scene Analysis tool as plain dictionaries. Its methods are:
- `GetTriangleCompositionAsync()`: triangle and draw-call counts per render pass (Opaque, Transparent, Terrain, and others), sourced from StatsService. The root has `Sizes = {Triangles, Drawcalls}`. Passes with zero of both are omitted.
- `GetAnimationMemoryAsync()`: loaded clip memory by asset id. A clip shared by several Animators appears once, with every owner's full path listed. Clips held only by Lua (not parented) are grouped separately.
- `GetAudioMemoryAsync()`, `GetScriptMemoryAsync()`, `GetInstanceCompositionAsync()`.
- `GetUnparentedInstancesAsync()`: instances alive in memory but not in the DataModel, the classic leak signature.

All are `Async`, so they yield. The reference lists their security as None.

## Recipe: a baseline snapshot
```lua
local SAS = game:GetService("SceneAnalysisService")
local function try(f) local ok, r = pcall(f); return ok and r or ("err: " .. tostring(r)) end
local tri = try(function() return SAS:GetTriangleCompositionAsync() end)
local anim = try(function() return SAS:GetAnimationMemoryAsync() end)
local orphan = try(function() return SAS:GetUnparentedInstancesAsync() end)
local passes = {}
if type(tri) == "table" then
    for _, c in tri.Children or {} do passes[c.Name] = c.Sizes end
end
return {
    triangles = type(tri) == "table" and tri.Sizes or tri,
    passes = passes,
    animBytes = type(anim) == "table" and anim.Size or anim,
    animClips = type(anim) == "table" and #(anim.Children or {}) or nil,
    orphanSize = type(orphan) == "table" and orphan.Size or orphan,
}
```
Store the result as JSON in the receipt, along with the context: which datamodel, Edit or Play, camera position, and how many heroes were spawned.

## Applying it to SMASH
- **Lobby budget:** take a snapshot in Play from the spawn, then again after a full skin and VFX showcase. Growth in `orphanSize` after effects end points to VFX pooling or cleanup leaks (track D note on pooling).
- **Ultimates:** take a snapshot before a G cutscene, at its peak (from a test driver), and 5 s after it ends. Animation memory should fall back after the cutscene, unless clips are deliberately cached.
- **Triangle passes:** a jump in the Transparent pass usually means overlapping glow parts or particles. Check it against the non-mesh VFX budget.
- Compare matched captures only (the same spawn, camera and hero count), following the `studio-performance-evidence` skill.

## Failure checklist
- Comparing an Edit snapshot with a Play snapshot.
- A different camera or hero count between runs.
- Treating triangle counts as frame time: use the MicroProfiler or LibMP for time (the `rbx-perf-profiling` skill).
- Reading `Size` from the triangle query, which uses `Sizes` instead.
- Running the probe on the client and assuming the server matches.

## Sources
- [SceneAnalysisService reference](https://create.roblox.com/docs/reference/engine/classes/SceneAnalysisService): raw YAML read 2026-10-25. It covers the method list, dictionary shapes for animation memory and triangle composition, render pass names, the "not in data model" group and security None.
- Studio MCP `skill` schema: lists `rbx-scene-analysis` and `rbx-perf-profiling`.

## Evidence limits
The return shapes of the audio, script and instance queries weren't transcribed. Whether the queries return meaningful data in Edit as well as Play is untested.

## Next exercise
Take the baseline in Play at the lobby spawn, twice, one minute apart, and check run-to-run noise before using any delta as evidence.

Related: [Track P index](INDEX.md) · [04 probes](04%20execute_luau%20read-only%20probe%20library.md) · [C27 profiling additions](../Tools%20Plugins%20Integrations/27%20Roblox%20profiling%20and%20performance%20analytics%20additions%202026.md) · [Profiler capture contract](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/Profiler%20capture%20integration%20contract.md)
