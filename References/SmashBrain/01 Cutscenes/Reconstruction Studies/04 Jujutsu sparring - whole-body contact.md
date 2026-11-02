---
title: "04 Jujutsu sparring - whole-body contact"
tags: [animation, r6, combat, anime, visual-study]
date: 2026-10-26
status: research-and-original-guidance
implementation: false
---

# 04 Jujutsu sparring - whole-body contact

## Source and scope

[Jujutsu Sparring Match — ROBLOX Fight Animation](https://www.youtube.com/watch?v=0CKOoDy3Ols), Thundey. The reused local file decodes to35.2seconds. Twelve overview samples and16 targeted samples from4–10seconds were inspected. This is a sampled visual analysis, not continuous motion review. The apparent rig is blocky and suitable for studying R6-style staging, but the source project and exact joint definitions were not inspected. [Overview](../Study%20Frames/2026-10-26/0CKOoDy3Ols-overview.jpg) · [detail](../Study%20Frames/2026-10-26/0CKOoDy3Ols-detail.jpg).

## What the samples actually show

At4.0,4.4and4.8seconds the foreground grouping is similar: a dark-clothed actor with a projecting arm stands near several others, including a blue-haired figure at the right edge. At5.2a pale muscular-textured block arm and torso enter very close to camera, changing the scale and obscuring much of the previous group. The5.6sample opens to a wide, tilted floor view with two fighters separated by visible distance. This changes the audience's information from a crowded character grouping to a clear contest between two positions.

At6.0the pale actor leans strongly toward the dark actor. At6.4that body is much lower beside the dark figure. At6.8one long pale limb projects upward while the torsos overlap. At7.2the pale actor is low or horizontal in front of the dark actor. Samples7.6and8.0show both figures compressed close together near the ground. At8.4a close view places a pale body underneath a dark body and limb. At8.8the dark actor is airborne with a compact rotated silhouette;9.2shows a low recovery;9.6shows the pale actor displaced far away. The sequence supports an interpretation of approach, close exchange, changing leverage and separation, but it does not reveal the exact hand contact on every intermediate frame.

## Why this is useful for the owner's animation problem

The changes are expressed by entire silhouettes and distances. The useful lesson is not to copy a sequence of shoulder angles while leaving the root and torso static. The approach changes actor spacing, the close exchange changes height and orientation, and the recovery changes support. If Claude only rotates arms, the result may technically contain the correct punches while lacking the large body changes that make the exchange readable.

The source also provides a caution. At several sampled moments the figures overlap enough that hand contact is difficult to identify. A reconstruction should not describe unseen contacts with false certainty. Reopen the source at finer intervals and compare silhouettes from the intended camera. A diagnostic side camera can reveal the candidate's geometry, but it cannot prove the source used the same depth arrangement. The aim is a coherent candidate that matches visible relationships and survives a second viewpoint where appropriate.

## R6 authoring exercise

Block the exchange with two plain rigid R6 rigs. Use no hair, effects or elaborate clothing in the diagnostic take. Mark each actor's root trajectory in the ground plane and mark the intervals when a foot, hand or body surface should maintain contact. Assign one intended support foot during grounded pivots, and explicitly allow a step or slide only where the action calls for it. A foot that simply drifts because the torso turns around the wrong pivot is a defect, not stylization.

Create a small set of decisive poses: separated readiness, committed approach, compressed close exchange, reversal or redirection, airborne release and grounded recovery. For each pose, choose the line of action and a clear negative space between the limbs and torso. R6 cannot articulate a human elbow or knee, so translate an anime pose through shoulder and hip angles, root attitude, torso offset and camera. Preserve the intended force direction even if the literal anatomy cannot be copied.

Review pose spacing before adding keys. If the approach has even travel at every instant, it may lack a readable preparation and commitment. If the close exchange changes direction every frame, it may become twitchy. Hold a meaningful preparation, accelerate into the decisive change, let the receiver respond, and give the new support arrangement time to register. These are proposed improvements to the candidate, not measured source curve values.

## Apply the12principles concretely

Squash and stretch becomes compression and extension of the whole pose while keeping the rigid parts intact. Anticipation is a readable preparation before the approach. Staging is the switch from crowded grouping to a clear two-actor relationship. Pose-to-pose planning establishes the decisive contacts, while straight-ahead exploration may be used for a small overlapping recovery. Follow-through belongs to the head and free limbs after the torso's main change. Slow-in and slow-out are deliberate spacing decisions, not universal easing on every attack.

Arcs guide the attack extremity and free limb paths. Secondary action can express attention or recovery without changing the support foot. Timing assigns different durations to preparation, commitment and consequence. Exaggeration increases the important directional contrast rather than multiplying every rotation. Solid drawing translates here into coherent3D volume, balance and perspective. Appeal is the clarity and character of the performance, including distinct readiness and recovery poses rather than generic idle offsets.

Those principles should become review questions attached to intervals. If the contact pose is appealing but the foot slides, fix support before adding more exaggeration. If the root path works but the arm is unreadable from camera, adjust staging or silhouette before increasing speed. If the figure snaps on export, inspect track ownership, interpolation and naming before blaming the reference.

## Practical handoff to Claude

Supply the local source, the two contact sheets and a short list of chosen source moments. Require a pose ledger with support, body facing, intended target, visible contact evidence and uncertainty. Ask for an animation-only preview before effects. Ask for a world-space foot diagnostic during the intended planted interval and a normal-speed review of the entire exchange. The final claim must say whether the exported animation was actually reviewed in Roblox, merely previewed in Eclipse, or only planned.

Current SMASH locomotion and approved combat rules still govern integration. A cinematic reference is not authority to add arbitrary long control denial. The source can inspire staging and force expression while the gameplay state machine retains its approved timings. No animation file or live-game change was made by this study.

Related: [Twelve principles acceptance](../Studio%20Mastery/Visual%20Evidence%20and%20Character%20Studies/55%20Twelve%20animation%20principles%20as%20R6%20acceptance%20checks.md), [Reconstruction method](01%20Evidence-based%20scene%20reconstruction.md), [Animation hub](../../02%20R6%20Animation/INDEX.md).
