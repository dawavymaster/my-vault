---
title: "R6 walk cycle critique checklist"
tags: [research, animation, roblox, walk, r6, critique, track-h, claude-campaign]
date: 2026-10-25
---

# R6 walk cycle critique checklist

**Purpose:** turn repeated DevForum walk-cycle critiques into a review checklist for any authored R6 walk (cutscene walks, NPC walks). SMASH's gameplay locomotion is the approved BZ1 Movement Pack 322 and is **not** to be replaced; this checklist is for new clips and for diagnosing reports.

## What critics said (own words, leads)

| Thread | Critique | Underlying fault |
|---|---|---|
| 1779706 (2nd R6 walk) | Looks like crouching; legs jut far out; "keep legs under the model" | Stride too long for rigid legs; root too low |
| 1779706 (veteran reply) | Torso bob is natural; when a leg lifts, raise the torso slightly and rotate it a little on its local X | Missing passing-position rise |
| 1779706 (follow-up) | Add an in-between so arms don't swing straight into the body; push arms out | Arm arc cuts through torso |
| 1835722 ("first decent") | Robotic: only arms move, torso doesn't | No whole-body participation |
| 1835722 | Use the default walk as reference; body rises on push-off and drops on contact | Missing up-down |
| 2781799 | Dragging feet; pick feet up more; arms set too low (top of arm should align with torso top) | No foot lift; wrong shoulder rest |
| 2781799 | Forgot the head | Head static |
| B33 (wave 1) | Legs move too fast even with no slip; add lean; make a separate sprint | Cadence mismatch |

A 2020 guide (887018) frames a walk as 10 phases, keyed 0.1 s apart at 30 fps (1 s cycle), with Alan Becker's walk tutorial as reference.

## Exact R6 checks

1. **Stride**: rigid leg length 2 studs from hip pivot. Hip swing of ±25-30° gives a step length of about 1.7-2.0 studs per foot; beyond ±35° reads as crouch-lunging. Track B's stride-to-speed note ties step length to WalkSpeed so feet don't slide.
2. **Passing rise**: root highest at the passing pose (support leg vertical), lowest at contact. Rigid-leg geometry sets the amplitude: hip height is 2 × cos(θ), so at ±25° the root must sit 2 × (1 − cos 25°) ≈ 0.19 stud lower at contact than at passing (≈0.27 stud at ±30°). A smaller bob makes the contact foot sink; a larger one makes it float.
3. **Torso**: small counter-rotation (yaw) against the hips, 3-6°.
4. **Arms**: swing opposite to legs, ±15-25°, with an in-between that keeps the hand outside the torso silhouette.
5. **Head**: stabilises; counter the torso pitch by about half.
6. **Cadence**: steps per second must match WalkSpeed / step length.

## Application to Smash Universe

Use this for cutscene walks (Aang, Aquaman, Ash, Atrocitus packages) and lobby NPCs. If an owner report says the in-game walk looks wrong, check playback speed scaling and priority first ([Animate internals](26%20Default%20Animate%20script%20internals.md)); the clip is approved.

## Failure checklist

- [ ] Legs outside the body silhouette at contact ("crouch").
- [ ] No root rise at passing.
- [ ] Torso and head static.
- [ ] Arms pass through the torso.
- [ ] Cadence not derived from speed.

## Sources and what was read

- DevForum (leads): 1779706 (https://devforum.roblox.com/t/1779706), 1835722 (https://devforum.roblox.com/t/1835722), 2781799 (https://devforum.roblox.com/t/2781799), 887018 (https://devforum.roblox.com/t/887018). All replies read.
- YouTube description: "ALAN BECKER - Animating Walk Cycles", https://www.youtube.com/watch?v=2y6aVz0Acx0. Description read; video not watched.
- Vault: [B20 foot planting and slide arithmetic](../Acting%20Locomotion%20Cinematic%20Motion/20%20Foot%20planting%20and%20slide%20arithmetic.md).

## Evidence limits

Critiqued videos were not watched; stride numbers are geometry proposals.

## Next exercise

Review one cutscene walk from the Four Cutscene packages against the six checks and log failures.

Related: [Track H index](INDEX.md) · [Run cycle](25%20R6%20run%20cycle%20lean%20and%20speed%20scaling.md) · [Sliding feet pattern](C4%20Critique%20pattern%20-%20sliding%20feet%20and%20floating.md) · [B19 walk and run personality](../Acting%20Locomotion%20Cinematic%20Motion/19%20Walk%20and%20run%20personality%20on%20the%20BZ1%20base.md)
