---
title: Anime rhythm on a rigid R6 body
date: 2026-10-17
tags: [animation, r6, anime, timing, direction]
status: research-and-production-guidance
implementation: false
---

# Anime rhythm on a rigid R6 body

## Evidence and the actual design problem

This note contains primary-document research and original SMASH production guidance. The linked workshop articles were read; their embedded videos were not played in this pass. It is not a review of a shipped R6 clip. Animation Mentor's timing workshop describes stylistic contrast between held poses and rapid transitions; its posing workshop recommends selecting a target style before exaggerating the reference. Those are useful principles, not a universal anime timing formula. [Timing workshop](https://www.animationmentor.com/blog/tutorial-animate-with-timing-and-spacing-in-mind/), [posing workshop](https://www.animationmentor.com/blog/tutorial-push-your-animation-timing-posing/).

For SMASH, the goal is a decisive performer whose intention survives a rigid body, a moving camera and combat effects. “Anime” must name a specific movement property: a loaded silhouette held before release, a sharp directional change, deliberate hang time, an exaggerated follow-through, or a compressed transition between strong shapes. It must not become permission for unrelated limb noise. First inspect the intended reference and write what the movement communicates. A confident threat, a desperate counter and an exhausted final strike should not share the same timing curve with different colors.

## A practical rhythm pass

Block one short action with effects and camera shake disabled. Identify the moment the audience learns the intention, the departure from the preparation, the contact or closest approach, and the recovery that makes the next move possible. These are semantic landmarks, not necessarily equally spaced keys. Preserve the approved gameplay timing while testing visual staging inside it. If timing changes would alter vulnerability or player control, flag that dependency instead of quietly changing combat.

Create three timing alternatives from the same key poses. In one, lengthen the preparation relative to the transit. In another, let the action begin earlier but hold the final attitude. In the third, reserve time for a readable reversal or hesitation. These are comparisons, not prescriptions to slow every punch. View them at normal playback speed, from the intended shot and the gameplay camera. Ask which version communicates the action on the first viewing. Slow playback then explains why; it cannot establish that the normal-speed version reads.

Track the leading mass. If the attack is torso-driven, the arm should inherit a coherent direction from the body rather than begin a disconnected swing. If it is an abrupt superhuman jab, the rest of the body still needs a deliberate stance and a believable outcome. A rigid R6 torso cannot independently twist a chest and pelvis as a segmented rig does. Obtain the desired contrast through the existing root, shoulder and hip relationships, visible asymmetry and staging. Do not invent elbows or knees, or silently substitute another rig because a reference contains bends that R6 cannot reproduce.

## Holds are authored states

A hold has a purpose: reveal intent, sell confidence, preserve contact, or allow a visual consequence to register. It need not be mathematically motionless, but incidental movement must support that purpose. A small head settle can help a held threat; repeated random head rotations weaken it. Never add per-frame noise to make a pose feel alive. Build secondary motion only after the major body rhythm works, and remove it when it obscures a strong silhouette.

Stepped posing can be a deliberate style. Its evaluation still requires an unambiguous start and end pose, a consistent motion direction and an intentional cadence. An imported discontinuity is not a smear simply because it happens quickly. Compare the source and runtime at the same time position. Retain a sharp change when it is authored, visually effective and mechanically safe; correct it when it comes from transform ownership, interpolation or a bad transition.

## Claude direction prompt

“Describe the intended emotion and force before making keys. Open a relevant local moving reference and record the exact interval actually inspected. Extract three observable timing decisions without copying its rig assumptions. Show three rhythm options using the same R6 poses. Keep the approved locomotion and combat contract. Choose an option from normal-speed evidence, then inspect subframes around the fastest transitions. Report any remaining unreadable action instead of calling the result perfect.”

Related: [Direction and VFX index](INDEX.md), [Pose-to-pose support](Pose-to-pose%20support%20and%20silhouette.md), [Twitch diagnosis](Diagnose%20twitching%20before%20adding%20hit%20stops.md), [Animation quality workflow](../../../02%20R6%20Animation/Production%20Guides/Animation%20quality%20workflow.md).
