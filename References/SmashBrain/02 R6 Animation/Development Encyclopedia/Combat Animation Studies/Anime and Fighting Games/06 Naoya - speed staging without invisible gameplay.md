---
title: "06 Naoya - speed staging without invisible gameplay"
tags: [research, combat-animation, r6, visual-study]
date: 2026-10-17
evidence: sampled-frames-inspected
continuous_review: false
audio_review: false
implementation_tested: false
---

# 06 Naoya - speed staging without invisible gameplay

[Original source](https://www.youtube.com/watch?v=nMImSlX845A) · [Local reference video](../../../../90%20Research%20Archive/Campaigns/Roblox%20Development%20Encyclopedia%202026-10-17/Media/nMImSlX845A/reference.mp4) · [Combat study index](../INDEX.md)

## Observed evidence and bounded judgment

The 21–25 s samples begin with a largely still side composition, reveal Naoya behind Yuji, cut closer as Yuji turns, then show facial impact and a larger fall/rotation. Close-ups, strong foreshortening and a change to a wider body view carry different parts of the exchange. Much of the lower body is absent in the close shots. The title's '24 frames per second' is not evidence for a recommended Roblox animation rate or for the exact number of unique drawings.

My judgment: the contrast between stillness and sudden displacement communicates speed, while the face turn gives the impact a readable direction. This is a useful cinematic staging reference. It is insufficient evidence for fair arena telegraphs, support-foot correctness or the target's runtime control state.

Inspected: 16 overview samples and 32 targeted samples. Seek times are requested decoder positions, not certified engine frames. No continuous playback or audio review was performed. These observations concern the selected images; they do not rate every animation in the game or series. Source-specific description is kept brief; the following lab plan is original proposed SMASH/R6 guidance, not the source creator's workflow.

[Overview sheet](../Evidence/nMImSlX845A-overview-sheet-00.jpg) · [Targeted sheet A](../Evidence/nMImSlX845A-rush-sheet-00.jpg) · [Targeted sheet B](../Evidence/nMImSlX845A-rush-sheet-01.jpg) · [Sampling receipt](../Evidence/nMImSlX845A-rush.json)

## Original R6 exercise: a readable burst

Design a short burst attack with three explicitly different presentations: an observer-friendly cutscene, the attacker's gameplay camera and the target's gameplay camera. Keep the underlying movement path consistent. If the action is comprehensible only because the camera cuts to a close-up, it has not yet solved the gameplay readability problem. A cinematic can reveal a surprise; a repeatable competitive action usually needs an interpretable cue appropriate to its rules.

Author a compact preparation, a directional movement, a visible strike shape and a recovery. Decide what the target can actually perceive before the contact. Do not hide the entire preparation in a camera effect and then call the result fast. A small but clear shoulder or stance cue can give the action identity without stretching it into a slow windup. The right duration must be tested within the actual move design; this note does not prescribe universal frame counts.

The R6 head is a rigid part. Express the response with a controlled head/torso relationship rather than a human facial deformation the rig cannot produce. Keep the head attached and avoid a sudden neck rotation beyond the intended silhouette. The target's visible response should remain consistent with the project's control rules: ordinary moves may not inherit cinematic stun or knockdown merely because the reference includes a fall.

## Separate authored speed from implementation instability

Use a trace of the intended root position over time in the isolated test. A high-speed path should still have a defined beginning, trajectory and destination. A one-frame network correction is not a designed teleport. If the ability is an intentional teleport, label it as such and design distinct departure and arrival communication. Do not conceal unknown replication behavior behind an effect cloud.

Compare local and remote observer recordings. A locally predicted action may look clean to its owner and jerk on another client. The visual review should identify which client produced each capture and whether the same event was observed. This is especially important when the move contains a sudden displacement, because a small correction may be visually large relative to its short duration.

## Camera grammar without camera dependence

Use close shots for expression and wide shots for spatial proof. Avoid evaluating a kick's support from a chest crop or a punch's reach from an extreme perspective alone. In the lab, return to a static wide view after the cinematic version and verify that the action still connects. The camera should accent a motion that exists; it should not be the only mechanism that gives the impression of motion.

For an optional non-mesh speed accent, draw a narrow directional trail or briefly emit particles along the traveled path. Record whether the effect is attached to the actor, released into world space, or follows a separate path. A long trail that updates from the wrong frame can cut across the actor and create apparent twitch even when the animation itself is stable. Debug the body and effect independently, then combine them.

Deliver a fault table with timestamps for unreadable preparation, unexplained root correction, contact ambiguity, head overshoot and recovery discontinuity. Do not assign a perfect score because the footage is dramatic. The final criterion is whether the move remains readable, controllable under its intended rules and reproducible across target playback conditions.

## Continue the comparison

[Related visual study](04%20Naruto%20and%20Sasuke%20-%20purposeful%20hand-to-hand%20choreography.md) · [Animation mechanics](../../Animation%20Research/INDEX.md) · [Spatial non-mesh VFX](../../../../03%20VFX/Development%20Encyclopedia/Spatial%20Non-mesh%20VFX/INDEX.md) · [Production lab](../Production%20Lab/INDEX.md)
