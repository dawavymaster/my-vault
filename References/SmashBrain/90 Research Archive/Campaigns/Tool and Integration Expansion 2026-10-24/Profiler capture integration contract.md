---
title: Profiler capture integration contract
date: 2026-10-24
tags: [profiling, integrations, optimization, evidence]
evidence: installed-skill-review-and-readiness-probe
implementation_tested: false
---

# Profiler capture integration contract

Related: [Integration index](INDEX.md) · [Current audit](Current%20connection%20audit.md) · [Acceptance exercises](Integration%20acceptance%20exercises.md)

The installed Studio profiling guide exposes a concrete route beyond screenshots: LibMP can inspect MicroProfiler data. During this research, requiring the documented builtin module succeeded and its backend readiness check returned true. Library and data-format identifiers both returned65537. These are raw identifiers, not a guessed semantic release number. [Local readiness receipt](Records/libmp-readiness.json)

No profile was captured, no profiler UI was opened, no capture state or frame limit was changed, and no live game script was modified. This note specifies a future adapter and its acceptance conditions; it does not claim that the game has been optimized.

## Preserve the meaning of the captured interval

The installed guide describes a bounded recent-frame buffer and explicitly recommends a snapshot for external multi-step analysis. A small buffer cannot stand in for a long continuous benchmark. Record the number of available frames and their actual coverage; do not label a few seconds of history as a sixty-second run merely because the game had been running that long.

A future adapter should preserve regular and absolute frame IDs, gaps, clock domain, units and capture metadata. It should retain the snapshot or a reproducible dump alongside derived tables. If captures are stitched, the discontinuities must remain visible. A periodic sample can miss rare stalls and must not be relabeled consecutive.

For the initial experiment, inspect an already available capture or create a deliberately scoped capture in a disposable test session. Record initial profiler state so any changed settings can be restored. Do not accidentally clear useful counter history by changing a frame limit without noticing the consequence. This is why a readiness probe was the appropriate boundary for the current tool-research task.

## Separate frame duration from attributed work

A scope's inclusive duration contains its children; summing parent and child double-counts work. Parallel thread totals can exceed elapsed wall time. A scope crossing a frame boundary must be apportioned to the relevant interval rather than assigned wholly to the frame where it exits. GPU timestamps and CPU timestamps cannot be mixed casually; missing or invalid GPU boundaries require an explicit label and an appropriate interpretation.

These distinctions should determine the adapter schema. Keep frame-duration samples separate from scope-attribution tables. A large category total may identify work volume, while the critical path determines the frame bottleneck. Do not turn a convenient sum into a misleading FPS estimate.

## Resource lifetime and adapter output

The installed guide distinguishes copied data from temporary views and requires explicit disposal for certain session, iterator and array objects. Any adapter must prove cleanup on success, failure and cancellation. Prefer small extracted tables with clear ownership rather than retaining a large graph of temporary views across tool calls.

The existing local performance-review utility expects prepared frame-duration JSON and comparable scenario metadata. Build an adapter only when an actual capture workflow is selected. Validate units, positive durations, sample coverage, missing values and frame ordering before passing data to that utility. It is not currently a universal LibMP or profiler-dump parser.

## Proposed acceptance tests

Use a known short fixture and inspect the same interval in the profiler UI and the exported table. Include a deliberately named scope, a nested scope, a boundary-crossing scope and a capture gap. Verify that totals do not double-count, gaps survive export and resources are disposed after an injected failure. Then compare a repeated real workload with its visual-quality evidence intact.

Only after that witness passes should the adapter be treated as a reusable connection between Studio and local optimization reports. Backend readiness is an encouraging prerequisite; correctness of the analysis remains a separate engineering task.

Primary routes: installed Roblox `rbx-perf-profiling` guide inspected2026-10-25 UTC; [Roblox MicroProfiler documentation](https://create.roblox.com/docs/performance-optimization/microprofiler); [creator LibMP releases](https://github.com/Roblox/libmp/releases). The latter URL is supplied by the installed guide; this pass did not download a release.
