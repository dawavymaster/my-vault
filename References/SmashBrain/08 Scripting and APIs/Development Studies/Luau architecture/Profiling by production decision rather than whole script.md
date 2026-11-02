---
title: "Profiling by production decision rather than whole script"
tags: [development, engineering, luau-architecture ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Profiling by production decision rather than whole script

## SMASH production guidance

A slow script name does not identify the expensive decision inside it. Add meaningful measurement boundaries around candidate gathering, line-of-sight checks, action selection, serialization and cleanup in a future diagnostic build. Keep names stable enough to compare captures, and record scene conditions: fighter count, active effects, map, device and camera position.

Measure both steady state and bursts. A roster spawn can be expensive briefly without harming ongoing combat, while a smaller allocation repeated every frame can create sustained pressure. Separate CPU time, elapsed asynchronous latency and network cost. Waiting for a cloud response is not equivalent to spending that entire interval executing Luau.

The failure case is optimizing a tiny helper because a microbenchmark looks impressive while the real frame spike comes from creating hundreds of instances. Another is hiding a long operation under several child tasks, making the parent scope look cheap. Include queue waiting and work completion counters alongside profiler captures.

Build a repeatable scene before changing code: same participants, same move sequence, same camera and similar warm-up. Capture before and after, inspect the worst relevant frames, and verify gameplay outcomes remain identical. Report a measured result only for the tested environment. Historical sixty-frame observations in the vault cannot establish a production performance budget for every device.

Basis: MicroProfiler supports detailed frame timing inspection. [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Luau architecture](INDEX.md), [Bounded work queues for expensive operations](Bounded%20work%20queues%20for%20expensive%20operations.md), [Allocation discipline in repeated combat loops](Allocation%20discipline%20in%20repeated%20combat%20loops.md), [When parallel Luau is worth the coordination cost](When%20parallel%20Luau%20is%20worth%20the%20coordination%20cost.md), [Performance budgets from repeatable scenes](../../../14%20Studio%20Production/Knowledge/Concepts/Performance%20budgets%20from%20repeatable%20scenes.md)
