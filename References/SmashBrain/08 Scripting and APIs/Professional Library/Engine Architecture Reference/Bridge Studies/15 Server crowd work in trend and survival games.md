---
title: "15 Server crowd work in trend and survival games"
date: 2026-10-24
tags: [smash, godot-bridge, original-study, engineering]
note_kind: original-bridge-study
implementation_tested: false
---

# 15 Server crowd work in trend and survival games

**Original SMASH adaptation; proposed exercises are untested.** This study uses selected source reading and does not claim the imported corpus was manually studied.

## Question and source boundary

A trend-driven collection game or survival arena runs well with ten actors but slows sharply with a crowd. The hypothesis is repeated all-pairs work or excessive replanning. Godot's CPU profiling discussion supplies a measurement habit; Roblox servers have different scheduling, actor, and replication behavior. The exercise uses the actual target server profiler and does not assume Godot node-processing costs.

## Baseline and capture

Define actor counts, interaction density, route layout, target changes, and update frequency. Capture several increasing workloads rather than one peak case. Record total server step cost, call counts, active jobs, and the distribution of query sizes. Separate expensive work per actor from work that grows with actor pairs. A quadratic trend should be demonstrated by controlled counts, not guessed from a crowded screenshot.

Keep the server's authoritative outcomes observable: target choices, admitted attacks, resource grants, and actor lifecycle. Include a quiet baseline and a dense interaction baseline. A workload with many distant inactive actors answers a different question from a small number of actors all interacting simultaneously.

## Candidate experiment

Try a measured candidate such as spatial candidate filtering, bounded replanning cadence, or an event-driven update for a state that rarely changes. Preserve the exact eligibility rule after filtering. A broadphase can reduce candidates but must not become an approximate replacement for authoritative contact without an explicit design decision.

Test the boundaries where actors enter and leave the candidate region. Include teleports, actor replacement, a rapidly moving target, and a newly spawned actor. Verify that the optimization does not create invisible periods where an eligible target is omitted. If work is distributed over time, record the resulting decision age and establish an acceptable bound for the mechanic.

## Quality-preserving acceptance and rollback

Accept only when the measured scaling improves, authoritative results remain correct, and the intentional decision latency is within the declared bound. Watch movement at normal speed: a slower replan rate must not create stalling, oscillation, or unfair reactions. SMASH integration must preserve approved locomotion and combat permissions.

Retain the simple serial or exhaustive path as an isolated correctness reference. Revert the candidate if it misses eligible interactions, creates starvation, or performs worse in the actual dense case. Document which workload range justified the added index or scheduler so future content changes can trigger a focused recheck.

## Claude prompt

“Measure crowd cost across increasing actor counts and distinguish per-actor from pairwise work. Propose one bounded optimization, compare it against an independent exhaustive oracle, and test entry/exit and replacement cases. Report decision age and normal-speed behavior. Supply a rollback condition tied to correctness or measured scaling.”

Source: [Godot 4.7 reference](../Reference/tutorials/performance/cpu_optimization.md). Review scope: First 6500 source characters: bottleneck measurement, call counts, inclusive/self time, and caching.

Related: [Bridge index](INDEX.md) · [04 AI navigation does not animate the fighter](04%20AI%20navigation%20does%20not%20animate%20the%20fighter.md) · [07 Parallel authoring needs an explicit commit boundary](07%20Parallel%20authoring%20needs%20an%20explicit%20commit%20boundary.md) · [Library index](../INDEX.md).
