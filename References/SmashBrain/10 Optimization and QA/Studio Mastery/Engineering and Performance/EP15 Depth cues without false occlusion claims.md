---
title: "Depth cues without false occlusion claims"
date: 2026-10-25
tags: [smashbrain, engineering, nonmesh-vfx, depth, visual-evidence]
review_state: primary-source-reading-and-original-synthesis
runtime_tested: false
---

# Depth cues without false occlusion claims

## Evidence and question

A particle is visible above a foreground object, and a script reports that its origin is on screen. Neither observation proves that the effect occupies the intended depth. Roblox documents ParticleEmitter.ZOffset as a forward/backward rendering offset that does not change on-screen size. Camera projection methods report screen position and bounds without raycasting for occlusion. Sources: [ParticleEmitter.ZOffset](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter#ZOffset) and [Camera.WorldToViewportPoint](https://create.roblox.com/docs/reference/engine/classes/Camera#WorldToViewportPoint), official descriptions reviewed 2026-10-25.

## Original production reasoning

Separate spatial placement, rendering bias and visibility evidence. The attachment can sit at a correct world position while its particles are biased toward the camera. A point can project inside the viewport while a wall covers it. A visually pleasing screenshot can therefore hide a depth error that becomes obvious during a camera move. The review needs more than one yes/no “visible” result.

Build a depth-role sheet for each important layer. A fist-contact accent belongs close to the physical contact. A dust response belongs to the surface. A foreground speed streak may intentionally pass near the camera. A distant aura may frame the body without obscuring its silhouette. These roles justify different placement and rendering choices; applying the same depth bias to every layer makes the scene flatten and weakens the relation between action and environment.

Use a simple proposed occluder arrangement in a later isolated test: one object in front of the contact, one beside it and a background surface behind it. Move the camera through a modest arc. The contact cue should reveal its intended relation to those objects. If the cue appears to slide over the foreground occluder while its origin remains behind, inspect rendering bias and billboard orientation before changing world placement.

## Projection math and its limit

The offline witness in this batch projects asymmetric points through an ideal symmetric perspective camera. It verifies that a correctly transformed camera and point preserve normalized image coordinates under a declared world-basis change and uniform unit conversion. It deliberately has no scene geometry, depth buffer or ray queries. Its zero image-coordinate error cannot prove that an effect is visible or correctly occluded in Roblox.

That limit is useful during review. First compare pose and lens math to identify a coordinate mismatch. Then use destination rendering to evaluate clipping, occlusion, sorting, graphics quality and the actual textured geometry. A projection test cannot replace the second stage. Conversely, a rendering defect should not automatically trigger a camera-transform correction if the projected landmarks already agree.

## Quality-preserving experiment

For one existing effect, capture its intended attack view, an opponent view and a side view with the same activation timing. Record which layer supplies origin, travel, impact and aftermath. Change one suspected rendering bias or orientation setting in a disposable candidate and compare those roles. Preserve the original source and relevant property values so a small experiment does not become an undocumented visual redesign.

Performance and depth interact. Large overlapping transparent layers can hide the body and consume rendering work. Reducing an unnecessary foreground layer may improve both, but a lower cost alone does not prove better spatial design. The acceptance comparison should show that the attack remains readable at contact and that the world relationship is retained during motion.

## Failure signatures and acceptance

Failures include a surface impact floating toward the camera, a glow covering objects that should be in front, a cue readable only from one exact angle, and code equating an on-screen Boolean with unobstructed visibility. Acceptance requires a stated depth role, correct world placement, intentional rendering bias and destination-view evidence. Any shortcut used for a cinematic camera must be identified as viewpoint-specific rather than presented as a universally correct spatial effect.

No actual VFX frames were viewed in this engineering session, and no occlusion test was run in Studio. The study provides a diagnostic contract and a mathematically bounded witness. Preserve the current nonmesh rule and Green Lantern construct exception; neither an API fact nor a test result authorizes replacing the effect's construction style.

## Claude task prompt

“Separate this effect's world position, render bias and actual occlusion evidence. Do not treat WorldToViewportPoint as an occlusion test. Compare contact, foreground and background relationships during a camera arc. Use math to isolate coordinate errors, then destination motion to judge depth, preserving the intended effect roles and nonmesh construction.”

Related: [Nonmesh screen coverage](EP07%20Nonmesh%20effects%20and%20screen%20coverage%20budgets.md), [Orientation contracts](EP13%20Effect%20orientation%20needs%20two%20coordinate%20contracts.md), [FOV contract](EP19%20FOV%20conversion%20must%20preserve%20framing.md), [Index](INDEX.md)
