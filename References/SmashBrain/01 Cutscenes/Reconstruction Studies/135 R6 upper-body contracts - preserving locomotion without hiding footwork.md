---
title: 135 R6 upper-body contracts - preserving locomotion without hiding footwork
date: 2026-10-26
tags: [R6, animation, scripting, blending, locomotion]
evidence: sampled-images-primary-text-original-exercises
implementation_tested: false
---

# 135 R6 upper-body contracts - preserving locomotion without hiding footwork

## Source-backed distinction

[Yahy's portfolio](https://yahy-portfolio.carrd.co/) describes an upper-body combo intended to leave lower-body movement to the game until its final finisher. This is a creator statement, not a measured runtime result. Three public Vimeo embeds returned 401 during ordinary acquisition. Their movements were not inspected, and no access restriction was bypassed.

[Roblox's AnimationPriority reference source](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/enums/AnimationPriority.yaml) explains that concurrent tracks are evaluated per joint from higher to lower priority until accumulated weight reaches one. Same-priority tracks blend by weight. Core is the lowest priority despite its numeric enum value being 1000. Those rules explain why inspecting only a track's name or enum number is insufficient.

## Original contract for an attack author

Write a body-ownership contract before polishing the clip. For every phase, identify the joints the attack intentionally controls, the joints left to the approved locomotion system, the root-motion owner, and the transition condition. An early punch can use a partial-body design if its gameplay intent supports movement. A planted finisher may require a distinct full-body phase. Neither choice is universally better; the problem is an undeclared handoff.

A neutral key on a hip is still authored data. It is not equivalent to omitting that hip from the attack. Audit the exported channels rather than trusting the animator's visual impression that the legs were left alone. If an exporter adds keys to every joint, the intended partial-body contract may be lost. Keep a channel inventory alongside the animation asset identifier, rig version, authoring rate and exported duration.

Rigid R6 creates a particular coupling: torso motion changes the relationship of both arms and hips. Treat the proposed split as an integration hypothesis to test, not a guarantee that two beautiful isolated clips will combine beautifully. Use a restrained torso contribution when moving and an intentionally authored planted version when the action needs large whole-body commitment. Do not remove all torso rotation merely to avoid blending problems; that produces disconnected arm swings.

## Feet twitch while running - test the movement transition

Test the attack from stationary idle, forward movement, backward movement, lateral movement, a turn, and immediately after landing. Test release before contact, release after contact, repeated input, interruption, respawn and a completed finisher returning to movement. For each case record the expected owner of the root and each relevant joint group. The attack should not restart every render frame or abruptly reset the body because an input remains held.

Use the existing approved locomotion pack in these tests. Do not replace it with a convenient default to make a demonstration pass. If a conflict appears only with the real pack, that conflict is part of the work. Compare authored motion in isolation with the exact same asset under runtime blending. Keep track identifiers, priorities, weights and state transitions in the evidence so a later reviewer can reproduce the issue.

Failure classification: an isolated pose pop belongs to the authored curve or export path; a pop only during handoff belongs to the blend or state transition until disproved; whole-body displacement may come from root ownership; a camera-only jerk should not be repaired by changing the feet. This classification continues [110 R6 twitch diagnosis - authored snaps versus animation blending](110%20R6%20twitch%20diagnosis%20-%20authored%20snaps%20versus%20animation%20blending.md) with a more explicit partial-body boundary.

## Footwork and evaluation

Partial-body attacks still need believable locomotion. The lower body cannot skate sideways while the upper body implies a planted rotational strike. If the design needs a plant, make it a deliberate gameplay phase with a corresponding animation and authorized movement behavior. Do not silently increase stun or grab duration to manufacture time for a cinematic pose.

Ask a reviewer to compare three captures: animation alone, animation blended with approved movement, and final camera/effects. Record where each failure first appears. Improve the earliest failing layer. Higher Action priority can hide one conflict while creating another, so raising every track to Action4 is not an acceptance strategy.

For Claude, a successful report includes the channel inventory, transition matrix, visible support checks, and a bounded list of untested states. It does not say the creator portfolio proves smooth replication. See [136 Eclipse and Blender calibration - prove the transfer before the cutscene](136%20Eclipse%20and%20Blender%20calibration%20-%20prove%20the%20transfer%20before%20the%20cutscene.md) for export calibration and [139 Claude rehearsal brief - directed R6 cinema with delivery gates](139%20Claude%20rehearsal%20brief%20-%20directed%20R6%20cinema%20with%20delivery%20gates.md) for the compact execution prompt. No live implementation or benchmark was performed in this research session.
