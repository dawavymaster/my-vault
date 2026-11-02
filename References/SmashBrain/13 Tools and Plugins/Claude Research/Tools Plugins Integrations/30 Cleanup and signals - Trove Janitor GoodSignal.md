---
title: "Cleanup and signals - Trove Janitor GoodSignal"
tags: [tools, research, campaign-2026-10-25, luau, library, memory]
date: 2026-10-25
---

# Cleanup and signals - Trove Janitor GoodSignal

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
- **Trove** (Sleitnick RbxUtil) and **Janitor** (howmanysmall) track connections, instances and threads, then clean them all up in one call. This prevents leaks when an ability ends or is cancelled.
- **GoodSignal** (stravant), **sleitnick/signal** and **LemonSignal** are pure-Luau events.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [RbxUtil (Trove/Signal/Comm/TableUtil)](https://github.com/Sleitnick/RbxUtil) | sleitnick/trove@1.8.0, signal@2.0.3; push 2026-08-11 | 2026-10-25 |
| [Janitor](https://github.com/howmanysmall/Janitor) | howmanysmall/janitor@1.18.3 (Wally; GitHub release v1.17.0 2024-08-12) | 2026-10-25 |
| [GoodSignal](https://github.com/stravant/goodsignal) | stravant/goodsignal@0.3.1 | 2026-10-25 |
| [LemonSignal](https://github.com/Data-Oriented-House/LemonSignal) | 2.0.0 (major bump) | 2026-10-25 |

## Maintenance, license and cost
All MIT, free and maintained.

## How it plugs into SMASH
SMASH today is a Studio-authored place of versioned scripts (for example `CombatAssist088`, `ClockSync150`; see [Code map](../../../08%20Scripting%20and%20APIs/SMASH%20Production/Code%20map.md)), with no Wally/Rojo package tree in production. Any library enters as a **vendored ModuleScript in a disposable place first**, never as a live rewrite.

1. **Problem it solves:** VFX and ability lifecycles. The vault notes Forge's EmitModule returns Finished without Clear, so cleanup ownership is the caller's job.
2. **Pilot:** vendor Trove, a single small ModuleScript, into a disposable place. Wrap one ability's lifecycle in it: create Trove, add the Forge handles, connections and beams, then call `trove:Destroy()` on end, cancel, death or stun.
3. **Measure:** follow the `studio-performance-evidence` repeated-use growth test from the prior [Scene Analysis note](../../../10%20Optimization%20and%20QA/Tool%20Research/Roblox%20Engineering%20and%20Optimization/Candidates/03%20Scene%20Analysis%20-%20resource%20ownership%20and%20repeated-use%20growth.md).

## Risks
- Mixing cleanup styles.
- Double-destroy errors.
- A signal library adds nothing over BindableEvent unless it is measured.

## Verdict
**pilot** Trove for ability lifecycle cleanup. **skip** signal libraries.

## Destination witness (prove before adopting)
Cast one ability 200 times in a disposable place, with and without the Trove wrapper. Pass when instance count and Lua heap return to baseline after the casts with Trove, and the result is recorded with matched conditions.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
