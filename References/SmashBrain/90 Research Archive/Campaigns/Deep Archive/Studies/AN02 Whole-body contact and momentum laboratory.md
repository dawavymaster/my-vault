---
title: "Whole-body contact and momentum laboratory"
tags: [research, deep-archive, animation, body-mechanics]
date: 2026-10-14
status: research-and-proposed-exercises
implementation: false
---
# Whole-body contact and momentum laboratory

## Evidence reviewed

Selected automatic captions from Alex on Story's [Full Body Action tutorial](https://www.youtube.com/watch?v=qTe80olHYSg) were read at 01:08–03:01 and 16:06–17:50. The creator connects staging to object relationships, framing, and composition, then discusses rough blocking as a way to test an action before becoming attached to polished work. Pierrick Picaut's [walk-cycle tutorial](https://www.youtube.com/watch?v=SLh3hUIxv1s) remains a metadata-and-chapter lead covering contact, passing, push, and down poses. Neither video was watched in full during this research pass.

The most useful contact study is a small action with an unambiguous physical task. Have a character step onto a low platform, turn, lift a prop, and step down. This exposes foot support, root travel, hip rotation, hand attachment, and the transfer of weight without requiring a fight scene. A spectacular attack can hide those faults behind speed and effects. The simple task makes them inspectable, and the same corrections can later support a melee combination or a cinematic landing.

## Proposed experiment

Mark support intervals before editing curves. During each interval, identify the foot or hand that is supposed to remain attached to a surface and the body mass it appears to support. Then draw the intended root route. The contact point and root cannot be designed independently: moving the pelvis forward while leaving a straight leg behind changes the apparent balance, and rotating the whole character around a fixed root can drag both feet. Review the resulting poses from the gameplay camera as well as a side view, because a convincing silhouette from one angle can hide a collapsed knee from another.

Compare two versions of the turn. In the first, allow the support foot to pivot visibly while the other steps around it. In the second, use a short repositioning step before the torso completes the rotation. Neither is a universal solution. The better choice depends on speed, character weight, available space, and whether the player is expected to attack immediately afterward. Record the reason for the choice. A heavy character may need a larger redistribution of mass, while an agile character can use a quicker step; both still require a coherent route through the floor.

Add the prop only after the lower body works. Define the grasp location and the moment when the hand takes ownership of it. The fingers can be simplified at gameplay distance, but the palm should not pass through the handle or hover beside it. When a second hand joins, decide whether it supports weight or merely guides orientation. This prevents a common visual contradiction in which both hands appear firmly attached while the prop follows only one and cuts through the other. At release, continue the prop's motion in a direction consistent with the preceding body action.

## Transfer to responsive combat

A game attack must preserve response while still showing cause and consequence. Use a short preparatory change that begins immediately on input, then a readable active action and recovery. Do not assume that weight requires a long delay. A torso can initiate quickly while the heavier extremities follow, and a receiver's compression can make contact feel substantial without freezing the attacker for an excessive period. Any hit stop, cancellation, or movement lock is a design choice to test against the actual combat rules, not a requirement inferred from a film reference.

When testing authored locomotion later, compare the distance implied by a planted step with the character controller's measured travel. A clean Blender loop does not prove a clean Roblox result. Retiming only the animation can change cadence; retiming only movement can change contact drift. The test should include acceleration, braking, lateral movement, slopes, and transitions into attacks. Record whether a fault originates in the clip, its blending, root movement, or runtime constraints before deciding to create new animation. This laboratory has not been implemented; its output should eventually be a small set of before-and-after gameplay captures and a specific explanation of each corrected root cause.

Related: [Animation and production curriculum](Animation%20and%20production%20curriculum%20INDEX.md) · [Media candidate records](../Records/animation_media_candidates.json).

<!-- knowledge:concepts -->
## Knowledge connections

Focused production notes derived from this research; the evidence scope above remains unchanged.

- [Support contacts and root motion](../../../../14%20Studio%20Production/Knowledge/Concepts/Support%20contacts%20and%20root%20motion.md) — Why does a polished pose still look as if it floats?
- [Hand and weapon ownership](../../../../14%20Studio%20Production/Knowledge/Concepts/Hand%20and%20weapon%20ownership.md) — Which object drives the weapon at every beat?
- [Anticipation within responsive combat](../../../../14%20Studio%20Production/Knowledge/Concepts/Anticipation%20within%20responsive%20combat.md) — How can an attack feel immediate and still show preparation?
- [Weapon arcs and motion spacing](../../../../14%20Studio%20Production/Knowledge/Concepts/Weapon%20arcs%20and%20motion%20spacing.md) — Why does a smooth curve still produce a weak strike?
- [Beam endpoints and power paths](../../../../14%20Studio%20Production/Knowledge/Concepts/Beam%20endpoints%20and%20power%20paths.md) — Can a viewer follow the energy from its source to its destination?
- [Export contracts and round trip checks](../../../../14%20Studio%20Production/Knowledge/Concepts/Export%20contracts%20and%20round%20trip%20checks.md) — Which source assumptions survive into the game?
- [Controlled comparisons and useful conclusions](../../../../14%20Studio%20Production/Knowledge/Concepts/Controlled%20comparisons%20and%20useful%20conclusions.md) — What changed and what evidence says it helped?
<!-- /knowledge:concepts -->
