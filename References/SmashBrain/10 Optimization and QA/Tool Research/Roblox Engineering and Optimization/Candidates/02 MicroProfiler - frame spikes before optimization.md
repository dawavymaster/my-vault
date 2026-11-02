---
title: "MicroProfiler - frame spikes before optimization"
tags: [research, roblox, engineering, tools, integration, candidate]
date: 2026-10-24
evidence_status: primary-source-reviewed-proposed-pilot
implementation_tested: false
---

# MicroProfiler - frame spikes before optimization

**Type:** Built-in client and Studio profiler. **Disposition:** High-value existing tool; capture before proposing a fix.

## Source-backed capability
MicroProfiler exposes engine tasks on a per-frame timeline, supports custom script labels and saved HTML captures, and now documents Assistant/MCP analysis of paused captures. It covers engine work beyond script functions. A profiler interpretation is a diagnosis proposal, not proof that a proposed optimization preserves behavior.

## Original SMASH fit assessment
Use this when a large ultimate, newly streamed arena section or first hero spawn stutters. The question is which critical work actually extends the bad frame, not which subsystem looks visually expensive. A beam-heavy sequence may be limited by transparency, while a visually simple reveal may allocate or initialize many objects at once. Those require different fixes.

Record the scene, build, device, graphics settings, camera, active heroes, effect state, warmup and capture instrumentation. Preserve the exact bad interval as well as a normal interval. An average across an idle minute can hide the one frame that interrupts an attack. A desktop run cannot establish mobile performance, and changing the camera can change the workload enough to invalidate a comparison.

## Exact proposed pilot
Choose a reproducible ten-second interaction with one known spike. Capture at least three comparable baseline runs and identify the longest causal task chain in the spike. Write one hypothesis and one bounded change in a test copy, then repeat the same interaction. Compare raw captures and the player-visible action, not only a single headline FPS value. If script markers are added, use stable names and retain equal instrumentation on both versions.

## Failure and acceptance
A lower frame time produced by missing effects, a different hero or shorter viewing distance is not a successful optimization. Accept only when the targeted spike improves consistently beyond normal run variation, no worse tail appears elsewhere, and attack timing, readability and visual identity remain acceptable. Explain unresolved CPU/GPU overlap rather than summing unrelated bars. Keep the old implementation available for rollback; a profiler capture alone does not justify broad refactoring.

## Claude task prompt
“Use the capture to distinguish measured cost from speculation. Select one cause, state the expected change in a comparable retest, and show the same action before and after.”

## Source, maintenance and cost receipt

- [Roblox primary documentation](https://create.roblox.com/docs/performance-optimization/microprofiler); checked 2026-10-24. Creator-docs path history f7a0847f3ce85cc95c97e00e63066e2b185deae1, 2026-10-22; live page checked 2026-10-24.

Built into Studio/client, not a separate plugin purchase. Studio/account eligibility and installed-version availability still apply.

Apart from explicitly labeled coordinator inventory, evidence is document/repository review, not installed-version verification, package execution, live-game testing or proof that a running Claude session loaded these notes. Source metadata is dated; verify it again before adoption.

Related: [Scene Analysis - resource ownership and repeated-use growth](03%20Scene%20Analysis%20-%20resource%20ownership%20and%20repeated-use%20growth.md) · [Script Profiler - CPU attribution without confusing waiting](04%20Script%20Profiler%20-%20CPU%20attribution%20without%20confusing%20waiting.md) · [Network Simulator - asymmetric latency and recovery](05%20Network%20Simulator%20-%20asymmetric%20latency%20and%20recovery.md) · [Frame-time investigation across combat horror FPS and realistic scenes](../Workflows/W02%20Frame-time%20investigation%20across%20combat%20horror%20FPS%20and%20realistic%20scenes.md) · [Research index](../INDEX.md)
