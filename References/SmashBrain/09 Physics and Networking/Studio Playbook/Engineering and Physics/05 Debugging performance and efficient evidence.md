---
title: Debugging performance and efficient evidence
tags: [studio-playbook, debugging, profiling, quality, efficiency, engineering]
date: 2026-10-17
status: researched-decision-guidance
implementation: false
---

# Debugging performance and efficient evidence

## Convert the complaint into an observable failure

Twitchy animation, laggy ability and broken physics are starting descriptions, not diagnoses. Record the exact actor, action, phase, camera, device, network conditions and repetition steps. Determine whether the symptom exists for the local player, a remote observer, the server record or only the recording. This first separation often prevents a broad rewrite that changes the wrong subsystem.

For an R6 footwork problem, inspect root motion and contact timing separately from joint poses. A planted pose on a sliding root still slides. A correct trajectory can appear unstable under competing camera motion. Compare normal-speed playback and targeted frame samples, then connect the visible defect to a trace or owning system. Do not claim that more keyframes, more particles or a heavier camera shake automatically improves quality.

## Make one falsifiable hypothesis

Write a short causal statement, such as contact spikes because every effect resolves all descendants at once, or the root twitches because two owners write orientation during recovery. Name the observation that would disprove it. Then select the cheapest safe test that distinguishes that explanation from plausible alternatives. A test that can only confirm the proposed solution is not an adequate diagnostic.

Inspect current scripts before applying advice from an archived export. Search a specific function, event or property rather than dumping the whole codebase into the prompt. Preserve the approved locomotion and UI. If the minimal change needs a larger architectural shift, explain the newly discovered dependency with evidence rather than silently expanding scope.

## Select the tool that measures the question

MicroProfiler exposes engine task timing across frames, including rendering, physics, animation and scripts. Its useful workflow is to identify a bad frame, inspect the responsible task interval and retain the capture. Frame time consistency matters alongside average rate. Custom `debug.profilebegin` and `debug.profileend` labels can isolate bounded script work. Exported dumps cover a selected range, so record that range rather than implying the entire play session was captured. [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler).

Script Profiler samples CPU-consuming function activity and distinguishes client and server recordings. Sleeping or waiting threads are not CPU cost in that view; higher sampling frequency has measurement overhead. Its display averaging can extrapolate beyond the recorded interval. Save the settings with exported results. [Script Profiler](https://create.roblox.com/docs/studio/optimization/scriptprofiler). A long datastore response may matter to the player while contributing little active script CPU, so measure elapsed operation latency separately.

For a target rate `f` frames per second, the frame interval budget is `1000/f` milliseconds: approximately 16.67 ms at 60 FPS or 33.33 ms at 30 FPS. This is a total frame target, not permission for each subsystem to spend that amount. A single subsystem consuming most of it leaves little room for the rest of the scene. Define the target device and scenario before interpreting those numbers.

## Compare workloads, not attractive screenshots

Keep a reproducible workload containing the same hero set, effect overlap, camera distance, quality settings and duration. Retain a cold first-use run and a warm repeated run. Texture initialization and asset loading can dominate the first activation even when repeated activations are smooth. A powerful desktop can conceal costs that matter on a phone, especially if both versions remain beneath a frame cap.

For each capture, record sample count, duration, relevant frame-time distribution and worst observed interval. Do not invent a meaningful percentile from a few selected frames. If a comparison changes camera position, particle scale and active actor count simultaneously, its result cannot isolate the optimization. Keep the original visual requirement visible while measuring; deleting the important threat cue is not a successful performance fix.

Non-mesh effects remain subject to cost. Transparent coverage, texture use, object count, update work and overlapping layers still need measurement. The current owner rule favors spatial non-mesh VFX except Green Lantern constructs; engineering should optimize within that artistic constraint rather than treating the technique label as proof of low cost. Physical props and costumes have a different role from VFX. Preserve gameplay readability when reducing optional detail.

## Bound resources and explain cleanup

Count active and retained resources before a workload, at peak and after a documented settling period. A pool intentionally retains objects, so a nonzero plateau is not automatically a leak. A rising plateau across identical completed cycles is more concerning. Define capacity, overflow behavior and reset requirements before calling a pool optimized. An active effect must not be stolen by another action because the free list is empty.

Use bounded logs and queues as well. A debug trace that appends every frame forever can create the failure it investigates. Record action identity, actor generation, owner transitions and compact reason codes. Keep enough nearby events to reconstruct the failure, then export the bounded window on demand. Distinguish event timestamps from measurement clocks and simulated timelines; their units alone do not make them interchangeable.

## Competency scenario: overlapping effects create one bad frame

Arrange the representative overlap in a future authorized fixture. Capture the same interval before and after one targeted change. Pass requires the declared frame-time objective on the named device and scenario, preservation of contact timing and threat readability, and no new lifecycle leak. Include repeated runs sufficient to expose variability; state their number instead of hiding a bad run.

If script time falls while the spike remains, investigate rendering, physics or loading rather than repeating the script rewrite. If warm runs improve but cold runs regress, inspect initialization and texture dependencies. If memory grows after each completed burst, inspect release paths and callbacks retaining actors. If visual cues become unreadable, reject the optimization even when the graph is faster. This is a coupled quality and performance decision.

## Competency scenario: cleanup causes the next move to fail

Sequence action A, interruption, action B and late cleanup from A. Observe active connections, constraints, pooled effects and camera/root owners. Pass requires A's resources to release without disturbing B, with retained counts returning to the declared plateau. Test actor removal and a missing streamed endpoint as separate cases. A single uninterrupted showcase cannot establish this behavior.

If the bug disappears when logging is removed, consider timing perturbation before declaring it fixed. If cleanup destroys an object B reused, inspect generation ownership at the moment of release. If the root resets only on remote observers, return to the [networking decision guide](02%20Network%20authority%20prediction%20and%20trust.md) and compare authoritative state with presentation smoothing.

## Spend reasoning on evidence, not repetitive ceremony

The recommended Claude loop is short: select the relevant vault route, inspect current code, state one hypothesis, make one coherent change, run a discriminating test and record the result. Reuse already-read context and existing fixtures. Delegate only a separable question that benefits from independent review; do not launch multiple agents to reread the same files. Stop expanding tests once the requested contract and relevant regressions are supported, unless new evidence exposes a gap.

A useful completion report contains the behavior change, causal evidence, tested environments, capture locations and remaining limits. It does not promise zero bugs or permanent expertise. The [existing effect profiling recipe](../../../08%20Scripting%20and%20APIs/Development%20Encyclopedia/Engineering%20Recipes/04%20Profiling%20an%20effect%20burst%20without%20hiding%20its%20worst%20frame.md) gives a reusable workload protocol. This guide adds the decision process; no runtime measurements or visual gameplay tests were performed here.

Related: [Index](INDEX.md) · [Performance specialist](../../../14%20Studio%20Production/Agents/Performance%20Engineering%20Specialist.md) · [Tail frame times](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Frame%20pacing%20and%20tail%20latency.md) · [Memory plateaus](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Memory%20plateaus%20after%20repeated%20sessions.md) · [Regression evidence](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Performance%20regression%20evidence%20packets.md) · [Bounded observability](../../../08%20Scripting%20and%20APIs/Development%20Encyclopedia/Engineering%20Recipes/09%20Bounded%20observability%20that%20explains%20a%20bad%20cinematic.md).
