---
title: "Script Profiler - CPU attribution without confusing waiting"
tags: [research, roblox, engineering, tools, integration, candidate]
date: 2026-10-24
evidence_status: primary-source-reviewed-proposed-pilot
implementation_tested: false
---

# Script Profiler - CPU attribution without confusing waiting

**Type:** Built-in Developer Console profiler. **Disposition:** Use for script CPU questions; pair with engine timelines.

## Source-backed capability
Script Profiler records CPU-consuming calls on either client or server and exports JSON. Sleeping or waiting threads are outside that CPU accounting. Roblox documents sampling choices with different precision and overhead. The export contains timing and function/source information suitable for preserving a reproducible investigation.

## Original SMASH fit assessment
Use it to ask why combat code, UI updates or repeated data transformations consume CPU. Do not use its function totals as elapsed loading time: an asset request can delay readiness while doing little local CPU work. Likewise, a function with a large aggregate cost may be correctly called many times; the useful next question is whether the number of calls is necessary for the player-facing behavior.

An ability audit should distinguish cost per activation, activation count and background work while inactive. Consider a target scan accidentally connected per respawn. Each scan might be cheap, but duplicate connections make the total grow. The fix is ownership and disconnect behavior, not changing every table or replacing all code with a framework.

## Exact proposed pilot
Choose a fixed combat script workload and profile client and server independently. Keep sampling frequency, live polling and session length identical across baseline and candidate. Export both results, retain source revision and document whether the profiler was active during the player-visible comparison. Use a small targeted counter only if necessary to distinguish repeated calls from expensive calls; record the instrumentation cost and remove temporary diagnostics from the proposed shipping change.

## Failure and acceptance
Do not compare a high-overhead detailed capture against an unprofiled candidate and claim the difference as a game improvement. Do not interpret extrapolated display averages as newly measured minutes. Accept a change when the identified unwanted work is reduced, the same legal combat outcomes remain, and engine-level frame behavior also improves or remains within the agreed budget. Zero warnings and lower aggregate CPU do not prove hit validity or enjoyable motion.

## Claude task prompt
“Separate CPU cost, wait latency and call frequency. Show the actual exported evidence and one narrow cause; validate the gameplay path that owns the cost.”

## Source, maintenance and cost receipt

- [Roblox primary documentation](https://create.roblox.com/docs/studio/optimization/scriptprofiler); checked 2026-10-24. Creator-docs path history 676329b3e2564915f058d3e59854b6b488fbddff, 2026-07-30; live page checked 2026-10-24.
- [Roblox primary documentation](https://create.roblox.com/docs/reference/engine/classes/ScriptProfilerService); checked 2026-10-24. Living API reference checked 2026-10-24.

Built into Studio/client, not a separate plugin purchase. Studio/account eligibility and installed-version availability still apply.

Apart from explicitly labeled coordinator inventory, evidence is document/repository review, not installed-version verification, package execution, live-game testing or proof that a running Claude session loaded these notes. Source metadata is dated; verify it again before adoption.

Related: [MicroProfiler - frame spikes before optimization](02%20MicroProfiler%20-%20frame%20spikes%20before%20optimization.md) · [Scene Analysis - resource ownership and repeated-use growth](03%20Scene%20Analysis%20-%20resource%20ownership%20and%20repeated-use%20growth.md) · [Luau analyzer - catch type contracts before runtime](11%20Luau%20analyzer%20-%20catch%20type%20contracts%20before%20runtime.md) · [Frame-time investigation across combat horror FPS and realistic scenes](../Workflows/W02%20Frame-time%20investigation%20across%20combat%20horror%20FPS%20and%20realistic%20scenes.md) · [Research index](../INDEX.md)
