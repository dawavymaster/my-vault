---
title: 32 Rain rooftop travel - geography and rigid R6 landings
date: 2026-10-26
tags: [cutscenes, R6, reference-study, production-guidance]
evidence: sampled-frames
implementation_tested: false
---

# 32 Rain rooftop travel - geography and rigid R6 landings

## Source inspection

[The Bacon Hair3](https://www.youtube.com/watch?v=YPJ5-m1Ur9A) was sampled at100–190seconds, then more closely at136–144seconds. Sixteen detail images are about half a second apart; they are not every decoded frame. The selected output's first and last images were also checked. [Focused regions](../Records/focus018.json), [detail](../Records/detail018.json) and [boundary review](../Records/boundary018.json) preserve that distinction. No audio or continuous motion review occurred.

The purple rainy rooftop passage presents a sequence of visible footholds: a roof edge, wall-mounted twin-fan unit, raised wall and narrow horizontal pipes. At136 the orange-haired figure is near a roof edge. At137.60 it is elevated near the fan unit;138.14 shows a compressed pose above it. Later samples show movement toward another wall, a rotation above the gap, then hanging or supporting poses around the pipes and a final close view near a gridded wall. These observations establish route continuity, not exact support durations or physically verified parkour mechanics.

## The route is part of the animation

Design the destination before the launch. In an original R6 rooftop sequence, place the next foothold where the audience can identify it before the actor commits. If the destination is intentionally hidden, make the reveal an explicit story beat and provide enough spatial cues to avoid confusion. A sequence of attractive close-ups does not compensate for an unreadable route.

Build a route sheet with a support surface, entry direction, intended contact point and exit direction for each step. The sheet should describe the geometry the animation actually uses. A decorative fan unit that looks sturdy but is narrower than the character's required support footprint creates a mismatch between the image and the intended motion. Adjust staging or geometry before polishing the jump.

The source has a recognizable stylized body; that does not establish the exact joint topology. Translate the intent into the owner's rigid R6 system. Whole legs can separate and the root can compress the silhouette, but do not add a knee bend to reproduce a source pose. Use torso angle, head direction, whole-arm reach and root height to express compression, extension and recovery. Character balance must remain legible from the final camera.

## Contact and gravity review

For each landing, identify the first intended contact and the interval during which it carries weight. Track that contact in world space. If the contact point drifts while the body is supposedly supported, determine whether the actor is deliberately sliding or the animation is inconsistent. Mark slides explicitly; do not call every foot movement an error. Root motion, camera movement and prop movement can otherwise make diagnosis misleading.

A stylized aerial arc can exaggerate height or hang time, but it still needs a coherent visual rule. If the actor changes horizontal direction in midair, show the reason through a contact, ability or deliberate cartoon convention. Do not mix a grounded realistic jump with an unexplained late correction simply to hit a marker. For gameplay, authority, collision and current movement rules constrain the implementation. This research proposes cinematic tests and does not alter the approved locomotion system.

Use three review passes. First, a fixed side or three-quarter view reveals the root arc. Second, an overhead view reveals route alignment. Third, the intended camera tests audience readability. A path that works only from one forgiving camera is not necessarily suitable for an interactive scene. Keep any camera-dependent illusion documented and limited to its intended presentation.

## Rain and effects are supporting layers

The source's diagonal rain and purple atmosphere give the rooftops a shared visual condition. They also occupy the same screen space as the limbs. In a proposed Forge version, reduce distracting streak coverage around the landing silhouette and keep impact spray shorter than the readable settle. Treat rain, contact splash and distant haze as separate layers. Do not hide a missing landing under a large burst.

## Claude assignment

Create an original three-contact rooftop traversal using the actual rigid R6 rig, a route sheet and a world-space contact ledger. Apply all [twelve principles](27%20Janxt%20fight%20-%20twelve%20principles%20for%20rigid%20R6%20contact.md), with deliberate pose exaggeration and no fake joints. Return effects-off side, overhead and intended-camera previews. Review actual playback before claiming smoothness. The sampled source is a route and staging reference; it does not provide exact physics values or an animation to paste into the game.
