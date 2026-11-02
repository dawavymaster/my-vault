---
title: "Roblox profiling and performance analytics additions 2026"
tags: [tools, research, campaign-2026-10-25, roblox, performance, builtin, analytics]
date: 2026-10-25
---

# Roblox profiling and performance analytics additions 2026

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
New since the prior profiler research:
- **LibMP MicroProfiler API:** Studio beta, 2026-06-25. The prior audit found it loadable.
- **Automated performance profiling with MicroProfiler and Assistant:** 2026-06-26.
- **Client CPU time by category analytics:** 2026-07-14.
- **Per-version performance monitoring (crashes, FPS, memory, CPU):** reported by press on 2026-08-25.
- **Script Profiler:** reached from the Developer Console. Samples at 1 kHz or 10 kHz and exports JSON.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [LibMP beta](https://devforum.roblox.com/t/4703136) | 2026-06-25 | 2026-10-25 |
| [Automated profiling with Assistant](https://devforum.roblox.com/t/4704417) | 2026-06-26 | 2026-10-25 |
| [Client CPU by category](https://devforum.roblox.com/t/4737435) | 2026-07-14 | 2026-10-25 |
| [Script Profiler docs](https://create.roblox.com/docs/studio/optimization/scriptprofiler) | docs | 2026-10-25 |

## Maintenance, license and cost
Free and built in.

## How it plugs into SMASH
1. **Live baseline:** the client CPU-by-category dashboard gives the first view of real players' devices, before any optimization guess. Use it with the `studio-performance-evidence` skill.
2. **Per-version monitoring:** after each owner publish, compare FPS and memory for the new version against the previous one. This makes the loading-speed repair measurable.
3. **Automated profiling:** use the Assistant result as a lead, then confirm it with a matched capture following the [profiler contract](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/Profiler%20capture%20integration%20contract.md).

## Risks
- Dashboards aggregate data with delay.
- Comparing captures that don't match.

## Verdict
**adopt-candidate** (built-in, read-only).

## Destination witness (prove before adopting)
Open the client CPU-by-category view for SMASH and record the top three categories with dates. Pass when one of them is reproduced in a matched Studio MicroProfiler capture.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
