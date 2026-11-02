---
title: "01 Hwoarang - kick support and readable recovery"
tags: [research, combat-animation, r6, visual-study]
date: 2026-10-17
evidence: sampled-frames-inspected
continuous_review: false
audio_review: false
implementation_tested: false
---

# 01 Hwoarang - kick support and readable recovery

[Original source](https://www.youtube.com/watch?v=WAvVdlrHAKA) · [Local reference video](../../../../90%20Research%20Archive/Campaigns/Roblox%20Development%20Encyclopedia%202026-10-17/Media/WAvVdlrHAKA/reference.mp4) · [Combat study index](../INDEX.md)

## Observed evidence and bounded judgment

The 39.50–43.50 s samples alternate kicks, guard positions and a reset. At approximately 40.15 s Hwoarang presents an extended high kick with his torso leaning away; around 40.53–40.92 s the raised leg has returned and his hands frame a guarded upper body. The next attack changes the leg line and body height. Around 42.21–42.47 s he is briefly airborne and rotating; subsequent samples show a low landing before the guard rises again. Sparks sometimes obscure the actual contact point. The hangar floor grid makes changes of support and position easier to inspect than a blank background.

My visual judgment is that the clear contrast between extension, retraction and recovery makes this a strong kick reference. The sampled sequence supports that judgment about poses, but does not establish exact startup, invulnerability, hitstop or frame advantage.

Inspected: 16 overview samples and 32 targeted samples. Seek times are requested decoder positions, not certified engine frames. No continuous playback or audio review was performed. These observations concern the selected images; they do not rate every animation in the game or series. Source-specific description is kept brief; the following lab plan is original proposed SMASH/R6 guidance, not the source creator's workflow.

[Overview sheet](../Evidence/WAvVdlrHAKA-overview-sheet-00.jpg) · [Targeted sheet A](../Evidence/WAvVdlrHAKA-kick-sheet-00.jpg) · [Targeted sheet B](../Evidence/WAvVdlrHAKA-kick-sheet-01.jpg) · [Sampling receipt](../Evidence/WAvVdlrHAKA-kick.json)

## Original R6 exercise: a leg that belongs to a body

Build one deliberate high side kick as a study before constructing a four-hit string. Use a standard six-part body and the actual exported joint names. A straight block leg cannot fold like Hwoarang's knee. Translate the function of the preparation into a pelvis/root shift, a change in torso angle and a leg held closer to the body. Do not create a nonexistent knee channel and then silently discard it at export. That produces the misleading impression that an animation worked in Blender but broke in Roblox.

Start with five decisions: which leg supports, where that support contacts the ground, where the attack should reach, how much the body may turn, and where the attacking leg will land. Draw these on a floor plan. Pose the root over a credible support region before extending the attack leg. The torso should counterbalance rather than simply remain vertical while the leg swings out. Place the nonattacking arm so its silhouette remains separate from the chest. Keep the head facing the intended target unless a deliberate blind spin is part of the character's identity.

Author the study in a stationary preview first. Preserve the owner's approved locomotion; this exercise is an isolated combat action, not a replacement walk or run. Decide separately whether the final move advances the gameplay root. If both the gameplay mover and the animation move the actor forward, the supporting leg can slide despite a correct pose sequence. Log the root path and foot contact interval so that the animator and programmer can discuss the same error.

## Three recoveries to compare

Make three endings from the same extension: retract to the original stance, step down into an advanced stance, and rotate through into an opposite-facing stance. These are original practice variations, not claims about Tekken's move system. The first tests balance; the second tests weight transfer; the third tests whether the next action can start from a coherent orientation. A recovery is incomplete if its intended planted contact point drifts relative to its support without an intentional slide, or if the torso instantly snaps to its idle angle. Hip or root translation alone does not establish sliding: the rigid leg can rotate while a chosen support witness stays fixed. Check the witness position and reachability together.

For the advanced stance, establish the new support before releasing the previous one. For the rotating stance, use a planned turn direction and inspect intermediate rotations. A numeric angle jump may be harmless representation, while an actual visual flip is not. Evaluate the rendered result rather than comparing Euler numbers alone. For the stationary recovery, keep the contact anchor stable until the support is intentionally released.

## Quality gates for this exercise

Record front, side, rear three-quarter and gameplay-distance views with effects disabled. Mark the ankle-equivalent end of the rigid leg in each view. Do not demand a biologically articulated ankle; use the visible foot end consistently. Judge the footprint against a floor grid rather than the changing screen position, because a moving camera can make a planted foot appear to move.

Reject the pass if the support leg intersects the floor, if the attack leg passes through the torso in an unplanned arc, if both feet hover during a grounded kick, or if the recovery lands in a pose from which the next move must teleport. A little intentional exaggeration can be acceptable; unexplained constraint failure is not a style choice. Keep a successful exaggerated version and a conservative version for comparison rather than averaging them into a weak pose.

Only after the plain animation reads should a small trail and contact accent be introduced. Give the accent a directional relationship to the leg path. A bright sphere surrounding the whole actor should not be used to hide an incorrect support transfer. Visual reactions from this reference do not authorize knockdown or control denial on ordinary SMASH attacks: those remain restricted to G under the current project rule.

## Continue the comparison

[Related visual study](02%20Steve%20Fox%20-%20punches%20with%20a%20stable%20guard.md) · [Animation mechanics](../../Animation%20Research/INDEX.md) · [Spatial non-mesh VFX](../../../../03%20VFX/Development%20Encyclopedia/Spatial%20Non-mesh%20VFX/INDEX.md) · [Production lab](../Production%20Lab/INDEX.md)
