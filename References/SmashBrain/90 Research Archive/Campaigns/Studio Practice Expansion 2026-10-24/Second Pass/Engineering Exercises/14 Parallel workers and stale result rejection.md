---
title: "Parallel workers and stale result rejection"
date: 2026-10-24
tags: ["smash", "engineering", "applied-study", "studio-practice", "parallelism"]
status: research-study
implementation_tested: false
---

# Parallel workers and stale result rejection

## Production failure

A parallel worker evaluates target candidates for an ability. While it runs, the actor dies and respawns. The worker returns a valid answer for the old actor, and the serial commit applies it to the new actor because both share a player identifier. Another implementation launches two workers that both award a hit before either notices the other's result.

This exercise addresses the correctness boundary around asynchronous computation. Parallelism can improve throughput only when the result still belongs to the state that requested it. Faster stale work is still stale work. The goal is a small snapshot-compute-validate-commit protocol with measured benefit, not moving every script into Actors.

## Source evidence

[Roblox's Parallel Luau documentation](https://create.roblox.com/docs/scripting/multithreading) describes Actor isolation, serial and parallel phases, asynchronous messaging, and API thread-safety tags. It warns that missing safety tags mean unsafe access. These constraints inform the boundary below; the proposed generation protocol is original SMASH design rather than an engine guarantee.

## Original SMASH adaptation

Create an immutable work description containing actor generation, action identity, accepted definition revision, relevant scene revision, input data, and a request sequence. A worker computes from that snapshot and returns a result plus the same identity envelope. Avoid passing mutable shared tables and assuming their fields remain unchanged throughout the computation.

At serial commit, check that the requesting action is still active, its generation and required revisions still match, and the result is not already committed. Revalidate any state whose authority cannot be safely captured in the snapshot. If the action ended or a relevant dependency changed, discard the result with a bounded diagnostic reason. Do not apply it to whichever character happens to belong to the player now.

Illustrative, untested commit boundary:

```lua
if result.actorGeneration ~= actor.generation then return "StaleActor" end
if result.actionId ~= actor.activeActionId then return "StaleAction" end
if committed[result.requestId] then return "Duplicate" end
-- Revalidate authoritative eligibility, then commit once.
```

The example omits authentication, data bounds, cancellation, and memory cleanup. It illustrates identity checks only. A result structure supplied by an untrusted client must not be treated as a trusted worker result merely because it has the same fields.

## Concrete exercise

Use a fake worker queue whose completion order is controllable. Submit A, then B; complete B first and A later. If B supersedes A for the same action, A must be rejected. In another trial the two requests concern independent actions and both should remain valid. This prevents a simplistic “latest global request wins” rule from incorrectly discarding unrelated work.

Respawn the actor between submission and completion. Cancel the action without respawning. Change a definition revision. Remove a target. Duplicate the returned message. For each case, specify whether the result is rejected, recomputed, or partially usable. Never choose a blanket retry that can create an infinite loop under frequent state changes.

Then submit two workers that nominate the same target for a single-hit action. The serial decision must enforce one accepted consequence. If the ability legitimately permits multiple hits, use its actual per-target and per-phase policy rather than a universal once-per-player guard.

## API and performance discipline

Before moving an engine call into a parallel section, read its current safety tag and verify that the surrounding calls are also valid there. A safe read does not make subsequent mutation safe. Require modules where supported before entering parallel execution as the current documentation directs, and keep unsupported engine work in the serial boundary.

Measure total work, messaging cost, serial commit time, and scheduling overhead. A tiny calculation can become slower when distributed. If the serial validation remains the bottleneck, adding more workers will not solve it. Use the smallest workload that shows the intended benefit, then repeat under the actual concurrency and target count range.

## Acceptance and Claude task prompt

A pass rejects stale and duplicate results, preserves independent valid work, bounds retries and queued memory, and documents every engine API used in parallel. It includes a serial reference result for correctness comparison. No performance claim is justified without measurements under the same workload and instrumentation level.

“Identify one expensive pure computation and its authority boundary. Build a controllable fake worker queue and demonstrate reversed completion, actor replacement, cancellation, duplicate results, and independent valid work. Audit current thread-safety tags, retain a serial correctness reference, and only propose parallelization if measured benefit exceeds its coordination cost.”

Related: [Interrupt arbitration](02%20Same-step%20interrupt%20arbitration.md) · [Profiling experiments](15%20Profiling%20experiments%20with%20observer%20effects.md) · [Index](INDEX.md).
