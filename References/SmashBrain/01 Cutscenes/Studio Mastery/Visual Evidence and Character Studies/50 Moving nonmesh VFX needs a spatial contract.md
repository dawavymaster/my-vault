---
title: Moving nonmesh VFX needs a spatial contract
tags: [vfx, nonmesh, motion, particles, experiment]
date: 2026-10-26
---
# Moving nonmesh VFX needs a spatial contract

## Source anchor

Roblox documents LockedToPart as making active particles follow their emission source. VelocityInheritance instead concerns parent velocity when a particle is emitted. Disabling an emitter stops new particles but leaves existing ones until expiry; Clear removes existing particles. These are distinct controls. Selected definitions were read at creator-docs commit4e795e65a41fd48624fd85442292a81baa6bb3f5. [API](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter), [selected source record](Source012/ParticleEmitter-selected.json).

## Original production distinction

Before choosing a texture, assign each effect layer a spatial promise. A wrist glow belongs to the current wrist pose. A spark released from the wrist belongs to a birth event and its subsequent trajectory. Dust raised from a contact belongs to the ground region where contact happened. A targeting line connects two independently changing locations. These promises cannot be expressed by calling all four layers an aura and attaching their entire container to the hero.

Write the parent or carrier, birth transform, movement rule, release moment and expiry rule for every layer. Include what happens if the actor stops, turns, disappears or begins another move. A layer may change ownership at an authored release event, but that change needs an explicit transform conversion. Reparenting without preserving the intended world transform can create a jump that looks like poor animation even when the character take is correct.

## Executed illustrative counterexample

The isolated Python fixture uses an original smoothstep path spanning16distance units over0.4seconds. That duration and exact curve are illustrative choices, not verified current SMASH code. A particle is born at0.1seconds, when the carrier is at2.5 and its analytic velocity is45units per second. Three models agree at birth: follow the carrier, stay at the birth location, or continue with the birth velocity and no other acceleration.

At0.5seconds the carrier has stopped at16. The following point is16, the world residue is2.5, and the inherited-velocity point is20.5. At0.4seconds the following and inherited cases happen to coincide at16, so inspecting only that instant hides their different contracts. The [results](AnchorLab012/results.json) and [reproduction script](AnchorLab012/experiment.py) retain the assumptions. Twelve tests cover this distinction and separate lifecycle contracts; they are not engine-rendering tests.

## Apply it to the current dash rule

The dated owner preference now requires smooth16-stud travel for all hero dashes, with special visuals retained and blinks expressed as fast smooth glides. Research should preserve that shared movement requirement. A character can feel distinct through pose silhouette, color, release rhythm, sound and trailing residue without silently acquiring a different travel distance.

Do not infer that a visually moved part supplies the exact parent velocity expected by VelocityInheritance. The isolated model supplies analytic velocity directly. Actual Roblox behavior for the production movement mechanism, including any CFrame-driven path, must be checked in the destination before relying on it. A screenshot cannot settle that boundary.

## Failure checks

Review the dash with all effects disabled, then one layer at a time. Check whether floor dust follows the feet incorrectly, hand energy detaches too early, old particles jump during a turn, or the tail erases the landing pose. Diagnose the layer's spatial contract before changing body keys. Keep collision, invulnerability and damage decisions in their existing gameplay owner; a cosmetic trail is not a hitbox.

The fixture intentionally excludes rotation, drag, gravity, network delay and real engine particles. It establishes a counterexample to conflating following with inherited velocity. It does not establish production accuracy, good visual design or a measured performance gain.

Related: [Trail lifecycle](51%20A%20trail%20needs%20stop%20clear%20and%20reuse%20rules.md), [Existing Forge clocks](29%20Trace%20Forge%20particle%20clocks%20before%20changing%20the%20animation.md), [R6 principles](55%20Twelve%20animation%20principles%20as%20R6%20acceptance%20checks.md).
