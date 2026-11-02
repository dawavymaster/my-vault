---
title: "21 Genre quality tiers need different invariants"
date: 2026-10-24
tags: [smash, godot-bridge, original-study, engineering]
note_kind: original-bridge-study
implementation_tested: false
---

# 21 Genre quality tiers need different invariants

**Original SMASH adaptation; proposed exercises are untested.** This study uses selected source reading and does not claim the imported corpus was manually studied.

## Question and source boundary

A universal low-quality switch removes particles, shadows, UI motion, and distant objects from every game style. It improves one benchmark but damages different genres in different ways. Godot's general optimization guidance emphasizes measured workload and hardware differences. The exercise below is original product reasoning, implemented later through supported Roblox controls rather than Godot settings.

## Baseline and capture

Choose four representative scenarios: a horror reveal, a trend-driven social collection scene, a realistic environment route, and an FPS firefight. For each, write the non-negotiable player information and artistic identity. Horror may depend on silhouette and audio timing; a collection game on readable rewards and social activity; realism on material and lighting hierarchy; an FPS on threat direction and target visibility.

Capture a consistent baseline for each scenario on the intended device class. Record frame-time distribution, memory, network or server cost where relevant, and matched normal-speed footage. Do not compare genres by one universal object count. Their expensive moments and acceptable simplifications differ.

## Candidate experiment

Define one quality tier as a set of explicit substitutions with reasons. Preserve critical information first, then reduce secondary detail that has low perceptual value in the tested view. For example, distant decorative residue may be reduced while the initial attack direction and contact cue remain intact. A tier should not change authoritative collision, timing, or damage to improve rendering performance.

Test transitions between tiers during the scenario, including a camera cut and an ongoing effect. Avoid repeated oscillation when measurements hover near a threshold; any automatic policy needs a stable decision rule and a clear recovery condition. If the game exposes manual settings, verify that the player's choice is respected according to the product contract.

## Quality-preserving acceptance and rollback

Accept a tier only when the measured bottleneck improves and the genre-specific invariants remain satisfied. Review gameplay clarity and emotional intent, not merely screenshot similarity. A horror setting that reveals an enemy too early or an FPS setting that hides an attack cue fails even if average performance improves.

Retain the original tier definition and make each substitution traceable. Revert a specific substitution when it harms the relevant invariant instead of discarding all performance work. Report untested devices and scenarios. For SMASH, preserve the approved UI theme, R6 constraints, BZ1 locomotion, unchanged flying characters, and current combat permissions.

## Claude prompt

“Define genre-specific quality invariants before proposing a performance tier. Capture representative scenarios, change one perceptually justified feature, and verify both measured cost and player information. Test tier transitions and provide substitution-level rollback. Do not use a universal particle-off switch as proof of professional optimization across all game styles.”

Source: [Godot 4.7 reference](../Reference/tutorials/performance/general_optimization.md). Review scope: Opening sections on performance categories, measurement, hardware variation, and controlled hypotheses read.

Related: [Bridge index](INDEX.md) · [11 Non-mesh VFX still has rendering costs](11%20Non-mesh%20VFX%20still%20has%20rendering%20costs.md) · [06 UI focus is part of gameplay state](06%20UI%20focus%20is%20part%20of%20gameplay%20state.md) · [Library index](../INDEX.md).
