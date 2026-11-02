---
title: "Specify particle birth and carrier motion separately"
date: 2026-10-16
tags: [vfx, non-mesh, particles, attachments, engine-contract]
status: researched-production-guidance
implementation: false
---

# Specify particle birth and carrier motion separately

## Document the emission frame

A particle effect has at least three distinct spatial decisions: where a particle is born, its initial movement, and whether later carrier movement relocates it. They must be written separately. A character attachment can be the correct source for a hand flare but the wrong continuing frame for smoke left behind by a dash.

Roblox's particle guide distinguishes a BasePart emission region from an Attachment's point position. It warns that Sphere and Cylinder shapes should use a BasePart parent. Particle orientation has camera-facing and velocity-relative options; orientation is not the same property as emission direction. [Particle emitter guide](https://create.roblox.com/docs/effects/particle-emitters). The API separately describes LockedToPart as carrying active particles with the source and VelocityInheritance as adding parent velocity when particles are emitted. Disabling an emitter stops new automatic births while existing particles remain until expiry. [ParticleEmitter](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter).

## A usable layer contract

Record carrier identity, parent class, local frame, intended birth region, emission direction, initial speed range, orientation mode, lifetime, follow behavior, and cancellation behavior. Add one sentence explaining the visible purpose. For a proposed wrist spark layer: births originate near the striking hand; the sparks leave along the action's force direction; residual sparks occupy world space after release; the texture is shaped to remain readable from the gameplay camera. Those statements define an inspectable design without pretending that one parameter recipe works for every hero.

Draw the source frame with three colored axes in a disposable test scene. Sweep the hand through the intended motion and inspect the source at the extreme poses. An emitter placed correctly in idle can point into the torso after a rigid R6 shoulder rotation. The diagnostic question is whether the source follows the actual desired vector. Do not compensate by rotating the texture if the underlying emission frame is wrong.

When using a hidden carrier part, make its role explicit. It positions an emission region; it is not the effect's visible mesh. Its collision, querying, touch behavior, physics, and cleanup must be considered in the implementation task. A hidden carrier should not become an accidental blocker or a new gameplay authority. No hidden carrier is created by this research note.

## Compare motion policies deliberately

Design a three-way comparison: a source-bound field, a released wake, and particles that inherit some source motion. Move the source along the same path, then stop and turn it. A charge field may need to remain near the hand. A wake should make past motion visible after the hand moves away. Inherited movement can bridge these appearances, but it should not be described as a permanent attachment.

Do not assume that moving an anchored carrier through scripted transforms reproduces a physically simulated object's velocity. The effect's actual runtime method matters. In a future test, inspect emitted movement under the real carrier update method. If the intended inherited velocity is absent or wrong, the design may need explicit trajectory authoring rather than an undocumented expectation. Record that distinction instead of hiding it behind "follow player."

Velocity-oriented particles also need a near-stationary test. A narrow streak can look good during fast movement and lose a stable visual direction when its speed approaches zero. Establish whether that layer should vanish, change representation, or retain an authored direction near rest. Do not depend on an untested orientation edge case for the hero silhouette.

## Failure-focused acceptance

Capture the same layer during idle, acceleration, a turn, a stop, and cancellation. Check for a cloud being dragged unnaturally, residue left behind when it should remain attached, births inside the body, and texture planes revealing themselves from the opponent's view. Check both the individual layer and the combined effect. A correct source frame can still be obscured by the other layers.

Claude prompt: "Specify birth frame, initial motion and later carrier following separately. Show the source axes on the actual R6 motion, compare the three follow policies under the actual movement method, and explain the chosen policy. Do not infer emission implementation from a rendered reference or call sprites volumetric."

This is a proposed engine contract, not an executed Studio test. Preserve approved locomotion, UI and G-only control denial. An effect's carrier must never justify dragging, anchoring or freezing a live target outside the approved action.

Related: [Engine and lifecycle index](INDEX.md) · [Cancellation contracts](05%20Separate%20effect%20birth%20cancellation%20and%20replay%20authority.md) · [Quality measurement](06%20Measure%20non-mesh%20cost%20without%20erasing%20the%20attack.md) · [Earlier spatial design](../../R6%20Production/Direction%20and%20VFX/Non-mesh%203D%20effects%20are%20spatial%20assemblies.md)
