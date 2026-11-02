---
title: Map performance measurement protocol
tags: [roblox, performance, measurement, profiling, protocol, research, track-n]
date: 2026-10-25
---
# Map performance measurement protocol

## Purpose
A repeatable way to measure a SMASH map's cost (frame time, draw calls, triangles, memory, load time) under matched conditions, so optimisation claims rest on numbers, as the project's studio-performance-evidence rule requires.

## Mechanism (own words)
**The Level Design Book.** Profile first, never optimise on a hunch. Ask early about target platform, level size, density, openness and camera.

**Roblox's docs, by category: frame rate (compute), memory, load time**

*Client frame rate*
- Shift+F5 for the stats summary; Shift+F2 for Render stats (draw calls, triangles).
- The MicroProfiler shows frames over 16.67 ms.
- Studio numbers are skewed, so use the client.
- Set graphics to manual high to remove the frame-rate manager's effect.

*Client memory*
- Developer Console (F9), Memory tab, PlaceMemory labels: `GraphicsMeshParts`, `GraphicsTexture`, `Sounds`.
- Investigate if the crash rate rises above about 2 to 3 %.

*Scene Analysis* (Studio, Window → Performance Summary)
- Treemaps for script memory, instance composition, audio, animation memory and triangles.
- It spots surprises such as 25,000 particle emitters.

*Load time*
- Stopwatch, or a `game.Loaded` timing script in ReplicatedFirst.
- Studio's "Print Join Size Breakdown" lists the top instances by size.
- Watch for free models with hidden scripts that spawn thousands of instances.

*Baseline device*
- Pick one, test throughout development, and set limits from it. The docs' example is staying under about 1,000 draw calls and 1,000,000 triangles on the chosen device.

*Server*
- Heartbeat is capped at 60, and server memory should stay below 50 %.

## Application to Smash Universe
**SMASH map perf capture card (proposal):**

| Field | How |
|---|---|
| Build | place version, map revision (e.g. Metro 188, Kahndaq 196) |
| Device | baseline phone model, OS, Roblox graphics mode (manual level N) |
| Views | the same 8 gameplay views as the visual review ([16](16%20Spatial%20composition%20over%20shot%20composition.md)) plus the heaviest roof view |
| Scenario A | empty map, local player only |
| Scenario B | 6 fighters (bots) brawling in the densest pocket, no ultimates |
| Scenario C | B plus 2 simultaneous G ultimates |
| Per view or scenario | FPS (Shift+F5), draw calls and triangles (Shift+F2), frame time p50/p95 from a 20 s MicroProfiler dump |
| Memory | F9 PlaceMemory: GraphicsMeshParts, GraphicsTexture, total, in the lobby and after entering the map |
| Load | lobby join time (stopwatch, 3 runs) and lobby-to-arena reveal time |
| Lighting flags | LightingStyle, PrioritizeLightingQuality, shadowed light count in view |

**Rules:**
1. **Matched captures only.** Same device, quality level, view and scenario when comparing before and after.
2. **Report raw numbers and the conditions.** No "it's faster now" without them.
3. **Map cost leaves VFX headroom.** Scenario C must hold the target fps. If A is already near the limit, the map is too heavy.
4. **Studio is for finding problems.** The client on the device decides.
5. Record results in the map note and failures in [Open issues](../../../99%20Vault%20Administration/History/Open%20issues.md).

## Failure checklist
- [ ] Frame-rate measured in Studio.
- [ ] Different views or quality levels compared.
- [ ] No fight scenario (empty-map numbers only).
- [ ] No baseline device chosen.
- [ ] Optimisation claimed without a before and after.
- [ ] Load time never measured after adding a big asset.

## Sources (what was read)
- Roblox: [Identify performance issues](https://create.roblox.com/docs/performance-optimization/identify) (read client, server, memory, load sections), [Design for performance](https://create.roblox.com/docs/performance-optimization/design) (baseline device, 1,000 / 1,000,000 example), [Scene Analysis](https://create.roblox.com/docs/performance-optimization/scene-analysis) (modes), [Improve performance](https://create.roblox.com/docs/performance-optimization/improve) (render MicroProfiler scopes).
- The Level Design Book, [Optimization](https://book.leveldesignbook.com/process/env-art/optimization): profiling first, planning questions.
- Vault: [Loading screen](../../../11%20UI%20and%20UX/SMASH%20Production/Loading%20screen.md), project skill `studio-performance-evidence` (matched-capture rule).

## Evidence limits
- No capture has been run; this is the protocol only.
- The fps target per device isn't set yet; that's an owner decision.

## Next exercise
Choose a baseline Android phone with the owner. Run Scenario A and B on Metropolis to set the first baseline numbers.

Related: [51 Draw calls and instancing](51%20Draw%20calls%20and%20instancing%20for%20map%20kits.md) · [56 Shadow and light budgets](56%20Shadow%20and%20light%20budgets%20across%20quality%20levels.md) · [52 Streaming versus Persistent](52%20Streaming%20versus%20Persistent%20under%20the%20complete-world%20rule.md) · [INDEX](INDEX.md)
