---
title: "Emission space and inherited motion on moving heroes"
tags: [development, art, vfx-production]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Emission space and inherited motion on moving heroes

ParticleEmitter exposes LockedToPart and VelocityInheritance, while emitter parenting controls the emission origin. [API controls](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter) and [emitter guide](https://create.roblox.com/docs/effects/particle-emitters).

The SMASH question is whether an effect belongs to the hero now or to the place the hero occupied a moment ago. A tight energy aura may need to follow the body; expelled dust should usually explain a past contact with the world. Treat these as distinct visual intentions before adjusting particle speed. Otherwise every dash can appear to drag its dust cloud like a rigid accessory.

Create a simple test path with acceleration, a sharp turn and a stop. Compare a body-following layer with a world-trailing layer using the same texture and lifetime. Isolate inherited movement from the particle's own launch direction so the cause of each trajectory remains visible. A hero moving sideways while firing forward is an especially useful diagnostic because it separates the two motions.

One failure is a muzzle burst that stays behind before the visible hand reaches release. Another is an aura that stretches into a tail although the intended identity is a stable charged body. During future validation, freeze the hero after release and inspect whether the effect's remaining motion still makes sense. Repeat after a teleport or cinematic relocation. Record the intended behavior for each layer, including whether old particles should be cleared at discontinuities. The decision is specific to the effect; neither local nor world-following behavior is universally correct.

Related: [Discipline index](INDEX.md) · [Burst timing that survives variable playback speed](Burst%20timing%20that%20survives%20variable%20playback%20speed.md) · [Clearing trail history at discontinuous movement](Clearing%20trail%20history%20at%20discontinuous%20movement.md) · [Reusable effect objects need a complete reset contract](Reusable%20effect%20objects%20need%20a%20complete%20reset%20contract.md)

## Sources and evidence scope

- [Roblox - ParticleEmitter](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter)
- [Roblox - Particle emitters](https://create.roblox.com/docs/effects/particle-emitters)
