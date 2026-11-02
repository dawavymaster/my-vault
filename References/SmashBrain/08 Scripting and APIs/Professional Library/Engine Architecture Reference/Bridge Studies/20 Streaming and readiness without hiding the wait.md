---
title: "20 Streaming and readiness without hiding the wait"
date: 2026-10-24
tags: [smash, godot-bridge, original-study, engineering]
note_kind: original-bridge-study
implementation_tested: false
---

# 20 Streaming and readiness without hiding the wait

**Original SMASH adaptation; proposed exercises are untested.** This study uses selected source reading and does not claim the imported corpus was manually studied.

## Question and source boundary

A large-world or cinematic transition still freezes despite being described as asynchronous. Godot's background-loading guide notes that retrieving a resource before it finishes can block. Roblox loading and streaming APIs differ, but the diagnostic lesson transfers: an asynchronous request does not prove every later stage is ready or non-blocking.

## Baseline and capture

Trace the transition through request, fetch outcome, scene presence, construction, first visible frame, and control handoff. Record which participant observed each stage. Use a cold traversal, a repeated warm traversal, and a direct camera jump to the same destination. Keep the current live loading and streaming policy unchanged; this is a proposed isolated diagnostic exercise.

Capture timings and outcomes per required dependency group rather than an arbitrary percentage of descendants. A large number of optional textures must not conceal one missing required animation or collision representation. Separate network fetch, local processing, scene availability, and visible composition. A successful stage should not be relabeled as proof of all later stages.

## Candidate experiment

Prepare an isolated candidate that requests known required dependencies earlier or reduces unnecessary repeated construction, while retaining the approved admission rule. The concurrent live loading task owns any policy change; this exercise does not authorize bypassing a loading screen or enabling or disabling streaming. If a dependency is unsupported by the chosen preload path, report that fact instead of counting it as complete.

Test a failed required dependency, late success from an old generation, actor replacement, and a new participant arriving during preparation. The readiness ledger should converge to an honest outcome without a request storm or unbounded buffer. A deadline creates a policy decision, not automatic proof of success.

## Quality-preserving acceptance and rollback

Accept only if measured waiting or first-visible-frame stalls improve while the full required scene and intended control handoff remain correct. Review the first visible frame and the next several seconds; a transition that is faster because textures or actors appear late is a different quality tradeoff and must be declared.

Retain the original request and construction sequence in the isolated fixture. Revert if readiness becomes falsely optimistic, participants see mismatched scene generations, or work is merely shifted into the first playable seconds. Record unsupported dependencies and untested device/network conditions explicitly.

## Claude prompt

“Trace request, fetch, presence, construction, visibility, and control return separately. Reproduce cold, warm, direct-jump, failure, and stale-generation cases without changing live loading policy. Test one preparation improvement and verify the first visible frames. Supply rollback triggers for false readiness or displaced stalls.”

Source: [Godot 4.7 reference](../Reference/tutorials/io/background_loading.md). Review scope: Full source page read: asynchronous request, status, and potentially blocking retrieval.

Related: [Bridge index](INDEX.md) · [09 Import recipes are part of the asset](09%20Import%20recipes%20are%20part%20of%20the%20asset.md) · [05 Transport names do not define combat authority](05%20Transport%20names%20do%20not%20define%20combat%20authority.md) · [Library index](../INDEX.md).
