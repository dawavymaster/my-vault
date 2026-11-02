---
title: R6 combo contact and recovery staging
date: 2026-10-17
tags: [animation, r6, combat, combos, contact]
status: research-and-production-guidance
implementation: false
---

# R6 combo contact and recovery staging

## Make the sequence intelligible without effects

This is an original choreography and review method for SMASH. It is informed by the owner's request for forceful, readable action and by the existing animation workflow; it is not a transcript of a particular fight. Animation Mentor's published anticipation guidance motivates examining cause before reaction. Roblox's animation-event documentation confirms that named timeline markers can be observed with `GetMarkerReachedSignal()`. These markers are presentation coordination tools, not proof of damage authority. [Anticipation](https://www.animationmentor.com/blog/anticipation-the-12-basic-principles-of-animation/), [animation events](https://create.roblox.com/docs/animation/events).

Write the combo as a small sequence of changing relationships: establish distance, threaten one line, strike or miss, recover support, redirect, and finish. A barrage is still a relationship between bodies. If every hit uses an identical shoulder swing and identical flash, the result may look mechanically busy while communicating very little. Distinguish actions through direction, stance, silhouette, spacing and consequences. Avoid adding hits solely to increase the event count.

## A contact ledger for two actors

For each meaningful hit, record the attacker limb or weapon, the intended contact region, the contact time, the target's pose immediately before contact and the first motivated response. Confirm the gap from the actual camera. A frame that looks connected from the side can reveal an obvious air punch from the gameplay view. Conversely, forcing literal intersection can cause the rigid arm to pass too deeply into the target. Choose a credible presentation and verify it from more than one angle.

Do not drive the target's reaction before contact unless it is a deliberate anticipation, dodge or prediction whose intent is visible. Do not make every target response a full-body turn. Use a distinct reaction shape and preserve a plausible continuation, within the approved combat contract. R6 limitations make large silhouette changes and timing especially important; they do not justify random torso flailing or fake joint deformation.

The attacker's next strike needs preparation. A leftward swing may naturally set up a rightward counter, but the supporting stance must allow it. Give the free leg a purpose when it moves. If the feet return to the same pose after each strike while the root travels continuously, inspect for skating. If a cinematic changes the characters' distance, identify who moves and why. A hidden teleport between cuts can break continuity even when each isolated shot looks attractive.

## Preserve rhythm and spatial memory

Make one contact the dominant beat and subordinate nearby actions to it. A setup jab, a reversal and a finishing strike need not share equal emphasis. This is a proposal to test, not a mandatory three-hit structure. Protect enough quiet visual space around the strongest beat for the audience to understand the result. Short transitions can remain fast while key relationships receive a readable moment.

Use camera cuts to reveal information rather than rescue missing choreography. Before and after a cut, compare attack direction, actor positions, handedness and target orientation. If the new shot reverses the apparent line of attack, establish the new spatial relationship clearly. Review the entire passage at normal speed. Isolated attractive frames cannot establish continuity, and a contact sheet must be labeled as sampled evidence.

## Coordinate markers without inventing authority

Propose named presentation events such as preparation, release, contact accent, trail off and recovery complete. Their names should describe meaning rather than hide timing in magic numbers. The implementation owner must compare these to the current runtime and authoritative combat design. A local marker should not silently grant a hit, drag a target or impose control denial. G-only stun and knockdown still apply; cinematic instructions do not override that rule.

Claude prompt: “Show the combo without effects. Supply its support and contact ledger, identify the strongest beat, and explain how each recovery enables the next action. Inspect both a fixed camera and the intended cuts. Reject air punches, premature reactions, unmotivated foot switches and distance jumps. Only after these checks pass, coordinate the effect phases with the actual animation events and report the untested runtime assumptions.”

Related: [Direction and VFX index](INDEX.md), [Pose-to-pose support](Pose-to-pose%20support%20and%20silhouette.md), [Twitch diagnosis](Diagnose%20twitching%20before%20adding%20hit%20stops.md), [Whole-attack effect timing](Animate%20the%20effect%20across%20the%20whole%20attack.md).
