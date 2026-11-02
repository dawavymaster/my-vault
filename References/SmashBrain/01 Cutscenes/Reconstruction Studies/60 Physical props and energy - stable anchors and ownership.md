---
title: 60 Physical props and energy - stable anchors and ownership
date: 2026-10-26
tags: [VFX, non-mesh, props, cutscenes, engineering]
evidence: sampled-images-and-primary-sources
implementation_tested: false
---

# 60 Physical props and energy - stable anchors and ownership

## Reference problem

The sword actions in [Janxt's comparison](https://www.youtube.com/watch?v=loikOvOQ82o) and the prop exchanges in [Animation vs. Roblox](https://www.youtube.com/watch?v=BCJlqv8WvB8) suggest a useful production problem: a moving object must belong to a clear frame of reference. Source images show a weapon near a hand, a character interacting with another block figure and objects moving through space. They do not reveal the source constraints or scripts. Treat the following design as an original implementation plan, not reverse-engineered code.

The official Roblox [Tool documentation source](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/Tool.yaml) describes Grip as the CFrame controlling how a tool is held and explains the Handle requirement. The [Attachment documentation source](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/Attachment.yaml) distinguishes local offsets from world transforms. These selected primary definitions were fetched and read in [the source receipt](../Records/anchors-primary022.json). A Tool grip is not automatically the correct mechanism for every cinematic prop.

## Choose one owner for each phase

Write a prop-state table: resting in the environment, attached to the hand, released into world motion, caught by another actor, then settled. Each transition must preserve the visible world pose at the handoff unless a discontinuity is intentionally staged. Two simultaneous owners can create snapping or oscillation. A hand attachment plus an unrelated world-position updater is a likely conflict to inspect, not a reason to add interpolation blindly.

For a release, capture the current world pose and define the subsequent path from that pose. For a catch, design the receiver's hand trajectory and the prop's arrival together. A receiver whose hand reaches the object a beat late can make a physically smooth prop feel weightless. Use the [receiver-trajectory study](50%20Janxt%20throws%20-%20receiver%20trajectory%20before%20impact%20decoration.md) to plan cause and response before decorating contact.

## Keep energy in the correct space

SMASH's current non-mesh energy rule favors ParticleEmitters, Beams, Trails and flipbook layers, with the recorded Green Lantern construct exception. Physical swords, hammers and other approved props are a separate category. An energy streak should remain attached to the intended origin while the physical object follows its authored path. Do not let a camera-relative flash accidentally become the apparent world-space origin of a projectile.

Define an effect's source anchor, target anchor, lifetime and clearance condition. A beam between two moving attachments may communicate a connection; a trail may communicate the recent path; a short particle burst may communicate a contact event. These are design roles, not interchangeable decorations. Inspect the effect from an off-axis camera to find flat layers that vanish or obscure the receiver. Use the [pulse-clearing study](52%20Non-mesh%20pulses%20-%20clear%20the%20body%20before%20the%20next%20accent.md) to keep the next pose visible.

## Claude handoff

Submit the ownership table, anchor hierarchy and failure cases before scripting. Include cancellation, actor removal, interrupted cutscene and repeated activation. A cleanup plan must release temporary attachments and connections without damaging persistent equipment. Measure actual effect cost in an authorized scene rather than declaring that non-mesh automatically means cheap. No code, Tool instance, emitter budget or runtime cleanup was tested during this research session. The deliverable here is a precise plan and a set of checks for later implementation.
