---
title: "Frame-time investigation across combat horror FPS and realistic scenes"
tags: [research, roblox, engineering, tools, integration, workflow]
date: 2026-10-24
evidence_status: primary-source-reviewed-proposed-pilot
implementation_tested: false
---

# Frame-time investigation across combat horror FPS and realistic scenes

**Type:** Original integration and optimization workflow. **Disposition:** Proposed; not executed.

## The decision to make
This original workflow asks which part of an unchanged player journey should be made cheaper. It does not begin with “reduce particles” or “pool everything.” The assessed built-in profilers provide different observations; use their candidate notes for documented scope. Tool availability, settings and capture output must still be verified in the actual installed environment.

Pick a specific moment: a SMASH ultimate impact, a horror creature reveal, an FPS firefight or a realistic city corner coming into view. Define what the player must still perceive. Combat requires readable anticipation and target feedback. Horror may require darkness, contrast and precise audio timing. FPS needs stable aiming and useful visibility. A realistic scene needs its intended material and lighting relationships. Those are quality constraints, not disposable overhead.

## Build a comparable baseline
Fix the device, graphics quality, resolution, camera route, actor count, effect state, network profile, source revision and warmup. Save positive capture duration and the actual sample scope. Record instrumentation so a detailed baseline is never compared with an uninstrumented candidate as if the entire difference came from the game.

Capture at least three repeats of the same journey and preserve the raw bad intervals. Measure tail frame times and the duration of visible stalls, alongside the median. Repeated captures establish ordinary variation; they do not justify a claim of statistical certainty from a tiny sample. If a problem appears only after several matches, reproduce that history rather than benchmarking a fresh empty scene.

## Hypotheses tied to observations
If the engine timeline implicates script work, use Script Profiler to identify the responsible call path and frequency. A plausible hypothesis is “each active projectile repeats an expensive broad scan despite sharing a candidate set.” The proposed change is a bounded candidate-query strategy, not lowering every effect setting. Define how much work should disappear and which collision cases must remain correct.

If rendering dominates, compare composition, view and effect overlap before reducing quality. Try limiting invisible work or reducing redundant transparent layers while retaining the main spatial cue. A low-poly mesh count does not prove cheap rendering, and a non-mesh particle solution can still be expensive when it covers much of the screen.

If the symptom is delayed confirmation with a stable frame timeline, investigate network conditions and queueing rather than calling it a frame-rate problem. CPU totals exclude some waiting, so loading or acknowledgment latency needs its own timestamps.

## Change and retest
Make one reversible change in an authorized copy. Repeat the exact baseline journey with the same instrumentation. Preserve a video or appropriate runtime observation of the result when quality is a claim. Compare the original failure interval, not a newly selected easy segment. Repeat the best-looking result under a different plausible crowd/view condition to detect a shifted bottleneck.

Fail the candidate if fewer effects or actors were active unintentionally, a different device was used, or a cleanup shortcut truncates the important impact. Do not accept “same quality” from equal object counts; compare the visible signal and the player's opportunity to respond. Conversely, do not reject every lower-cost visual implementation merely because its internals differ.

## Acceptance, rollback and prompt
Record the agreed frame-time target, observed baseline spread, candidate spread, quality findings and remaining uncertainty. Accept only a repeatable improvement with preserved gameplay and an explainable mechanism. Roll back if a rare but severe hitch gets worse, authority changes or the genre's key experience is damaged. Keep both captures and a small decision note.

Claude prompt: “Investigate the named player-visible stall. Establish comparable captures, isolate one cause, predict the result of one change and retest the identical journey. Preserve the genre's quality contract and disclose missing device or visual evidence.”

## Source, maintenance and cost receipt

- [Roblox primary documentation](https://create.roblox.com/docs/performance-optimization/microprofiler); checked 2026-10-24. Creator-docs path history f7a0847f3ce85cc95c97e00e63066e2b185deae1, 2026-10-22; live page checked 2026-10-24.
- [Roblox primary documentation](https://create.roblox.com/docs/studio/optimization/scriptprofiler); checked 2026-10-24. Creator-docs path history 676329b3e2564915f058d3e59854b6b488fbddff, 2026-07-30; live page checked 2026-10-24.
- [Roblox primary documentation](https://create.roblox.com/docs/studio/network-simulator); checked 2026-10-24. Creator-docs path history 2e6729a6d5c857340398679bfcf595ce7d5c609f, 2026-09-10; live page checked 2026-10-24.

This is a proposed workflow; no tools were installed, commands executed against the game, CI configured or content published.

Apart from explicitly labeled coordinator inventory, evidence is document/repository review, not installed-version verification, package execution, live-game testing or proof that a running Claude session loaded these notes. Source metadata is dated; verify it again before adoption.

Related: [MicroProfiler - frame spikes before optimization](../Candidates/02%20MicroProfiler%20-%20frame%20spikes%20before%20optimization.md) · [Script Profiler - CPU attribution without confusing waiting](../Candidates/04%20Script%20Profiler%20-%20CPU%20attribution%20without%20confusing%20waiting.md) · [Network Simulator - asymmetric latency and recovery](../Candidates/05%20Network%20Simulator%20-%20asymmetric%20latency%20and%20recovery.md) · [Repeated ability lifecycle - separate useful caches from leaks](W03%20Repeated%20ability%20lifecycle%20-%20separate%20useful%20caches%20from%20leaks.md) · [Research index](../INDEX.md)
