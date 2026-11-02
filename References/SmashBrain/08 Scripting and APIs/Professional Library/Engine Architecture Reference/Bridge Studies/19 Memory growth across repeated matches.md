---
title: "19 Memory growth across repeated matches"
date: 2026-10-24
tags: [smash, godot-bridge, original-study, engineering]
note_kind: original-bridge-study
implementation_tested: false
---

# 19 Memory growth across repeated matches

**Original SMASH adaptation; proposed exercises are untested.** This study uses selected source reading and does not claim the imported corpus was manually studied.

## Question and source boundary

The game runs well after launch but becomes less responsive after many matches. The hypothesis is retained objects, callbacks, caches, or effect data accumulating across lifetimes. Godot's general optimization guide supports measuring the specific form of slowness. Its native resource ownership is not equivalent to Roblox Instance lifetimes or Luau garbage collection.

## Baseline and capture

Run a fixed sequence of match start, ability use, cancellation, actor replacement, and match end in an isolated test environment. Capture memory categories available in the target engine, counts of owned effect objects and connections, and the duration of cleanup phases. Include a quiet observation period after each round so temporary peaks can be distinguished from retained growth.

Track ownership by subsystem and generation rather than dumping every object every frame. A count that grows monotonically after supposed cleanup is a lead, not proof of a leak: some caches legitimately warm up. State the expected retained bound and the workload that determines it. A pool that retains the largest observed burst forever needs an explicit memory policy.

## Candidate experiment

Inspect one suspected owner and ensure every terminal path releases its resources: success, denial, interruption, actor replacement, timeout, and error. Test duplicate cleanup and late asynchronous completion. A callback that arrives after cleanup must not recreate the object under a new round without a valid owner.

Compare baseline and candidate over the same number of cycles and the same effect mix. Verify that the candidate does not merely hide growth by disabling the feature. Keep a legitimate reuse case after cleanup so the fix cannot pass by permanently refusing to create effects. If a cache is bounded, force its intended maximum and observe eviction behavior.

## Quality-preserving acceptance and rollback

Accept when retained memory or owned-object counts settle within the declared bound and repeated-use visuals, audio, and control remain correct. Confirm that cleanup does not cut off an intended residual effect prematurely. Measure frame spikes associated with reclamation or reuse; lower retained memory that introduces severe combat stalls may be an unacceptable tradeoff.

Retain the previous owner implementation in the isolated test package and revert if cleanup breaks valid reuse, cuts essential presentation, or increases worst-moment latency. Record which categories were actually observed and avoid claiming the entire engine is leak-free from one subsystem fixture.

## Claude prompt

“Reproduce long-session growth with repeated match lifecycles. Identify one resource owner, enumerate every terminal path, and test duplicate cleanup plus late completion. Distinguish temporary peaks, intended caches, and retained leaks. Validate normal-speed reuse and provide rollback criteria for missing presentation or reclamation stalls.”

Source: [Godot 4.7 reference](../Reference/tutorials/performance/general_optimization.md). Review scope: Opening measurement and hypothesis sections read; memory-lifetime fixture below is original.

Related: [Bridge index](INDEX.md) · [02 Data layout is a measured choice](02%20Data%20layout%20is%20a%20measured%20choice.md) · [13 Reproducible source differs from generated cache](13%20Reproducible%20source%20differs%20from%20generated%20cache.md) · [Library index](../INDEX.md).
