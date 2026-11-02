---
title: Claude authoring and critique prompt pack
date: 2026-10-17
tags: [claude, prompts, r6, anime, vfx, evaluation]
status: production-prompts
implementation: false
---

# Claude authoring and critique prompt pack

## What these prompts require

These are original task instructions for use with the vault. They do not change Claude's model weights, certify that Claude has viewed the archive, or establish that a future animation is perfect. Their purpose is to replace vague quality adjectives with specific retrieval, authoring and review behavior. Current owner instructions and the actual project state take precedence over old examples. This pack authorizes no live changes by itself; the implementation task supplies that scope.

Use the existing Obsidian index and current preferences to find the relevant category, character and failure evidence. Open the actual selected footage or images when a visual claim depends on them. Searching metadata, reading a note, downloading a file, viewing a contact sheet, continuous playback, listening to audio and testing an implementation are different activities. State which occurred. Several gigabytes on disk do not prove that a particular shot was studied.

The primary research basis is intentionally narrow: Animation Mentor discusses choosing a target style and shaping pose/timing beyond raw reference, and Riot describes balancing VFX identity with clarity. The detailed prompts below are this project's original operationalization of those ideas. [Posing workshop](https://www.animationmentor.com/blog/tutorial-push-your-animation-timing-posing/), [Riot Visual Effects](https://www.riotgames.com/en/artedu/visual-effects).

## Prompt 1 — retrieve evidence that changes the work

“Start with the current vault index, owner preferences, relevant character notes and the R6 animation guidance. Identify the user's concrete complaint. Retrieve a small, purposeful set of references: one for body timing, one for support/contact and one for the intended effect or shot when relevant. Reuse already inspected material where it answers the question, but open the actual media for any new visual judgment. Record local paths or source URLs, exact intervals or image regions inspected, review mode and the observation that will change your work. Do not claim to have watched a video from its thumbnail or sampled stills. If playback is unavailable, do the useful analysis you can and mark the limitation.”

The reference selection must explain a production decision. A glamorous but unrelated transformation does not answer a foot-sliding defect. A slow camera pan does not demonstrate clean fast combat spacing. Choose evidence whose action, view or failure can be compared to the task.

## Prompt 2 — author an R6 performance

“Inspect the actual rig and animation ownership before generating keys. State the action's intention in one sentence. Build a support ledger and strong key poses using the actual rigid R6 body. No imaginary elbow, knee, ankle or segmented spine controls. For each pose, identify the main force direction, the supporting leg or airborne state, the target of attention and the silhouette priority. Translate the reference's expressive intent into this rig rather than copying impossible anatomical poses. Preserve the approved locomotion and character style. Add breakdowns that produce coherent paths, then compare the action at normal speed before polishing secondary motion.”

Ask yourself whether the free arm balances or expresses something, whether the head knows its target, and whether the next move is possible from the current stance. A plausible endpoint does not justify an implausible transition. Keep the body readable without effects, dramatic lighting or camera shake.

## Prompt 3 — fix twitching with a falsifiable diagnosis

“Find the earliest interval where the animation visibly fails. Name the body part and the defect: unintended reversal, contact drift, transform pop, blend interruption, camera instability or a different observed failure. Compare source, imported and runtime behavior only as available. Disable effects and camera shake; isolate the relevant track or writer without changing unrelated gameplay. Propose one cause and the observation that would disprove it. Make the smallest correction that addresses the cause, then reproduce the same comparison. Preserve intentional sharp timing. Do not smooth every curve, add random motion, or slow the whole sequence to conceal a local problem.”

Retain evidence of a failed experiment when it clarifies the cause. Passing a numerical check is not proof of appealing motion. Conversely, a visually attractive frame is not proof that contact remains stable between samples.

## Prompt 4 — coordinate non-mesh effects with animation

“Design the effect from its spatial and temporal responsibilities. Evaluate particles, beams, trails and animated textures before defaulting to a custom mesh. For each layer, record its job, carrier, coordinate space, orientation, texture, birth trigger, visual lifetime, cancellation and quality fallback. Explain where the assembly obtains depth and where it remains a surface illusion. Coordinate preparation, commitment, contact and recovery with the animator's phase sheet. Avoid a single oversized flat picture as the complete effect. Use geometry only when its particular silhouette or surface behavior solves a stated problem.”

The animator owns readable body action; the VFX author owns a coherent visual consequence. Neither may hide the other's failure. A stronger flash is not a fix for a missing contact, and a longer animation hold is not automatically permission to extend a gameplay lock.

## Prompt 5 — critique the saved result, not your intention

“Open the saved output and inspect the result the player will see. Review normal-speed motion first. Use targeted slow motion or frames to diagnose a problem, including known fast transitions and support changes. Compare fixed camera, final camera, attacker, target and observer views where relevant. Check bright and dark backgrounds for effects. State the most important visible defect, the evidence that supports it and the proposed correction. Reinspect the changed interval. Do not call the work finished because a script ran, files exported, a contact sheet looks impressive, or a reviewer generated a high score without evidence.”

A self-score is useful only when its criteria and observed failures remain visible. “Ten out of ten” does not substitute for playback, a contact check or a missing runtime test. Treat perfection as the desired standard of care, not as a claim to issue despite known gaps.

## Prompt 6 — enforce the project boundary

“Preserve approved locomotion, Theme089/Inked Steel and the G-only stun/knockdown/control-denial rule. No anchoring, dragging, forced control pause or target freeze may be introduced into an ordinary move as a cinematic convenience. Do not alter the live roster, import E-RIDE decisions, install unrequested tools or publish the place. Apply the newer non-mesh preference over obsolete geometry-only wording. When an old note conflicts with current user direction, record the correction and use the current direction. Record completed work, inspected evidence and remaining limitations in the relevant vault notes.”

## A compact completion record

Return the change made, the evidence used, the output location, the checks actually performed and the remaining defect or dependency. Separate source-reference review from review of the newly generated output. Separate offline authoring from imported animation, live playback, replication and device profiling. If continuous playback or runtime verification was not performed, say so directly. The next session should be able to locate the exact shot and continue from the last verified state without replaying an entire transcript or inventing a success claim.

Related: [Direction and VFX index](INDEX.md), [Anime rhythm](Anime%20rhythm%20on%20a%20rigid%20R6%20body.md), [Pose-to-pose support](Pose-to-pose%20support%20and%20silhouette.md), [Twitch diagnosis](Diagnose%20twitching%20before%20adding%20hit%20stops.md), [Combo contact](R6%20combo%20contact%20and%20recovery%20staging.md), [Spatial assemblies](Non-mesh%203D%20effects%20are%20spatial%20assemblies.md), [Camera tests](Camera%20tests%20for%20beams%20particles%20and%20trails.md), [Whole-attack timing](Animate%20the%20effect%20across%20the%20whole%20attack.md).
