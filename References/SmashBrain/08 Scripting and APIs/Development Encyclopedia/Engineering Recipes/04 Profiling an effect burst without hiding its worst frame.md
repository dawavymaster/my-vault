---
title: "04 Profiling an effect burst without hiding its worst frame"
tags: [research, engineering, roblox, development-encyclopedia]
date: 2026-10-17
status: researched-guidance
implementation: false
---

# 04 Profiling an effect burst without hiding its worst frame

## Begin with a reproducible workload

The performance question is specific: what work causes the worst frame when several approved abilities overlap in a representative arena view? An average frame rate from an empty baseplate cannot answer it. Define the hero combination, camera distance, quality level, device, number of clients, effect phase and repetition interval. Save the workload alongside the capture so the next iteration can be compared to the same conditions.

For SMASH, separate body animation, camera evaluation, effect creation, transparent rendering, sound startup and cleanup. A single total labeled ultimate cost hides which phase failed. It also hides whether the same visual is cheap at a distance but fills the screen up close. A non-mesh effect can still be expensive because of transparent screen coverage, while a small solid mesh can be cheap. Technique labels are not performance measurements.

## Primary tool evidence

ZenMa1n's MicroProfiler announcement describes memory-allocation overlays, summary flame graphs and comparison of dumps. Machinamentum's ScriptProfiler update describes sampling-frequency choices and warns indirectly through its averaging behavior that displayed durations depend on the selected presentation. These tools answer different questions: whole-frame scheduling and allocations versus sampled script execution. The official MicroProfiler modes documentation explains available views. No profile of the current live game was taken in this pass.

## Original capture protocol

Create a cold-start run and a warm repeated run. In the cold run, record loading and first-use stalls instead of discarding them. In the warm run, begin from a documented idle period and trigger the same overlap several times. Capture before, during and after the burst. Record the full frame-time series or exported profiler range, not just a chosen attractive frame. Retain the first run even if it looks bad; it may represent the real first match experience.

Use explicit phase labels such as effect clone, attachment binding, burst emission, camera sample and resource release. Labels should describe bounded work rather than wrapping the entire frame in one giant scope. A profile label around a yielding operation can be misleading if interpreted as continuous CPU work. Match the tool's semantics and use measured elapsed time separately when the question concerns user-visible delay.

## Compare one hypothesis at a time

Suppose the visible slowdown happens at a blast contact. Candidate causes include a large number of emitter instances, texture loading, overdraw, allocation churn or expensive object lookup. Do not simultaneously halve particle count, change textures, pool every object and rewrite the camera. A faster result would not identify the cause, and visual damage might go unnoticed. Change one targeted variable, keep the reference capture and compare the same interval.

An example experiment replaces per-frame descendant searches with a prevalidated anchor table while leaving effects unchanged. If script time falls but the frame remains slow, the renderer or another subsystem may dominate. Another experiment reduces the area of the brightest transparent layer while retaining the important contour. That tests a different hypothesis. Preserve semantic readability in every performance variant; a blank effect is trivially cheap but not an acceptable optimization.

## Memory and pooling decisions

Count retained objects after the effect finishes and after repeated cycles. A pool intentionally retains objects, so a nonzero baseline is not automatically a leak. Instead record its capacity, live count, free count and total texture/material dependencies. If capacity grows on every repetition, the release contract is suspect. If memory stabilizes but the budget is unacceptable, the pool may be functioning correctly while retaining too much.

Pooling can trade startup work for steady memory. Make that trade visible to the reviewer. A warm desktop profile cannot establish a good mobile memory outcome. Define a maximum capacity and a policy for overflow, such as dropping optional motes or creating a bounded one-shot fallback. Never allow a saturated pool to reuse an object that still belongs to an active effect without first invalidating its old generation.

## Reporting and interpretation

Report typical and high-percentile frame times, peak or worst observed frames and the number of samples. Avoid claiming a percentile from a handful of hand-picked screenshots. Separate client CPU, server work, graphics and network evidence where the capture supports that distinction. State the tool mode and sampling frequency because observation itself has overhead. A percentage improvement without absolute times can exaggerate a tiny change.

For acceptance, compare the final visual to its intended reference and inspect normal-speed motion with the chosen quality tier. Check whether reduced particle lifetime removed the readable aftermath, whether lower trail detail introduced corner pops, and whether delayed initialization shifted contact. Performance and visual quality are coupled constraints, not separate pass stamps. Keep the approved locomotion and UI unchanged while testing effects in an isolated fixture.

The handoff should include capture files, workload recipe, device context, hypothesis, change and remaining bottleneck. If only a code path was benchmarked offline, describe it as such. The local Luau tests in this pack do not measure rendering, loading, physics, replication or real-frame scheduling. They support small algorithm contracts; the profiler plan is the required next stage before any claim that a VFX system is optimized for the game.

## Sources evaluated

- [MicroProfiler improvements](https://devforum.roblox.com/t/introducing-microprofiler-memory-profiling-flame-graphs-diffs-and-much-more/3226910)
- [ScriptProfiler features](https://devforum.roblox.com/t/new-features-in-scriptprofiler/2838140)
- [MicroProfiler modes](https://create.roblox.com/docs/performance-optimization/microprofiler/modes)

Evidence: rendered original DevForum author posts and primary documentation, with scope recorded in [source receipts](Records/source-receipts.json). Original production proposals are not Roblox guarantees. The [offline test log](Records/luau-tests.txt) covers six local modules only; no live-game or engine adapter tests were run.

Pinned local API retrieval: [RunService](../Official%20Roblox%20Reference/Documents/reference/engine/classes/RunService.md). Imported source status does not imply runtime verification.

Related: [Engineering index](INDEX.md) · [Streaming readiness for distant cinematic stages](03%20Streaming%20readiness%20for%20distant%20cinematic%20stages.md) · [Effect pooling with generation-safe lifetimes](07%20Effect%20pooling%20with%20generation-safe%20lifetimes.md) · [Bounded observability that explains a bad cinematic](09%20Bounded%20observability%20that%20explains%20a%20bad%20cinematic.md) · [Six reusable Luau helpers with explicit adoption limits](12%20Six%20reusable%20Luau%20helpers%20with%20explicit%20adoption%20limits.md) · [INDEX](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/INDEX.md) · [INDEX](../../../03%20VFX/Non-mesh%20Production/Expansion%2002/INDEX.md)
