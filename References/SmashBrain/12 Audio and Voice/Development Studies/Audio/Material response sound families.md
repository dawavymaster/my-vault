---
title: "Material response sound families"
tags: [development, audio]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Material response sound families

Related: [Discipline index](INDEX.md) · [Audio event timing and visual contact](Audio%20event%20timing%20and%20visual%20contact.md) · [Variation without changing threat meaning](Variation%20without%20changing%20threat%20meaning.md) · [Destruction](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Destruction.md)

A contact sound should explain both action and surface. Separate the attack's identity from a smaller response layer: a hero's power may remain recognizable while metal, stone and soft ground produce different aftermath. Avoid making every hit a completely different full mix, which makes consistency and balancing difficult across the roster.

Roblox's equalizer and other effect objects can shape an existing stream. [Audio effects](https://create.roblox.com/docs/audio/effects) The original production recommendation is to use processing sparingly after defining the source family. A filtered generic boom is not always a convincing substitute for the short ringing or granular character of the intended surface. Keep the strongest attack transient stable enough that players recognize the combat event even when the environmental layer changes.

Build a controlled listening sheet for one approved attack across several representative arena surfaces. Compare with visuals hidden, then visible, and ask which material listeners infer. Test variation selection across repeated hits to expose mechanical repetition without making damage feel randomly stronger. Ensure collision data selects a known material category with a safe fallback when an asset lacks metadata. A surface sound must not imply destruction where the arena actually remains intact. Keep optional debris texture quieter than the result-confirmation cue so material richness does not erase gameplay meaning.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
