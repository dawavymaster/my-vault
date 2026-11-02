---
title: 36 R6 roll diagnosis - support changes are not foot sliding
date: 2026-10-26
tags: [cutscenes, R6, reference-study, production-guidance]
evidence: sampled-frames
implementation_tested: false
---

# 36 R6 roll diagnosis - support changes are not foot sliding

## Consecutive source evidence

[Thundey's sparring reference](https://www.youtube.com/watch?v=0CKOoDy3Ols) was already in the library. This pass inspected thirty-six consecutive decoded frames with source timestamps from 8.800000 through 9.383333 seconds. [Dense-frame receipt](../Records/dense019.json) retains the images; [contact-state annotations](../Records/contact-annotation019.json) distinguish image observations from inferred support. This is a short decoded sequence, not uninterrupted viewing of the film, an audio review or access to the animator's curves.

The body descends with raised arms and a changing torso angle near 8.8 seconds. Around 8.866–8.933, the feet appear near the floor while the torso leans back. The body lowers toward its back around 8.95–9.0; the whole legs rise as the roll continues. Around 9.15–9.333 the body inverts, with a limb and head region near the floor. A second actor enters the upper-right part of the composition around 9.35–9.383. These observations do not identify exact collision contacts. Perspective, shadows and occlusion prevent measuring real support forces or three-dimensional foot drift from these images alone.

## Diagnose the intended contact state first

Foot sliding is a useful diagnosis only during a beat that intends a planted foot. During a roll, a foot can leave the floor, move through an arc and return while support transfers through other body regions. Pinning both feet throughout would destroy the action. Classify each beat as planted, pivoting, releasing, airborne, rolling or recovering before changing keys. A pose can deliberately be unstable because the next pose catches it; it becomes an error when the intended recovery never arrives or the camera makes the support unreadable.

For rigid R6, keep the limbs as solid segments. Build the roll with root travel, torso orientation and whole-arm/whole-leg placement. Do not invent knees to make a human reference fit. Establish the body envelope and floor clearance in a side view. Then inspect a front or three-quarter view for silhouette collisions that the side view hides. The head should not visibly pass through the floor merely because the root curve looks smooth. A physical collision system and a choreographed visual contact are different things; specify which controls the shot before adding corrective movement.

Use an authored support ledger: frame or time, intended support region, release event, root height, facing and next catch. Capture a fixed camera with effects disabled. Mark the relevant limb endpoint only during its intended contact interval. Compare it against a stationary floor marker while accounting for root motion. If it drifts when it should remain planted, inspect the root and joint curves together. If it moves during a declared release, ask whether the departure is readable before treating it as a defect.

## Apply the principles to this specific action

Anticipation is the decision to yield or evade before the roll. Staging separates the two fighters' silhouettes. Timing determines whether the catch feels deliberate or accidental; spacing determines how quickly the body passes through inversion. Arcs apply to whole rigid segments. Follow-through appears in the delayed return of arms or the settling torso, while secondary action must not obscure the next threat. Exaggeration can enlarge the initial lean and final recovery pose without adding random rotation on every frame. Appeal comes from a coherent intent and readable body shape, rather than anatomical realism alone.

For the complete twelve-principle mapping, use [the rigid R6 principles study](27%20Janxt%20fight%20-%20twelve%20principles%20for%20rigid%20R6%20contact.md). Squash and stretch must be expressed through pose compression and expansion within the project's rigid-body rule. Pose-to-pose planning defines the support changes; a straight-ahead pass can explore transitions, followed by a consistency check. Solid drawing becomes solid three-dimensional volume and balance. Slow-in/slow-out should support the intended effort; easing every impact into softness weakens it.

## Claude exercise and failure criteria

Author an original dodge-roll-recovery in Eclipse with three readable intent poses and an explicit support ledger. Export only through a verified workflow when required. Deliver a fixed-wide review, the intended camera, and a consecutive-frame contact strip. Reject floor penetration, accidental axis flips, identical spacing through every phase, a final pose that cannot lead into the approved movement, and effects that hide the body at every critical contact. Compare normal speed before polishing curves. No implementation was performed here, and no numerical slip threshold is asserted as universal. The important improvement is to diagnose the intended state before applying a correction that may erase deliberate animation.
