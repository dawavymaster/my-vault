---
title: "A falsifiable R6 animation repair benchmark"
date: 2026-10-17
tags: [animation, r6, testing, quality, claude, benchmark]
status: proposed-benchmark
implementation: false
---

# A falsifiable R6 animation repair benchmark

## Replace adjectives with evidence

"AAA," "perfect," "fluid," and "anime quality" express ambition but do not identify a successful repair. Give Claude a benchmark that can fail. Its purpose is to establish whether a particular action became more readable, less twitchy, and more grounded without weakening impact or changing approved gameplay. It does not certify every animation in the game.

Use an isolated copy of the actual classic R6 rig with the actual animation pipeline. The benchmark contains a ready pose, a short support transfer, a directional strike, a pivot or small turn, a stop, and a return to readiness. Keep the action short enough to inspect repeatedly. This is a proposed test design; no benchmark animation was created or run in this research pass.

## Lock the comparison contract

Record the source revision, rig hierarchy, body dimensions, bind transforms, action duration, authoring rate, root-motion owner, export settings, and runtime controller. Keep the same camera, floor grid, lighting, playback speed, and input sequence for before/after comparisons. Produce a neutral body-only pass and a presentation pass. Effects can improve a move but should not conceal a broken contact.

Reference selection is a separate evidence step. Open a relevant local video or image, identify the exact interval, and describe the quality being borrowed: stance transfer, silhouette, held anticipation, decisive arm spacing, or recovery. A filename, thumbnail, transcript, or downloaded file is not proof of motion review. When only sampled frames were inspected, label that limitation. Do not say that the entire multi-gigabyte library was watched.

## Seven gates

1. **Rig truth:** the technique uses joints and channels that actually exist. Any translation, scale, or visual duplicate is disclosed. The test does not silently migrate R6 or invent articulated knees.
2. **Support truth:** every claimed plant has defined contact witnesses and a declared coordinate frame. Intended slides and pivots have their own expected behavior. Record penetration and drift separately.
3. **Continuity:** inspect key times and intermediate samples around sharp changes. Preserve intended spins and accents while rejecting accidental flips, isolated pops, and discontinuous handoffs.
4. **Ownership:** each root and affected-joint transform has a clear writer or composition rule. Track weights and priorities are observed during transitions rather than inferred from clip settings.
5. **Timing:** the action's meaning is clear at normal speed. Different display cadences do not alter its intended duration. A punch remains decisive after removing camera shake and effects.
6. **Transfer:** source, baked, exported/imported, and runtime versions agree within declared tolerances. An earlier proxy experiment is not substituted for an R6 export test.
7. **Behavior preservation:** approved locomotion, responsiveness, UI, and G-only control denial remain intact. Cancellation, re-entry, and cleanup are included in the relevant runtime test.

These gates are independent. A numerical pass on drift cannot compensate for unreadable posing; attractive footage cannot compensate for a missing cancellation path. Avoid averaging them into a flattering score that hides a hard failure.

## The review loop Claude must follow

First produce the smallest action that demonstrates the reported problem. State a cause hypothesis and evidence that could disprove it. Change one causal layer where possible. Re-run the same reproduction and compare the same interval. If the twitch disappears only when all animation tracks are stopped, that suggests an ownership/blending issue but does not justify shipping the blanket stop as the final repair.

Maintain a defect table containing interval, observed symptom, likely cause, test performed, result, and remaining uncertainty. Use names such as "left sole moves during declared flat support at 0.42–0.51 seconds" instead of "animation bad." When a repair shifts the defect elsewhere, record both. This turns criticism into a tractable sequence rather than an endless request for more polish.

**Prompt:** "Work against this benchmark. Retrieve the vault's relevant source and reference evidence before editing. Show the failing interval, the smallest causal change, the matched before/after comparison, and the gates passed or still untested. Do not call the action finished while a known hard failure remains. If tools cannot inspect the required stage, report that gap and preserve the work as a candidate."

**Negative prompt:** "Do not self-award perfection, count written instructions as trained model weights, count downloaded footage as watched, inflate quality scores, rewrite unrelated locomotion, or substitute a render for actual gameplay verification."

Technical mechanisms are grounded in [Roblox AnimationTrack](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack/SetParameter), [Motor6D Transform](https://create.roblox.com/docs/reference/engine/classes/Motor6D/Transform), and [Blender Bake Action](https://docs.blender.org/manual/ru/4.4/editors/nla/editing/strip.html). The benchmark structure and acceptance gates are original production guidance, not official Roblox certification criteria.

Related: [Mechanics index](INDEX.md) · [Root/support planning](02%20Plan%20support%20before%20moving%20the%20root.md) · [Twitch diagnosis](03%20Diagnose%20twitching%20by%20separating%20animation%20owners.md) · [Blender transfer checks](04%20Preserve%20rotation%20and%20contact%20across%20Blender%20export.md) · [Animation specialist](../../../14%20Studio%20Production/Agents/Animation%20and%20Rigging%20Specialist.md)
