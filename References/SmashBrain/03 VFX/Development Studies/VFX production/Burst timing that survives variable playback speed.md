---
title: "Burst timing that survives variable playback speed"
tags: [development, art, vfx-production]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Burst timing that survives variable playback speed

ParticleEmitter provides explicit Emit and Clear methods. [Official API examples](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter).

A SMASH impact needs a release moment with an intentional envelope, not an emitter left on for an approximate delay. Separate the initial burst, any sustained energy and the tail. The burst communicates the decisive event; the sustained layer communicates continued activity; the tail communicates dissipation. A timing sheet should show which phase follows an animation cue and which phase ends because the action ends.

Avoid rebuilding a sharp burst by briefly enabling a high continuous rate without measuring the result. At variable update timing, an apparently equivalent setup can produce different density. Instead, compare explicit burst authoring with sustained emission in a controlled scene and choose the representation that matches the message. Keep the largest shape aligned with the visible release pose, even when minor sparks continue later.

The failure case is a retimed animation whose effects still use the original delays, causing the burst to arrive after the fist has already recovered. Another is repeated activation accumulating a denser effect on every use. For future validation, run slow, normal and fast presentation playback, then interrupt during each phase. Log cue time, first visible burst and last visible residue. Review without sound first so audio does not hide a weak visual synchronization. The test should preserve approved gameplay timing; a successful presentation experiment is not permission to move the authoritative damage event.

Related: [Discipline index](INDEX.md) · [Emission space and inherited motion on moving heroes](Emission%20space%20and%20inherited%20motion%20on%20moving%20heroes.md) · [Smoke occlusion envelopes around the contact point](Smoke%20occlusion%20envelopes%20around%20the%20contact%20point.md) · [Reusable effect objects need a complete reset contract](Reusable%20effect%20objects%20need%20a%20complete%20reset%20contract.md)

## Sources and evidence scope

- [Roblox - ParticleEmitter](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter)
