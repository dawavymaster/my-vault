---
title: "Animator LOD throttling for fighters"
tags: [research, animation, roblox, performance, lod, track-h, claude-campaign]
date: 2026-10-25
---

# Animator LOD throttling for fighters

**Purpose:** explain the 2026 Animator level-of-detail controls, which can make distant fighters animate at a lower rate, and decide where SMASH should opt out.

## Mechanism (official, own words)

- `Animator.PreferLodEnabled` (default true): the engine may evaluate animations less often for **remotely simulated** characters, based on distance, screen coverage and frame budget. Setting it false forces full-rate evaluation for that Animator, at a performance cost if done for many.
- `Workspace.ClientAnimatorThrottlingMode` can enable or disable throttling for all animators at once.
- `Animator.EvaluationThrottled` (read-only) is true on frames where the Animator reused the previous pose instead of evaluating. The AJU Phase 2 announcement uses it as a guard: skip procedural layering on throttled frames, because applying offsets to a stale pose fights it.

Visible effect of throttling on a distant fighter: lower apparent frame rate of limbs, which on an anime-style moveset can look like accidental stepped animation.

## Application to Smash Universe

| Character | PreferLodEnabled | Reason |
|---|---|---|
| Local player | (not remote; unaffected) | |
| Current opponent / target-locked enemy | false | The player reads its startup frames to react |
| Characters in a G cinematic | false for the duration | Camera is close; any stepping is visible |
| Background players, lobby NPCs | true (default) | Save budget |

Any SMASH procedural layer (head look, torso twist, recoil) should check `EvaluationThrottled` before multiplying into `Transform`, per the official example in [procedural layers](28%20Procedural%20layers%20on%20top%20of%20clips.md).

## Failure checklist

- [ ] Opponent animation looks choppy at mid-range (check throttling before blaming the clip).
- [ ] Procedural offsets applied on throttled frames (double-applied or jittering).
- [ ] PreferLodEnabled set false for every character (performance cost).
- [ ] LOD settings changed without a matched performance capture (see studio-performance-evidence rules).

## Sources and what was read

- Roblox reference, Animator (EvaluationThrottled, PreferLodEnabled): https://create.roblox.com/docs/reference/engine/classes/Animator. Read.
- Roblox staff announcement, AJU Phase 2: https://devforum.roblox.com/t/4656414. Read (EvaluationThrottled guard example).

## Evidence limits

How aggressive the throttling is at typical SMASH arena distances is unmeasured.

## Next exercise

In a two-client test, log `EvaluationThrottled` for the opponent's Animator at 20, 60 and 120 studs, with and without PreferLodEnabled.

Related: [Track H index](INDEX.md) · [Procedural layers](28%20Procedural%20layers%20on%20top%20of%20clips.md) · [Client-side VFX](17%20Client-side%20VFX%20from%20AnimationPlayed.md) · [A27 readability from the gameplay camera](../R6%20Combat%20Animation/27%20Readability%20from%20the%20gameplay%20camera.md)
