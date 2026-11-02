---
title: A nonmesh effect still needs a spatial contract
tags: [vfx, nonmesh, camera, geometry, diagnostic]
date: 2026-10-25
---
# A nonmesh effect still needs a spatial contract

## Source boundary and the visual problem

Roblox describes ParticleEmitter as emitting two-dimensional images into the world. Its orientation modes change how those images face the camera or velocity. Emission shape describes where particles originate; it does not turn each image into a solid object. [Primary particle guide](https://create.roblox.com/docs/effects/particle-emitters). The geometric study below is original and does not call Roblox or Forge.

The phrase nonmesh 3D VFX should specify a spatial result. An aura can surround an actor through many particle positions while each particle remains a flat image. A ground shockwave can require a boundary aligned with the floor. A streak can require alignment with travel. Those are different contracts. Accepting any bright image at a world position as equally three-dimensional hides important camera failures.

## Executed projection counterexample

The [projection diagram](Media/Session007/projection-comparison.png) compares a horizontal world-space circle with an ideal camera-facing circle under orthographic views. Both use constant scale and the same origin. At camera elevations of10,35 and75 degrees, the projected ground-ring short-to-long axis ratios are approximately0.1736,0.5736 and0.9659. The camera-facing circle remains1.0 in each view. A256-point polygon area calculation gives the corresponding area ratios within the small discretization difference recorded in the [lab](Records/particle-lab007.json).

This is a mathematical counterexample to single-camera acceptance. Near overhead, both shapes look almost circular; at a low angle, they disagree dramatically. It is not a simulation of ParticleOrientation's full implementation, a perspective renderer or proof that a specific existing effect is wrong. No transparency sorting, clipping, lighting or depth collision was modeled.

## Decide what must survive a camera change

For each proposed effect, write its anchor, orientation relationship, visible depth cues and required cameras. A circular energy pulse attached to a hand may legitimately face the viewer during a tightly authored shot. A floor boundary that communicates reach should retain a credible relation to the ground when the camera returns to gameplay. Do not use one acceptance rule for both.

An original nonmesh ground-wave proposal could use curved Beams as a sparse boundary and particles for broken dust. The previous [four-Beam ring calculation](22%20Four%20cubic%20beams%20-%20a%20measured%20nonmesh%20ring%20proposal.md) supplies a centerline candidate, not a rendered solution. It still needs width, orientation and occlusion review. Additional particle layers can suggest depth, but they should not be described as an exact solid volume.

## A useful camera matrix

Review the release from the cinematic camera, the normal play camera, a low side view and the expected spectator position. Add the overhead view only if it is relevant to the ability or its diagnostic question. The point is not to maximize screenshot count; each camera must expose a different possible failure. A side view can reveal a billboard wall, while a close gameplay view can reveal excessive screen coverage.

Preserve the actor's support contact and target direction while evaluating the effect. If a ring appears to float, distinguish wrong anchoring from the deliberate camera-facing orientation. If the center follows the camera rather than the attack, correct the ownership assumption before adding more particles. Record any view that the design intentionally does not support, especially for a cinematic-only element.

## Acceptance prompt

State what this effect must mean spatially. Show the same phase from the required cameras with the actor visible, then isolate each effect family. Identify which layer establishes origin, travel, boundary and depth. Explain whether the appearance is a world-space construction, a camera-specific illustration or a mixture. Do not claim a mesh-free solid volume from a frontal screenshot.

The pass condition is that the declared spatial relationship remains readable where required. It is not exact visual equality across viewpoints. Deliberate stylization can change the image; the review must distinguish an authored change from an accidental contradiction of the action.

Related: [Measured ring](22%20Four%20cubic%20beams%20-%20a%20measured%20nonmesh%20ring%20proposal.md), [Shape contrast](25%20Spider-Verse%20effect%20layers%20-%20shape%20contrast%20before%20brightness.md), [Motion ownership](30%20Particle%20motion%20ownership%20must%20survive%20a%20turn%20and%20a%20cut.md).
