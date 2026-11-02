---
title: "Janxt: staged counters and a rigid-limb kick"
date: 2026-10-17
tags: [animation, r6, combat, visual-study, sampled-reference]
status: sampled-visual-study
implementation: false
---

# Janxt: staged counters and a rigid-limb kick

## Source and evidence boundary

[Janxt — another fight animation](https://www.youtube.com/watch?v=1JEQCHBOfXo), published 2025-04-12, is an authored Moon Animator showcase, not playable-game evidence. VFX credit: @reshiftedblue. Source: 1080p60. Review: overview, 200 ms samples at 13.2–18.6, 50 ms samples at 14.8–15.4, and an enlarged 15.15-second image. No continuous playback or audio review.

[Local reference](Media/1JEQCHBOfXo/reference.mp4) · [Kick samples](Frames/1JEQCHBOfXo/kick-detail.jpg) · [Earlier exchange](Frames/1JEQCHBOfXo/exchange-a.jpg) · [Later exchange](Frames/1JEQCHBOfXo/exchange-b.jpg)

## Observed poses, not inferred rig controls

At 14.0 seconds the gray fighter's arm crosses the purple fighter's head region. By 14.4 the purple torso leans back near the wall. The 15.15–15.20 samples show the gray torso leaning away while a rigid-looking leg extends toward the purple fighter's middle; the other gray leg is lower. Purple is displaced wallward in subsequent samples. At 16.6–16.8, purple's pale forearm extends toward gray's upper body. Gray is airborne by 17.0, with a white ring near purple. Purple is upright again at 17.4–17.6. At 18.0–18.2, afterimages and another large action obscure parts of the exchange.

![Kick sequence sampled every 50 ms](Frames/1JEQCHBOfXo/kick-detail.jpg)

These frames do not reveal the joint hierarchy, prove a planted support foot, or establish continuous smoothness between samples. “Rigid-looking” describes the rendered blocks, not an inspected R6 asset.

## Production inference: make the counter legible as a change of control

The useful design question is who appears to own the next beat. A two-character animation often looks noisy when both actors perform equally strong gestures at once. For a new rehearsal, assign one dominant action to each beat and make the other actor answer it through position, guard shape, or gaze. This is an original staging recommendation, not a claim about the author's timeline.

Write the exchange as short verbs before rotating joints: threaten, avoid, counter, reset. Give each verb a spatial result. “Avoid” must change the relation between the threatening limb and the defended body; rotating an unrelated shoulder adds movement without explaining the event. “Counter” needs a new line of action that can be recognized from a distant camera. “Reset” should restore an actionable stance rather than collapse all channels into their starting values simultaneously.

For classic R6, lower-body readability should come from whole-leg orientation, hip placement through the actual rig, torso counterbalance, root travel where permitted, and camera separation. Do not insert a knee or ankle into the explanation merely because the pose resembles a human kick. If the existing joint contract cannot reach the intended contact without excessive stretching or floating, adjust the staging or distance. More keyed rotations will not make an unreachable arrangement physically consistent.

## Proposed kick authoring exercise

Start with one attacker and an inert measuring target in an offline rehearsal scene. Record the intended contact region, attack direction, body clearance, and the foot expected to carry support before the kick. Block five poses: readable guard, weight transfer, leg extension, recoil, and a stance able to start the next action. The number of authored poses is a planning device, not a mandated number of exported keys.

Evaluate the five poses from a fixed three-quarter view and the intended gameplay distance. Keep the extension readable without particles. If a leg silhouette merges with the target, move the camera or change the body angle rather than using bloom to announce what the pose cannot communicate. Compare the foot position against a ground marker while the root is moving; image-space stability alone can be produced by a tracking camera.

Next examine interpolation. A strong extension pose can still be approached through a weak arc that cuts through the torso. Inspect intermediate poses around the hip and leg sweep, including the approach to maximum extension and the direction reversal. An exported curve may introduce a tiny reversal or a long ease that changes the intended strike. Preserve the relationship between recoil and the return to support rather than easing every channel identically.

Only then add a response actor. In SMASH Universe, a visual reference never authorizes copying the source's victim launch or forced movement. Ordinary attacks must preserve the project's G-only control-denial rule. A cinematic rehearsal can document an idea, but integrating any stun, knockdown, anchoring, dragging, or input freeze remains subject to that rule.

## Claude production brief

Before authoring, open the three local sheets and the actual reference file if playback is available. State which portions were viewed. Produce a contact ledger and five-pose board tied to the real rig. Identify the expected supporting leg, allowed root movement, intended silhouette, and next-action stance. Mark every unverified inference about the reference as an inference.

Do not describe success as “anime quality” without an artifact. Deliver an effects-off render, a fixed-camera ground view, an in-engine export comparison when implementation is authorized, and a list of remaining faults. Do not repair a drifting support leg by shaking the whole body, add random jitter to imply speed, or hide the extension behind an impact flash. Do not claim knee flexion on classic R6.

## Acceptance and failure questions

Can a reviewer identify the attacking limb with effects hidden? Does the body prepare for the leg extension without an unrelated oscillation? Does the foot expected to support the body remain consistent with the root trajectory during its declared support interval? Is the return stance usable immediately, or does a secondary adjustment appear after the supposed end?

A failure in the pose board is an authoring problem. A clean board that changes after export requires an export comparison. A clean exported solo clip that twitches only in combat requires an ownership and blend audit. Keep these diagnoses separate. None of those implementation checks were performed for this research study.

## Related

- [02 Tze - early Jujutsu Shenanigans impact readability.md](02%20Tze%20-%20early%20Jujutsu%20Shenanigans%20impact%20readability.md)
- [03 Heroes Battlegrounds - approach rotation and recovery.md](03%20Heroes%20Battlegrounds%20-%20approach%20rotation%20and%20recovery.md)
- [Reachability before IK](../../Animation%20Research/09%20Evaluate%20R6%20contact%20reachability%20before%20adding%20IK.md)
- [Preserve anime timing](../../Animation%20Research/07%20Preserve%20anime%20timing%20through%20curve%20representation%20changes.md)
- [Support planning](../../../R6%20Production/Mechanics/02%20Plan%20support%20before%20moving%20the%20root.md)
- [Fighting steps and pivots](../../../R6%20Production/Mechanics/05%20Fighting%20steps%20pivots%20and%20stops%20need%20contact%20intent.md)
- [Reference-first acceptance](../../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)
