---
title: "Variation without changing threat meaning"
tags: [development, audio]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Variation without changing threat meaning

Related: [Discipline index](INDEX.md) · [Material response sound families](Material%20response%20sound%20families.md) · [Combat cue priority and masking](Combat%20cue%20priority%20and%20masking.md) · [Signature motion and power shape](../../../14%20Studio%20Production/Knowledge/Concepts/Signature%20motion%20and%20power%20shape.md)

Repeated impacts need variation, but gameplay information needs consistency. Define an invariant signature for each meaningful cue: perhaps its opening rhythm, tonal contour or recognizable transient. Variations may change small texture details while retaining that signature. Randomizing every pitch, duration and layer freely can make one ability sound like several unrelated threats.

The audio assets documentation establishes the asset workflow; it does not supply an automatic semantic variation system. [Audio assets](https://create.roblox.com/docs/audio/assets) For SMASH, organize each variation set by intended event and perceived strength. Avoid mixing a tiny contact sample and a huge explosive sample in the same random pool unless the actual outcome justifies the difference. Choose whether immediate repeats are allowed and ensure a missing variant falls back to a valid member.

Audition a longer sequence using a recorded selection order so comparisons remain reproducible. Include simultaneous instances at different distances and a player listening through a small speaker. Ask whether the same attack is identifiable across variations and whether listeners infer a damage difference that does not exist. Keep a record of any pitch changes applied in the engine as well as the source files. Variation should reduce fatigue while preserving predictability; it must not disguise an inconsistent event trigger that happens to produce different numbers of sounds.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
