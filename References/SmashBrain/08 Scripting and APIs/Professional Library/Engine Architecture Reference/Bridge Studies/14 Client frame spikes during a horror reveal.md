---
title: "14 Client frame spikes during a horror reveal"
date: 2026-10-24
tags: [smash, godot-bridge, original-study, engineering]
note_kind: original-bridge-study
implementation_tested: false
---

# 14 Client frame spikes during a horror reveal

**Original SMASH adaptation; proposed exercises are untested.** This study uses selected source reading and does not claim the imported corpus was manually studied.

## Question and source boundary

A horror reveal stutters exactly when the creature appears, undermining tension. The hypothesis is that presentation setup performs too much synchronous work on the client. Godot's CPU guide distinguishes profiler costs and cache effects; its profiling methods are conceptual references here. Roblox requires its own current profiling tools and scheduling APIs, not copied Godot timing calls.

## Baseline and capture

Build an isolated replay of the same camera route, creature reveal, audio cue, and effect timing. Record cold first exposure separately from repeated warm exposure. Keep graphics settings, viewport size, input, and capture instrumentation constant. Capture a short timeline around the stall and identify script, rendering, asset, or other observed work before blaming the longest-looking function name.

Add narrow instrumentation around the suspected setup stages, with a stable action identifier. Capture with and without detailed instrumentation to detect observer cost. A frame-time graph can establish the stall but cannot alone show whether texture readiness, object construction, or a script loop caused it. Preserve the visual recording so the expensive moment can be aligned with what the player saw.

## Candidate experiment

Prepare only the non-authoritative presentation work earlier, or divide a clearly independent setup task across safe boundaries. Do not delay the actual jump-scare event unpredictably or reveal the creature early. If the cause is asset readiness, use the current loading task's approved contract; this exercise does not change live loading screens or streaming policy.

Run baseline and candidate in repeated alternating order. Measure both the reveal frame and the surrounding frames so moving the spike two frames earlier is not mistaken for removing it. Confirm that cancellation before the reveal cleans up prepared content and that repeated reveals do not accumulate retained objects.

## Quality-preserving acceptance and rollback

Accept only if the measured bad moment improves under equivalent conditions while silhouette, audio synchronization, reveal timing, and player control remain as directed. Check a slower device or label that coverage untested. A lower average frame time with a worse reveal spike is a failure for this scenario.

Keep the prior setup path available in the isolated branch or fixture. Revert if the preparation exposes hidden content, changes encounter timing, or causes memory growth. Record the exact candidate revision and its evidence so a later cleanup does not silently erase the reason for the scheduling choice.

## Claude prompt

“Reproduce the horror reveal stall with matched cold and warm captures. Locate the measured work, propose one scheduling change, and verify the reveal's artistic timing is unchanged. Measure adjacent frames and repeated-use memory. Preserve current loading policy, and provide an explicit rollback trigger if the reveal or control handoff changes.”

Source: [Godot 4.7 reference](../Reference/tutorials/performance/cpu_optimization.md). Review scope: First 6500 source characters: profiler overhead, inclusive/self cost, manual timing, and cache effects.

Related: [Bridge index](INDEX.md) · [12 Optimization begins with the players bad moment](12%20Optimization%20begins%20with%20the%20players%20bad%20moment.md) · [08 Blend graphs cannot repair unsupported poses](08%20Blend%20graphs%20cannot%20repair%20unsupported%20poses.md) · [Library index](../INDEX.md).
