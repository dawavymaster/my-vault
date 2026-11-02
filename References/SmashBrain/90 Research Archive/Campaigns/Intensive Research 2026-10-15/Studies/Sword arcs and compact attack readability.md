---
title: "Sword arcs and compact attack readability"
tags: [research, animation, vfx]
date: 2026-10-15
---

# Sword arcs and compact attack readability

Related: [Research index](../INDEX.md) · [Weapon mass study](Weapon%20mass%20and%20the%20twelve%20principles.md) · [Animation diagnosis](../Prompts/Animation%20diagnosis%20and%20contact%20polish.md)

## Reference and inspected range

[Roblox Studio — Sword Combat 2](https://www.youtube.com/watch?v=TzhIKHlpWvM), uploaded by hazu, is a compact weapon-animation showcase. Its frames explicitly say Not for Any Game. It is therefore a portfolio motion reference, not proof of a released combat system, a networked match or successful player testing. [Local video](../Media/Tutorials/TzhIKHlpWvM.mp4) · [Overview](../Evidence/TzhIKHlpWvM-s5-overview-sheet.jpg) · [Targeted arc samples](../Evidence/TzhIKHlpWvM-s5-target-sheet.jpg).

The local file probes at 9.61 seconds, while discovery metadata rounded the duration to ten seconds. Sixteen overview samples and sixteen closer samples from 0.45 to 1.20 seconds were inspected. Some overview samples show recovery or idle poses and the final sample is black. They are retained in the evidence ledger rather than silently removed to exaggerate the amount of action reviewed. The study does not claim that every rendered frame was examined or that animation curves, input delays or hit detection were accessible.

## Visible motion and presentation

The character has a black upper body, yellow arms and green legs, with a bright blue sword against a blue-gray checker floor. Large simple blocks stand in the background under a cyan sky. In the targeted samples, the sword begins low beside the body. Around 0.70 seconds it rises outward; by 0.75 seconds the arm and blade extend away from the torso. At 0.80 seconds the body has turned and the weapon crosses the upper-body region. The 0.85–0.95-second samples carry a bright curved streak around the front/side of the character. By 1.00–1.20 seconds the streak has largely disappeared and the actor is in a lowered recovery pose.

These timestamps identify sampled states, not exact transition boundaries. A contact event cannot be inferred because no struck opponent appears in this interval. The useful observation is the separation between preparation, crossing arc and recovery. The streak helps expose the blade's broad direction while leaving enough of the torso visible to understand who produced it. The background grid also provides a visual reference for displacement, though a few stills cannot prove that planted feet are perfectly locked.

## Why this is useful for an arena fighter

An ordinary attack is repeated many times. Its silhouette needs to remain comprehensible when the player is thinking about range, escape routes and an opponent's next action. The showcase's restrained trail suggests a useful baseline: body motion communicates the action, while the trail briefly clarifies the path. A new SMASH move should not need a cinematic camera cut or a full-screen overlay to make an ordinary swing understandable. The attack should still read after the effect is disabled.

Separate the apparent slash path from the actual gameplay footprint. A beautiful arc can extend farther than the intended hit region, creating apparent unfairness. Conversely, a hitbox larger than the visible blade and trail makes a defender feel hit by empty air. A future test should display the approved collision region during development and compare it with the most legible portion of the animation. This is an inspection requirement, not a proposal to change damage, reach or control rules. In particular, a normal slash must not acquire stun or knockdown merely because its new animation looks forceful.

The lowering recovery pose also gives a design lesson: recovery is an action, not a blank gap between attacks. After a swing, the hand, shoulder and torso need to arrive somewhere that supports the next allowed move. An immediate return to an upright idle can remove the sense of momentum. But retaining a dramatic recovery after the player has legally resumed movement can feel unresponsive. Author a visually credible exit into the existing movement system, then verify that animation and controls agree about when the player regains freedom.

## Blender diagnosis before creating a replacement

For a future approved implementation, first inspect the existing animation and weapon attachment. Place a temporary marker at the blade tip and inspect its path from above and from the gameplay view. A strong pose can still generate an unwanted kink if the wrist changes direction abruptly between keys. Check whether the kink comes from the authored wrist curve, a parent-space change, a blend from the previous attack, or an incorrect attachment orientation. Fixing the actual source is more efficient than hiding it under a wider trail.

Inspect the root, hips and shoulders in relation to the same swing. A torso turn with completely inactive hips can look like a toy rotating at the waist. Conversely, a large whole-body spin may imply travel that the gameplay root does not perform. Keep the existing root-motion policy as the baseline. Shape the pose within that policy and reserve new movement mechanics for separately approved design work. On blocky rigs, large masses and silhouette carry more expression than finger detail, so spend effort on shoulder lead, body lean and foot placement before polishing an invisible hand curl.

Check the incoming and outgoing blend states with the real predecessor actions. The same slash can be smooth from idle and broken after a dash. A blend that interpolates directly between two distant weapon orientations may sweep through the character's head. That path may exist even when both endpoint poses are clean. Use a controlled transitional pose or a suitable existing blending solution, with the weapon following the same coherent transform hierarchy. Do not stack corrective constraints until the original motion can no longer be explained.

## Trail behavior as a secondary layer

Roblox's Trail records a ribbon between two moving attachments. Their separation controls its cross-section, while lifetime and transparency shape the visible history. This is a plausible way to communicate a weapon path, but the showcase's actual implementation was not inspected. [Roblox trails](https://create.roblox.com/docs/effects/trails).

An original effect pass should begin with one restrained stroke. Give the leading portion a clear edge and let the older portion recede. Enable it only around the interval where the swing needs clarification. If it remains visible through every recovery and idle, the viewer loses the distinction between an active strike and a weapon being repositioned. A second layer should answer a specific visual problem, such as separating the arc from a similarly colored floor; it should not be added merely to increase component count.

Reset or clear movement-history effects when the actor is teleported or a cinematic proxy is moved to a new stage. Otherwise the renderer may draw a long unintended connection between two unrelated positions. This is a general production risk to verify, not a defect observed in this showcase. Inspect the start of a repeated attack, death during the swing and a sudden turn before the swing finishes. These transitions often reveal problems that an isolated editor loop conceals.

## Camera and sound proposals

Keep the main gameplay camera stable enough to see the target. If a small impulse is used at contact, it should be brief, directional and locally scoped according to the existing camera system. The video does not establish an impact against an opponent, so it is not evidence for any particular hit-stop length or shake amplitude. A future sound pass could separate cloth/body motion, blade travel and confirmed contact, preventing a miss from sounding like a successful hit. No audio track was audited here.

## Required verification before adoption

Review from front, side and back at the actual gameplay distance. Compare unmodified and proposed versions under identical conditions: attack from idle, attack after movement, turn during an allowed transition, miss, blocked hit if supported, hit and interruption. Check the attack with VFX hidden, then with the proposed trail. The success criterion is a clearer action with the same approved control behavior, not simply more brightness. Preserve approved locomotion and UI and the G-only stun/knockdown rule. This study offers a timestamped motion reference and a diagnosis method; it does not report a shipped or tested animation change.
