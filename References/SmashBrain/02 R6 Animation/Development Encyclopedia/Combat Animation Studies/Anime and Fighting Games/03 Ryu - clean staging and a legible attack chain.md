---
title: "03 Ryu - clean staging and a legible attack chain"
tags: [research, combat-animation, r6, visual-study]
date: 2026-10-17
evidence: sampled-frames-inspected
continuous_review: false
audio_review: false
implementation_tested: false
---

# 03 Ryu - clean staging and a legible attack chain

[Original source](https://www.youtube.com/watch?v=iAs1p3LVdAs) · [Local reference video](../../../../90%20Research%20Archive/Campaigns/Roblox%20Development%20Encyclopedia%202026-10-17/Media/iAs1p3LVdAs/reference.mp4) · [Combat study index](../INDEX.md)

## Observed evidence and bounded judgment

The 15–19 s samples use a plain gridded training stage and a side view. A low attack extends near 16.55 s and retracts by the following samples. After a reset, the attacker jumps at roughly 17.58 s, reaches a compact airborne pose, then presents an extended attack near 18.23 s. He lands close to the target and follows with a standing strike near 18.74 s. The target's posture changes around the visible contact accents. Background simplicity makes body positions comparatively easy to separate.

My judgment is that this clip is particularly useful for comparing distance and silhouette without cinematic clutter. It does not reveal the game's full input history, cancel rules or current move data. The upload is an official 2023 introductory guide, not proof of today's balance values.

Inspected: 16 overview samples and 32 targeted samples. Seek times are requested decoder positions, not certified engine frames. No continuous playback or audio review was performed. These observations concern the selected images; they do not rate every animation in the game or series. Source-specific description is kept brief; the following lab plan is original proposed SMASH/R6 guidance, not the source creator's workflow.

[Overview sheet](../Evidence/iAs1p3LVdAs-overview-sheet-00.jpg) · [Targeted sheet A](../Evidence/iAs1p3LVdAs-confirm-sheet-00.jpg) · [Targeted sheet B](../Evidence/iAs1p3LVdAs-confirm-sheet-01.jpg) · [Sampling receipt](../Evidence/iAs1p3LVdAs-confirm.json)

## Original R6 exercise: make an ordinary action readable

Construct a small test scene with two neutral R6 rigs, a floor grid and a fixed gameplay camera. Keep the target stationary for the first pass. Make a single low strike, a short leap and a landing punch as separate clips before chaining them. The purpose is to expose how the rig covers space. Do not copy the example's hit timings or assume a three-dimensional arena should use a side-on fighter's spacing.

Define a visual range envelope for each action: the attack limb's furthest intended position, the root's allowed movement and the recovery footprint. In the test scene, move the target slightly inside and outside that envelope. If the same pose seems to reach both because the root is being teleported, the animation is not providing reliable range information. Make the gameplay system's movement visible in the review overlay.

For the leap, author a readable takeoff and landing rather than only an attractive midair pose. R6 can compress its silhouette through torso tilt and leg orientation without inventing knee bones. Use body height carefully; lowering the visible torso into the ground is not a valid substitute for a crouch. A landing must hand ownership back to approved locomotion cleanly. Test the action while facing different directions and with the gameplay camera behind the actor, because a silhouette that works from the side can collapse from the player's view.

## Remove visual confounders

Use the same camera distance, field of view, playback speed and target proportions when comparing revisions. A closer camera can make the new version look stronger without improving its actual motion. A brighter contact effect can conceal a worse hand path. Save comparison clips with a visible version label and frame/time overlay, then make the first judgment with those embellishments absent.

A useful comparison contains the old and new animations under identical conditions, not two unrelated gameplay montages. Record successful hits, misses and interrupted actions. The miss exposes overcommitment and recovery; interruption exposes blend ownership; the hit reveals contact staging. None can substitute for all three. Do not call the action polished because one selected success clip looks good.

## An original chaining protocol

Make the ending pose of action A and the starting pose of action B compatible before adding a blend. Compare their support leg, root orientation, arm positions and target direction. If they disagree fundamentally, either add a deliberate transition or revise the chain. A long blend can turn a committed punch into a vague mushy gesture, while a zero-time switch can expose a discontinuity. Choose a transition based on the movement's purpose and test it visibly.

Keep a separate gameplay specification for when a second input is accepted, buffered or ignored. The animation study should annotate intended contact and recovery, but should not invent undocumented mechanics. Server authority, animation markers and client presentation must agree about the chosen action without trusting a client's visual state as proof of damage.

Score the result on range honesty, pose readability, support continuity and the transition back to player control. Add style only after these pass. For this project, preserve the G-only control-denial rule even when a reference target visibly reels; a local illustrative target reaction is not permission to add gameplay stun to every combo hit.

## Continue the comparison

[Related visual study](02%20Steve%20Fox%20-%20punches%20with%20a%20stable%20guard.md) · [Animation mechanics](../../Animation%20Research/INDEX.md) · [Spatial non-mesh VFX](../../../../03%20VFX/Development%20Encyclopedia/Spatial%20Non-mesh%20VFX/INDEX.md) · [Production lab](../Production%20Lab/INDEX.md)
