---
title: Animate the effect across the whole attack
date: 2026-10-17
tags: [vfx, animation, r6, phase, timing, choreography]
status: research-and-production-guidance
implementation: false
---

# Animate the effect across the whole attack

## Give the effect a performance

Riot's educational VFX page emphasizes clarity, thematic identity and coherence across a character kit. It does not prescribe a single construction method. [Riot Visual Effects](https://www.riotgames.com/en/artedu/visual-effects). For SMASH, the original proposal is to animate the effect as a sequence of meaningful changes rather than switch on a maximal bundle at the first keyframe. This keeps the owner's preference for spectacular layered effects while making the layers explain what is happening.

Write five questions before authoring: Where does the energy gather? What shows commitment? What carries the action through space? What identifies contact? What remains after the force has passed? Not every ability needs five visible stages, but every visible layer should answer a question. If the answer is only “it looks expensive,” reconsider its role.

## Align semantic phases with body action

During preparation, direct attention toward the source or intended line of action. Keep competing flashes subordinate. When the body commits, change the effect in a way that supports the movement: release a gathered shape, stretch a directional accent, or expose the primary connection. At contact, make the destination and force direction readable. During recovery, reduce or redirect visual activity so the audience can see the resulting pose and the next state.

Do not let aftermath peak before the main contact unless the intended story explicitly involves a pre-existing field. Do not leave the brightest effect at the origin while the crucial action happens elsewhere. Equally, do not remove every trace immediately after contact if a brief residue would communicate scale. Tune these relationships in normal-speed playback, using the character and camera together. A contact sheet helps inspect appearance but cannot establish the perceived rhythm.

Propose semantic markers tied to the actual animation and runtime contract. Roblox supports animation timeline events, but a local event's arrival does not establish authoritative damage or permission to affect another player's controls. [Animation events](https://create.roblox.com/docs/animation/events). Keep the approved gameplay phases and G-only stun/knockdown rule. If an effect needs an additional pose hold, first determine whether it can be visual-only within the existing timing. Never silently lengthen a gameplay lock to make an effect convenient.

## Texture animation has its own clock

A flipbook should tell a small shape story: expansion, breakup, curling, erosion or dissipation. A collection of unrelated attractive frames may flicker rather than animate. Roblox's `ParticleEmitter` reference distinguishes flipbook modes; in OneShot mode the frames are distributed over particle lifetime, rather than using `FlipbookFramerate` as the controlling rate. [ParticleEmitter flipbook modes](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter). Therefore a lifetime edit can change both how long a particle remains and when its internal visual events occur.

For an original atlas, write the intended age of its main expansion and disappearance before adjusting lifetime. Compare a version in which only lifetime changes with a version whose internal shapes are retimed. Otherwise a longer residue request can accidentally delay the impact bloom. Keep gutters, alpha behavior and cell ordering in the technical review, while treating their correctness as separate from visual quality.

Randomize ornament carefully. Small differences can keep sparks from looking stamped, but the dominant contact cue should occur reliably. If the same cast sometimes produces a clear direction and sometimes produces a noisy cloud, the randomness has taken over a primary responsibility. Use controlled comparisons with repeatable conditions when diagnosing this problem; then check a range of natural casts after the structure works.

## Animator and VFX handoff prompt

“Agree on a shared phase sheet before independently polishing the body and effect. The animator supplies the inspected rig, support changes, commitment, contact and recovery. The VFX author assigns one job to each non-mesh or justified mesh layer, states its coordinate space, and aligns its visual clock to those phases. Review once without effects, once with effects and a fixed camera, then in the final shot. Reject any layer that hides the footwork problem, pre-announces an unearned hit, survives cancellation incorrectly or alters approved control rules.”

Related: [Direction and VFX index](INDEX.md), [Combo contact](R6%20combo%20contact%20and%20recovery%20staging.md), [Spatial assemblies](Non-mesh%203D%20effects%20are%20spatial%20assemblies.md), [Camera tests](Camera%20tests%20for%20beams%20particles%20and%20trails.md).
