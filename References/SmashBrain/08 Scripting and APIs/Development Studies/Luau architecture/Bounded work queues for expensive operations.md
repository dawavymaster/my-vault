---
title: "Bounded work queues for expensive operations"
tags: [development, engineering, luau-architecture ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Bounded work queues for expensive operations

## SMASH production guidance

Unbounded asynchronous work can overwhelm a server even when every individual function is correct. Costume loading, path computation and profile retries can all arrive in bursts after a round starts. Put expensive jobs behind a queue with explicit concurrency, queue length, cancellation and overload behavior. Choose limits from measurement for the actual game; do not copy historical bot budgets as universal Roblox limits.

Prioritize by player impact and freshness. A current actor's first viable path may matter more than a speculative patrol refresh. Coalesce superseded requests for the same actor and discard jobs whose map or actor generation has expired. When the queue is full, degrade visibly and safely: retain a valid route or reconsider a goal rather than accumulating obsolete work.

The subtle failure is starvation. A constant stream of high-priority combat jobs can prevent costume or cleanup work from completing. Reserve progress for lower-priority categories or age their priority, and measure waiting time as well as processing time. A low average execution time says little about an actor waiting indefinitely.

Proposed load tests should burst arrivals, cancel half the jobs, and inject variable completion delays. Record queue depth, oldest-job age, completed useful work and discarded stale results. Check that closing a match scope drains or invalidates its jobs without affecting a new match. Establish the simplest queue that makes overload behavior understandable.

Basis: Luau guidance identifies allocation and execution costs. [Luau performance](https://luau.org/performance). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Luau architecture](INDEX.md), [Cancellation tokens across yielding operations](Cancellation%20tokens%20across%20yielding%20operations.md), [Profiling by production decision rather than whole script](Profiling%20by%20production%20decision%20rather%20than%20whole%20script.md), [When parallel Luau is worth the coordination cost](When%20parallel%20Luau%20is%20worth%20the%20coordination%20cost.md), [Arena AI](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Arena%20AI.md)
