---
title: "Retiming an action without moving its meaning"
tags: [development, art, animation-and-rigging]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Retiming an action without moving its meaning

AnimationTrack offers speed adjustment, while animation events provide named timeline cues. [Playback controls](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack) and [event markers](https://create.roblox.com/docs/animation/events).

Uniform speed changes compress everything: anticipation, strike, contact emphasis and recovery. SMASH's preference for fast, punchy action does not imply that every phase should shrink equally. Before proposing a retime, write what each phase communicates. A short anticipation may still need enough visual separation to identify the attack direction, while an excessive recovery hold may be the true source of sluggishness.

Use a beat sheet measured in time rather than assuming a fixed frame rate. Keep named contact and release cues attached to the revised poses. If a camera move, sound tail or effect uses independent elapsed time, it needs its own comparison against the retimed action. An animation that finishes sooner can otherwise leave an effect or cinematic still playing over resumed control.

The failure case is an impressive faster attack whose contact burst arrives at the old time, making the hit seem to miss. Another is shortening a protective recovery cue while the gameplay restriction remains unchanged, creating misleading responsiveness. For future validation, compare a uniform retime with a phase-specific edit, using the same camera and effects disabled first. Then restore cues and review start, interruption and completion. Record which timing belongs to approved gameplay and which belongs only to presentation; a research improvement must not silently rebalance the move.

Related: [Discipline index](INDEX.md) · [Separating body motion from travel distance](Separating%20body%20motion%20from%20travel%20distance.md) · [Animation markers as semantic production cues](Animation%20markers%20as%20semantic%20production%20cues.md) · [Preserving snap when smoothing noisy motion](Preserving%20snap%20when%20smoothing%20noisy%20motion.md)

## Sources and evidence scope

- [Roblox - AnimationTrack](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack)
- [Roblox - Animation events](https://create.roblox.com/docs/animation/events)
