---
title: "Mono speaker cue recognition"
tags: [development, audio]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Mono speaker cue recognition

Related: [Discipline index](INDEX.md) · [Spatial warnings and listener perspective](Spatial%20warnings%20and%20listener%20perspective.md) · [Player volume settings and safe defaults](Player%20volume%20settings%20and%20safe%20defaults.md) · [Controlled comparisons and useful conclusions](../../../14%20Studio%20Production/Knowledge/Concepts/Controlled%20comparisons%20and%20useful%20conclusions.md)

A cue that depends on wide stereo separation or deep bass can lose its identity on a phone. Design a compact recognizable feature in addition to spatial placement: a rhythm, short midrange accent or distinct onset. Do not simply boost every sound until it survives a weak speaker; the result becomes harsh and exhausting when heard through better equipment.

Roblox's hardware guidance explicitly recommends checking speakers and headphones because device playback changes clarity. [Test on hardware](https://create.roblox.com/docs/performance-optimization/test-on-hardware) Apply that observation to a focused cue test. Select only the events needed to understand an exchange: incoming threat, successful contact, rejected action and match result. Normalize the comparison procedure so the device volume and distance remain recorded rather than changing unpredictably between versions.

Listen in a moderately noisy environment as well as a quiet room. Ask a tester to classify the event before showing its label. Repeat with effects mixed into ambience and music; isolated recognition is an easier problem. If a cue repeatedly fails, revise its identifiable transient or visual partner before increasing its duration. Document what was tested on actual hardware and what was only simulated through a downmix. A desktop mono rendering is useful preparation, but it cannot establish the frequency response or thermal and load behavior of the player's real device.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
