---
title: "Runtime ownership before animation polish"
tags: [cutscenes, r6, production, research]
date: 2026-10-26
status: source-study-and-original-production-guidance
implementation_tested: false
---

# Runtime ownership before animation polish

## Verified engine facts

Roblox evaluates concurrent tracks by priority per joint. Lower-priority evaluation stops for a joint when accumulated weight reaches one; tracks at the same priority blend by their weights. Core is the lowest priority despite its numeric enum value being 1000. [AnimationPriority](https://create.roblox.com/docs/reference/engine/enums/AnimationPriority). The official Markdown description was read on 2026-10-26 because the rendered HTML omitted much of its prose.

AnimationTrack exposes current and target weights and fade timing; weight changes need not happen instantly. [AnimationTrack](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack). Motor6D transforms are applied in a deferred batch after PreSimulation. An Animator normally overwrites Transform after PreAnimation and before PreSimulation. [Motor6D](https://create.roblox.com/docs/reference/engine/classes/Motor6D). These facts explain possible ownership conflicts; they do not diagnose the current game without inspection.

## Why a good exported clip can look twitchy

A clean animation file is only one contributor to the displayed character. Another track may animate the same shoulder. A procedural script may write the same joint. A controller may repeatedly restart a track instead of allowing it to continue. The root may be driven by movement while the clip assumes a stationary body. A camera shake can make stable footwork appear unstable. The first task is to distinguish an authored motion problem from a composition or runtime problem.

Create an ownership table for the root, torso, neck, shoulders and hips. For each state, list the intended writer, its priority or update phase, its entry behavior and its release behavior. Do not assume a track is upper-body-only because its name says so. Inspect which joints actually contain poses. Even an apparently neutral key on a leg may contribute to a blend. Compare the exported data with the intended mask before changing animation curves.

Use the approved movement pack as a constraint. If an attack is intended to allow normal lower-body movement, author and test that division deliberately. If it is a paired cinematic with authored feet, stage it in an isolated scene and define the handoff back to the approved controller. Do not overwrite the locomotion set to make one showcase look cleaner. Current combat exceptions and movement rules remain authoritative; a reference video cannot introduce an unauthorized freeze or displacement.

## A controlled diagnostic sequence

First play the clip on an isolated R6 rig with no extra track and a fixed camera. If the defect is present, inspect the exported poses, curve interpolation, support plan and loop seam. Next introduce the expected locomotion layer. If the defect appears only then, inspect joint coverage, priority, weights and transition duration. Next introduce any procedural offsets, then the actual camera. Add one contributor at a time so the first failing combination identifies a useful boundary.

Log track start/stop events, time position, priority and weight at bounded intervals during the diagnostic. Avoid dumping every property every frame into an already stressed client. A log can show repeated starts or a weight that never reaches its intended state, but it cannot prove the resulting motion looks good. Pair the log with a normal-speed capture and selected frames. Do not 'fix' a race by randomly increasing fade time until the visible twitch is blurred.

Test entry while standing, entry while moving, cancellation, normal completion and immediate replay. Test a scene skip if the cutscene supports it. Ensure the outgoing layer releases its joints and the camera returns to its intended owner. A flawless middle section can still fail at the boundaries, which are often the moments a player encounters most frequently. Keep any temporary diagnostic connections and objects scoped so they are removed afterward.

## Production prompt

Ask Claude: inspect the relevant current scripts and animation data; identify every writer of the affected joints; reproduce the defect on an isolated rig; add contributors one at a time; show the first failing combination; then propose the smallest correction. Require evidence that the approved locomotion and current combat rules remain intact. Do not accept 'made it smoother' without before/after capture of the same event.

This is a source-backed diagnostic workflow, not a live-game fix or a tested implementation. A creator portfolio also describes an upper-body combo intended to leave lower-body movement to blend trees, which is a useful design example but not proof of compatibility with this project. [Yahy portfolio](https://yahy-portfolio.carrd.co/). Related: [R6 index](INDEX.md), [raw-versus-finished study](../01%20Cutscenes/Reconstruction%20Studies/09%20Dempsey%20Roll%20-%20raw%20motion%20before%20spectacle.md), [owner preferences](../99%20Vault%20Administration/Rules/Owner%20preferences.md).
