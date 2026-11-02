---
title: 131 Controlled energy acting - direct the effect around the performer
date: 2026-10-26
tags: [cutscenes, VFX, nonmesh, Forge, Eclipse, optimization]
evidence: sampled-images-primary-text-original-exercises
implementation_tested: false
---

# 131 Controlled energy acting - direct the effect around the performer

## Visual evidence

[The Anchor — New Journey 2 teaser](https://www.agusportfolio.com/videos/v/theanchorteaser) presents two stylized characters in a dark metallic chamber. Floor lights establish a route toward equipment. Blue-white illumination dominates early samples; later, red energy marks one character's hands and torso area. A foreground power gesture, a reaction and an expanded red effect change the relationship between the pair. Twenty-four overview images were inspected. The source rig, renderer, exact effect classes and continuous motion were not verified.

The video is a reference for a Roblox-related promotional cinematic, not evidence that the same image ran at a particular frame rate in Roblox. The stylized source bodies are not the owner's required blocky female R6 bodies. Borrow the staging problem and energy hierarchy, not an incompatible anatomy or costume pipeline.

## Original effect-direction contract

Define the actor's intention first: conceal power, expose it, threaten, protect or release. Assign an effect state to that intention. A small unstable hand accent can announce danger; a larger connecting shape can expose the action; residual particles can leave the consequence readable. If the effect stays at maximum intensity throughout, the sequence loses an escalation mechanism.

Give each layer a semantic job and a motion owner. The hand core follows a declared hand attachment. A released streak follows its own trajectory. Residue remains in world space or decays under an explicitly chosen rule. A chest accent must be tied to the intended body region, not whichever object is convenient in the hierarchy. Review those ownership decisions against [effect motion ownership](123%20Effect%20motion%20ownership%20-%20attachment%20space%20and%20lifetime%20contracts.md) and the current API notes before implementing.

Use nonmesh spatial VFX for this exercise. Investigate Beam, Trail and textured particle combinations in Forge, while preserving the owner's exception for Green Lantern constructs in unrelated character work. Do not state that the source film used these classes. The reference supplies visual targets; the implementation must be tested separately.

Keep energy readable at three distances. Close: the hand and its gesture remain distinct from the luminous core. Medium: the connection between performer and effect is clear. Wide: the main direction and affected region remain understandable. An effect that only works in a close-up may be appropriate for a locked cinematic, but that limitation must be explicit before it is reused as a gameplay ability.

## Timing and performance experiment

Author the body in Eclipse with a shared event sheet for camera and Forge cues. Use one named event for the decision to release and separate events for the leading accent, major shape, reaction and cleanup. Avoid independent waits distributed across unrelated scripts. This is a proposed workflow; installed Eclipse and Forge behavior was not tested in this session.

Build three variants with identical acting and camera timing: core only, core plus major directional shape, and full residue. Compare readability before evaluating cost. Measure the eventual implementation on target devices with the same scene and camera, recording baseline and effect-on frame times, visible emitter load and peak overlap. A lower particle count is not automatically faster if expensive transparency covers most of the screen. No measured optimization result is claimed here.

Include cancellation and camera handoff in the design. If a cinematic is skipped, the effect cannot leave an attached light, lingering trail or locked camera. If a performer disappears, cleanup must handle the missing attachment. If reduced effects are selected, preserve the release and consequence cues. These are acceptance requirements, not evidence that the source creator encountered these defects.

Prompt: “Retrieve study131, current VFX rules and the effect-ownership note. Direct a rigid-R6 power reveal with quiet preparation, readable release and controlled residue. Declare the owner and lifetime of every layer. Show body-only, core-only and complete versions. Test cleanup and camera restoration in isolation before any live integration. Report device measurements only after running them.” Connect to [128 Creature reveals and comic portals - scale before visual noise](128%20Creature%20reveals%20and%20comic%20portals%20-%20scale%20before%20visual%20noise.md) for portals and [132 Claude cinematic rehearsal - turn references into reviewable work](132%20Claude%20cinematic%20rehearsal%20-%20turn%20references%20into%20reviewable%20work.md) for the full delivery checklist.
