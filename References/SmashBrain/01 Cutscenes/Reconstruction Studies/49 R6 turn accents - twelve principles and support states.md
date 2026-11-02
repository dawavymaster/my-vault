---
title: 49 R6 turn accents - twelve principles and support states
date: 2026-10-26
tags: [cutscenes, R6, reference-study, production-guidance]
evidence: sampled-frames-and-primary-documents
implementation_tested: false
---

# 49 R6 turn accents - twelve principles and support states

## Evidence and uncertainty

The [VexMex animation clip 3](https://cell4.art/VAE/media/videos/04-vexmex-animation-clip-3.mp4) shows a diagnostic block figure over a checker grid with colored ground axes. Thirty-six consecutive decoded images cover approximately 0.305–0.898 seconds, alongside overview and wider interval samples. The early portion maintains a similar raised-arm diagonal, the middle changes orientation substantially, and the later portion presents an opposing stance. Front/back labels help distinguish orientation. See [dense receipts](../Records/dense021.json).

This is useful evidence of pose contrast. It is not proof of the original keyframe spacing, world-space foot positions or whether a pause came from the authoring playback. A repeated decoded pose can reflect an intended hold, recording behavior or both. Do not diagnose every hold as stiffness or smooth every accent automatically. First reproduce the intended action with a clean preview and inspect its curves separately.

## Twelve principles translated to rigid R6

1. **Squash and stretch:** compress the overall pose through root height, whole-limb angles and silhouette; expand the next pose through reach and spacing. Keep the six body segments rigid. External smear or energy layers may reinforce the impression without deforming the rig.
2. **Anticipation:** prepare the turn with a readable counterorientation or weight shift. The preparation should indicate the coming change without making every attack slow.
3. **Staging:** preserve the front/back relationship and the opponent's side. A technically large rotation can remain visually ambiguous when the torso hides the arms.
4. **Straight ahead and pose to pose:** establish intent-bearing poses and support transitions first, then explore connecting motion and overlap. Retain whichever exploratory details improve the action.
5. **Follow-through and overlapping action:** let head, arms and settling root movement resolve in a deliberate order. Independent channels should support the action, not oscillate randomly.
6. **Slow in and slow out:** control spacing around preparation and settlement. A fast release may need a sharp change; uniform easing on every channel can weaken it.
7. **Arcs:** inspect whole-hand and whole-foot paths through the turn. A smooth angle curve does not guarantee a clean world-space arc.
8. **Secondary action:** use gaze or a restrained recovery gesture to reinforce intent. Remove incidental twitching that competes with the main turn.
9. **Timing:** decide which pose needs recognition and which transition needs speed. Judge the clean playback at intended speed before drawing conclusions from stills.
10. **Exaggeration:** strengthen counterpose, reach and the contrast between preparation and release while keeping the action's purpose and support logic intact.
11. **Solid drawing:** in this 3D adaptation, inspect volume, balance, perspective and silhouette from more than the hero camera. A hidden collision or impossible support should not be accepted merely because one angle conceals it.
12. **Appeal:** make the intention and character attitude recognizable. Appeal can be aggressive, awkward or restrained; it does not require constant motion or ornamental detail.

This mapping is original production guidance, not a claim that the preview demonstrates every principle correctly.

## Diagnose feet through support states

Label each interval as planted, pivoting, releasing, airborne or landing. Define the reference frame: ground, moving platform or another actor. A planted foot should be checked against that frame; an airborne foot should not be forced into a ground lock. The rigid R6 leg has no knee, so a low pose needs a feasible combination of root movement and whole-leg rotation. If a pose only works with a hidden knee, redesign it.

Measure support in an authorized test scene by tracking a consistent foot landmark over time. Normalize tolerances to the rig's size and intended shot scale. No numerical sliding tolerance is established by this reference. Compare fixed-wide, side and final-camera captures before changing the animation. A camera orbit can make a foot seem to travel even when its world position does not.

## Claude exercise and acceptance

Create one deliberate turn with preparation, release and settlement in Eclipse. Deliver a twelve-principle checklist with a visible example or an explicit reason a principle is restrained. Show a rigid-body check, support-state table, effects-off preview and final preview. Do not replace approved locomotion. Reject unexplained pose flips, random microkeys, hidden limb bending or a return to idle that reverses direction repeatedly. The goal is purposeful contrast with a controlled recovery, not maximal key density. Pair this with the [existing R6 contact study](27%20Janxt%20fight%20-%20twelve%20principles%20for%20rigid%20R6%20contact.md).
