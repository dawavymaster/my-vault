---
title: "Immutable move configuration and runtime state"
tags: [development, engineering, luau-architecture ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Immutable move configuration and runtime state

## SMASH production guidance

A shared move table should describe a move, not remember who last used it. Mixing configuration and per-actor cooldown state causes one fighter's cast to change another fighter's behavior. Separate versioned definitions from actor runtime records and action instances. Store cooldown deadlines, held duration and targets on the appropriate instance, never in a catalogue entry reused by every hero.

Define which values are approved design inputs and which are derived. A cooldown multiplier should be applied in one place; copying an already adjusted value into another layer can silently compound it. Preserve the owner's current balance instead of treating historical numbers as fresh targets. Source-slot classification must remain explicit so X, C and V cannot gain stun or knockdown through a shared heavy-impact preset.

A concrete failure is mutating a nested visual table for one skin, then leaking that color or timing into every later cast. Freezing only an outer table would not establish deep immutability for a proposed design; either validate nested ownership or copy the small mutable portion deliberately. Avoid copying an entire catalogue every frame.

Validate configuration loading with duplicate identifiers, unknown assets, illegal control effects and missing fallbacks. Run two actor instances through the same move definition and confirm their runtime changes remain independent. Compare serialized configuration before and after the scenario to detect accidental writes.

Basis: Luau types can separate configuration from runtime records. [Luau table types](https://luau.org/types/tables/). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Luau architecture](INDEX.md), [Typed records for actors moves and outcomes](Typed%20records%20for%20actors%20moves%20and%20outcomes.md), [Versioned schemas for shared payloads](Versioned%20schemas%20for%20shared%20payloads.md), [Pure policy functions for roster and reward rules](Pure%20policy%20functions%20for%20roster%20and%20reward%20rules.md), [INDEX](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/INDEX.md)
