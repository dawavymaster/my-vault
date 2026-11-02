---
title: "When parallel Luau is worth the coordination cost"
tags: [development, engineering, luau-architecture ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# When parallel Luau is worth the coordination cost

## SMASH production guidance

Parallel execution is a candidate optimization for independent calculations, not a blanket cure for an overloaded game loop. Start by identifying work with immutable inputs and compact outputs, such as scoring a prepared set of navigation candidates. Keep authoritative mutation, ownership changes and order-sensitive combat resolution in a controlled serial phase unless the exact API contract permits otherwise.

The cost includes preparing snapshots, exchanging results and discarding stale work. A small score calculation can become slower after those costs. Actor boundaries should correspond to meaningful independent workloads, rather than one Actor for every tiny object. Inspect current API thread-safety annotations before moving any engine access into parallel execution.

A serious failure is computing against one map generation and applying the result after a transition. Parallel results need the same generation and cancellation checks as yielding work. Another is allowing two workers to award the same hit because they independently observed a living target. Parallel candidate discovery must feed a single authoritative commit decision.

Validate a serial baseline first, then compare identical scenes with the parallel candidate behind an explicit diagnostic switch. Measure total frame cost, result latency and stale-result frequency. Verify determinism of policy outputs for the same snapshot. Do not migrate current SMASH services merely because parallel APIs exist; measured bottlenecks and a clear ownership model must justify the added complexity.

Basis: Parallel Luau uses Actors and thread-safety constraints. [Parallel Luau](https://create.roblox.com/docs/scripting/multithreading). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Luau architecture](INDEX.md), [Bounded work queues for expensive operations](Bounded%20work%20queues%20for%20expensive%20operations.md), [Profiling by production decision rather than whole script](Profiling%20by%20production%20decision%20rather%20than%20whole%20script.md), [Pure policy functions for roster and reward rules](Pure%20policy%20functions%20for%20roster%20and%20reward%20rules.md), [Performance and reliability](../../../14%20Studio%20Production/Knowledge/Topics/Performance%20and%20reliability.md)
