---
title: "AI scheduling by perception decision and movement need"
tags: [development, engineering, npc-ai ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# AI scheduling by perception decision and movement need

## SMASH production guidance

Every bot does not need to perform every task on every frame. Separate perception refresh, tactical decision, route computation and movement maintenance, then choose schedules according to how stale each result can safely become. Movement ownership and pending defense may need prompt attention, while a distant patrol candidate can wait longer.

Stagger work across bots and measure actual elapsed time per actor. A shared gate combined with per-bot deadlines can accidentally skip alternating updates, so inspect effective cadence rather than the intended interval in source. Use a central budget for expensive queries and path jobs, with cancellation for retired actors and maps.

A failure occurs when all bots notice the same event and replan simultaneously, causing a frame spike exactly when combat becomes intense. Another is reducing decision frequency so much that bots appear passive despite high movement speed. Degrade optional search work before essential cleanup, safety checks and legal input handling.

Validate increasing bot counts in the same arena while recording per-category cost, queue age, effective decision intervals and active hunting time. Include a burst of deaths and respawns. Compare server timing with an observer's visible behavior; a low CPU number is not success if the fighters stop responding. Historical scheduling values are not reused as universal budgets or claimed current measurements.

Basis: Profiler captures can expose work distribution across frames. [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [NPC AI](INDEX.md), [Asynchronous path requests with stale-result rejection](Asynchronous%20path%20requests%20with%20stale-result%20rejection.md), [Bot perception with honest last-known information](Bot%20perception%20with%20honest%20last-known%20information.md), [Bounded work queues for expensive operations](../../../08%20Scripting%20and%20APIs/Development%20Studies/Luau%20architecture/Bounded%20work%20queues%20for%20expensive%20operations.md), [Arena AI](../../SMASH%20Systems/Arena%20AI.md)
